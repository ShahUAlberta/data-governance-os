#!/usr/bin/env python3
"""DGOS catalogue tool.

Usage:
  python tools/dgos.py validate     # check integrity and coverage; exit 1 on errors
  python tools/dgos.py crosswalk    # regenerate docs/generated/crosswalk.md and .csv
  python tools/dgos.py scorecard    # regenerate docs/generated/scorecard.md and .csv
  python tools/dgos.py selfcheck    # regenerate docs/generated/maturity-selfcheck.md and .csv
  python tools/dgos.py generate     # regenerate every generated output (crosswalk, scorecard, selfcheck)
  python tools/dgos.py coverage     # print coverage summary by framework
  python tools/dgos.py trace ID     # print the traceability chain for any catalogue ID
"""
from __future__ import annotations

import csv
import datetime as dt
import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CAT = ROOT / "catalogue"
GEN = ROOT / "docs" / "generated"
PLAYBOOKS = ROOT / "docs" / "06-respond" / "playbooks"

PATTERNS = {
    "framework": r"^[A-Z0-9-]+$",
    "requirement": r"^REQ-[A-Z0-9]+-[A-Za-z0-9.\-]+-\d{2}$",
    "control": r"^CTL-[A-Z]{2,3}-\d{3}$",
    "metric": r"^MET-[A-Z]{2,3}-\d{2}$",
    "incident": r"^INC-[A-Z]{2,3}-\d{2}$",
    "policy": r"^POL-\d{2}$",
    "standard": r"^STD-[A-Z]{2,3}-\d{2}$",
    "procedure": r"^PRC-[A-Z]{2,3}-\d{2}$",
}
STALE_DAYS = 180


def load(name: str):
    with open(CAT / f"{name}.yaml", encoding="utf-8") as f:
        return yaml.safe_load(f)


def catalogue():
    pol = load("policies")
    return {
        "frameworks": load("frameworks")["frameworks"],
        "requirements": load("requirements")["requirements"],
        "controls": load("controls")["controls"],
        "metrics": load("metrics")["metrics"],
        "incidents": load("incidents")["incidents"],
        "policies": pol["policies"],
        "standards": pol.get("standards", []),
        "procedures": pol.get("procedures", []),
    }


def validate(c) -> int:
    errors, warnings = [], []

    def check_ids(items, kind):
        seen = set()
        for it in items:
            i = it.get("id", "<missing>")
            if i in seen:
                errors.append(f"Duplicate {kind} id {i}")
            seen.add(i)
            if not re.match(PATTERNS[kind], i):
                errors.append(f"{kind} id {i} does not match pattern {PATTERNS[kind]}")
        return seen

    fw = {f["id"]: f for f in c["frameworks"]}
    check_ids(c["frameworks"], "framework")
    req_ids = check_ids(c["requirements"], "requirement")
    ctl_ids = check_ids(c["controls"], "control")
    met_ids = check_ids(c["metrics"], "metric")
    inc_ids = check_ids(c["incidents"], "incident")
    pol_ids = check_ids(c["policies"], "policy")
    std_ids = check_ids(c["standards"], "standard")
    prc_ids = check_ids(c["procedures"], "procedure")

    for p in c["policies"]:
        for s in p.get("standards", []):
            if s not in std_ids:
                errors.append(f"{p['id']}: unknown standard {s}")

    for r in c["requirements"]:
        if r["framework"] not in fw:
            errors.append(f"{r['id']}: unknown framework {r['framework']}")

    covered = defaultdict(list)
    for ct in c["controls"]:
        cid = ct["id"]
        for field in ("owner_role", "frequency", "test"):
            if not ct.get(field):
                errors.append(f"{cid}: missing {field}")
        if not ct.get("metrics"):
            errors.append(f"{cid}: no metric")
        for m in ct.get("metrics", []):
            if m not in met_ids:
                errors.append(f"{cid}: unknown metric {m}")
        for i in ct.get("incident_types", []):
            if i not in inc_ids:
                errors.append(f"{cid}: unknown incident type {i}")
        if ct.get("policy") and ct["policy"] not in pol_ids:
            errors.append(f"{cid}: unknown policy {ct['policy']}")
        if ct.get("standard") and ct["standard"] not in std_ids:
            errors.append(f"{cid}: unknown standard {ct['standard']}")
        if ct.get("procedure") and ct["procedure"] not in prc_ids:
            errors.append(f"{cid}: unknown procedure {ct['procedure']}")
        for r in ct.get("satisfies", []):
            if r not in req_ids:
                errors.append(f"{cid}: unknown requirement {r}")
            covered[r].append(ct)

    for r in c["requirements"]:
        f = fw.get(r["framework"], {})
        if not covered.get(r["id"]):
            msg = f"{r['id']}: not satisfied by any control"
            (errors if f.get("applicable") else warnings).append(msg)
        elif all(ct.get("status") == "draft" for ct in covered[r["id"]]):
            warnings.append(f"{r['id']}: covered only by draft controls")

    for inc in c["incidents"]:
        pb = inc.get("playbook")
        if not pb or not list(PLAYBOOKS.glob(f"{pb}*.md")):
            errors.append(f"{inc['id']}: playbook {pb} not found in {PLAYBOOKS.relative_to(ROOT)}")

    for p in c["policies"] + c["standards"] + c["procedures"]:
        if p.get("path") and not (ROOT / p["path"]).exists():
            errors.append(f"{p['id']}: document {p['path']} not found")

    today = dt.date.today()
    for f in c["frameworks"]:
        lr = f.get("last_reviewed")
        if isinstance(lr, str):
            lr = dt.date.fromisoformat(lr)
        if lr and (today - lr).days > STALE_DAYS:
            warnings.append(f"{f['id']}: last reviewed {lr}, older than {STALE_DAYS} days")
        rb = f.get("review_by")
        if isinstance(rb, str):
            rb = dt.date.fromisoformat(rb)
        if rb and today > rb:
            warnings.append(f"{f['id']}: review_by date {rb} has passed")

    fw_with_reqs = {r["framework"] for r in c["requirements"]}
    for f in c["frameworks"]:
        if f.get("applicable") and f["id"] not in fw_with_reqs:
            warnings.append(f"{f['id']}: applicable framework has no requirements mapped")

    for w in warnings:
        print(f"WARN  {w}")
    for e in errors:
        print(f"ERROR {e}")
    print(
        f"\n{len(c['requirements'])} requirements, {len(c['controls'])} controls, "
        f"{len(c['metrics'])} metrics, {len(c['incidents'])} incident types: "
        f"{len(errors)} errors, {len(warnings)} warnings"
    )
    return 1 if errors else 0


def crosswalk(c) -> None:
    GEN.mkdir(parents=True, exist_ok=True)
    fw = {f["id"]: f for f in c["frameworks"]}
    by_req = defaultdict(list)
    for ct in c["controls"]:
        for r in ct.get("satisfies", []):
            by_req[r].append(ct)

    rows = []
    for r in sorted(c["requirements"], key=lambda x: (x["framework"], x["id"])):
        ctls = by_req.get(r["id"], [])
        rows.append({
            "framework": r["framework"],
            "requirement": r["id"],
            "ref": r["ref"],
            "summary": r["summary"],
            "controls": "; ".join(ct["id"] for ct in ctls),
            "policies": "; ".join(sorted({ct["policy"] for ct in ctls if ct.get("policy")})),
            "metrics": "; ".join(sorted({m for ct in ctls for m in ct.get("metrics", [])})),
            "incidents": "; ".join(sorted({i for ct in ctls for i in ct.get("incident_types", [])})),
        })

    with open(GEN / "crosswalk.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    out = [
        "<!-- GENERATED by tools/dgos.py crosswalk. Do not edit by hand. -->",
        "# Regulatory and framework crosswalk",
        "",
        "Each row traces a paraphrased requirement to the controls, policies, metrics and incident types that address it. "
        "Requirement text is an interpretation; consult the source.",
        "",
    ]
    current = None
    for row in rows:
        if row["framework"] != current:
            current = row["framework"]
            out += ["", f"## {fw[current]['name']}", "",
                    "| Requirement | Ref | Summary | Controls | Policy | Metrics | Incidents |",
                    "|---|---|---|---|---|---|---|"]
        out.append(
            f"| {row['requirement']} | {row['ref']} | {row['summary']} | {row['controls'] or '**GAP**'} | "
            f"{row['policies']} | {row['metrics']} | {row['incidents']} |"
        )

    out += ["", "## Control register", "",
            "| Control | Title | Type | Owner | Frequency | Satisfies |", "|---|---|---|---|---|---|"]
    for ct in c["controls"]:
        out.append(f"| {ct['id']} | {ct['title']} | {ct['type']} | {ct['owner_role']} | {ct['frequency']} | "
                   f"{', '.join(ct.get('satisfies', []))} |")
    (GEN / "crosswalk.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Wrote {GEN.relative_to(ROOT)}/crosswalk.md and crosswalk.csv ({len(rows)} rows)")


AUDIENCE_ORDER = [
    "Board Risk Committee",
    "Executive Risk Committee",
    "Model Risk Committee",
    "Data Owner Council",
    "Data Owners",
    "Data Governance Office",
]


def scorecard(c) -> None:
    """Programme scorecard built from metrics.yaml, grouped by audience, with blank columns to fill in."""
    GEN.mkdir(parents=True, exist_ok=True)
    ctl_by_met = defaultdict(list)
    for ct in c["controls"]:
        for m in ct.get("metrics", []):
            ctl_by_met[m].append(ct)

    def audience_key(m):
        a = m.get("audience", "")
        return (AUDIENCE_ORDER.index(a) if a in AUDIENCE_ORDER else len(AUDIENCE_ORDER), a, m["id"])

    rows = []
    for m in sorted(c["metrics"], key=audience_key):
        ctls = ctl_by_met.get(m["id"], [])
        th = m.get("thresholds", {})
        rows.append({
            "audience": m.get("audience", ""),
            "metric": m["id"],
            "name": m["name"],
            "kind": m["kind"],
            "formula": m["formula"],
            "target": m["target"],
            "green": th.get("green", ""),
            "amber": th.get("amber", ""),
            "red": th.get("red", ""),
            "cadence": m["cadence"],
            "controls": "; ".join(ct["id"] for ct in ctls),
            "control_owners": "; ".join(sorted({ct["owner_role"] for ct in ctls})),
            "value": "",
            "rag": "",
            "trend": "",
            "commentary": "",
        })

    with open(GEN / "scorecard.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    kpis = sum(r["kind"] == "KPI" for r in rows)
    out = [
        "<!-- GENERATED by tools/dgos.py scorecard. Do not edit by hand. -->",
        "# Data governance programme scorecard",
        "",
        f"{len(rows)} metrics ({kpis} KPIs, {len(rows) - kpis} KRIs) from `catalogue/metrics.yaml`, grouped by the audience "
        "that receives them. Each metric shows the control it evidences. Copy `scorecard.csv` for each reporting period and "
        "fill in value, RAG, trend and commentary; thresholds are starting points to calibrate to your risk appetite.",
        "",
    ]
    current = None
    for r in rows:
        if r["audience"] != current:
            current = r["audience"]
            out += ["", f"## {current}", "",
                    "| Metric | Name | Kind | Target | Green | Amber | Red | Cadence | Control (owner) | Value | RAG | Trend |",
                    "|---|---|---|---|---|---|---|---|---|---|---|---|"]
        ctl = f"{r['controls']} ({r['control_owners']})" if r["controls"] else "**none**"
        out.append(f"| {r['metric']} | {r['name']} | {r['kind']} | {r['target']} | {r['green']} | {r['amber']} | "
                   f"{r['red']} | {r['cadence']} | {ctl} |  |  |  |")
    out += ["", "## Formulas", "", "| Metric | Formula |", "|---|---|"]
    for r in sorted(rows, key=lambda x: x["metric"]):
        out.append(f"| {r['metric']} | {r['formula']} |")
    (GEN / "scorecard.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Wrote {GEN.relative_to(ROOT)}/scorecard.md and scorecard.csv ({len(rows)} metrics)")


DOMAINS = {
    "GOV": "Governance and operating model",
    "OWN": "Ownership and stewardship",
    "MDL": "Metadata, lineage and critical data elements",
    "DQ": "Data quality",
    "CLS": "Classification and handling",
    "PRV": "Privacy and personal information",
    "RET": "Records and retention",
    "SHR": "Data sharing and third parties",
    "ARC": "Architecture and design",
    "RMD": "Reference and master data",
    "RPT": "Risk data aggregation and reporting",
    "AIM": "Data for models and AI",
    "OPS": "Storage, operations and resilience",
}
RATINGS = [
    (0, "Not in place", "No control, or only informal practice"),
    (1, "Designed", "Documented and approved, but not yet operating"),
    (2, "Operating (baseline)", "Operating at the baseline tier of its standard"),
    (3, "Operating with evidence", "Last test passed and its metric is green"),
    (4, "Enhanced", "Meets the enhanced tier of its standard, with evidence"),
]
LEVELS = [
    (0.8, "1 Initial"),
    (1.6, "2 Developing"),
    (2.4, "3 Defined"),
    (3.2, "4 Managed"),
    (99, "5 Optimised"),
]


def selfcheck(c) -> None:
    """Short maturity self-check: one question per control, rated 0-4, rolled up by domain."""
    GEN.mkdir(parents=True, exist_ok=True)
    met = {m["id"]: m for m in c["metrics"]}
    order = list(DOMAINS)
    ctls = sorted(c["controls"], key=lambda x: (order.index(x["domain"]) if x["domain"] in order else 99, x["id"]))

    rows = []
    for i, ct in enumerate(ctls, 1):
        rows.append({
            "question": f"Q{i:02d}",
            "domain": ct["domain"],
            "control": ct["id"],
            "question_text": f"{ct['title']}?",
            "standard": ct.get("standard", ""),
            "evidence": "; ".join(ct.get("evidence", [])),
            "metrics": "; ".join(f"{m} {met[m]['name']}" if m in met else m for m in ct.get("metrics", [])),
            "rating_0_4": "",
            "evidence_reference": "",
            "notes": "",
        })
    with open(GEN / "maturity-selfcheck.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    out = [
        "<!-- GENERATED by tools/dgos.py selfcheck. Do not edit by hand. -->",
        "# Data governance maturity self-check (short form)",
        "",
        f"{len(rows)} questions, one for each control in `catalogue/controls.yaml`. This is the short v0.2 self-check; "
        "the full evidence-based maturity assessment follows in v0.9. Copy `maturity-selfcheck.csv`, rate each question, "
        "record the evidence you relied on, and have Operational Risk challenge the ratings (see the [RACI](../01-establish/raci.md)).",
        "",
        "## Rating scale",
        "",
        "| Rating | Meaning | Test |",
        "|---|---|---|",
    ]
    out += [f"| {n} | {name} | {desc} |" for n, name, desc in RATINGS]
    out += [
        "",
        "## Rolling up to a maturity level",
        "",
        "Average the ratings in each domain, then read the level from this table. Report the lowest domain as well as the "
        "average: one weak domain matters more than a good average.",
        "",
        "| Domain average | Level |",
        "|---|---|",
    ]
    lo = 0.0
    for hi, name in LEVELS:
        rng = f"{lo:.1f} to below {hi:.1f}" if hi < 99 else f"{lo:.1f} to 4.0"
        out.append(f"| {rng} | {name} |")
        lo = hi

    current = None
    for r in rows:
        if r["domain"] != current:
            current = r["domain"]
            out += ["", f"## {current} · {DOMAINS.get(current, current)}", "",
                    "| # | Question: is this in place? | Control | Evidence to look for | Metric | Rating |",
                    "|---|---|---|---|---|---|"]
        out.append(f"| {r['question']} | {r['question_text']} | {r['control']} | {r['evidence']} | {r['metrics']} |  |")

    assessed = {ct["domain"] for ct in c["controls"]}
    planned_std = [s for s in c["standards"] if s.get("status") == "planned"]
    planned_pol = [p for p in c["policies"] if p.get("status") == "planned"]
    req_fw = {r["framework"] for r in c["requirements"]}
    unmapped = [f for f in c["frameworks"] if f.get("applicable") and f["id"] not in req_fw]
    out += [
        "",
        "## Not yet assessable",
        "",
        "The catalogue does not yet have controls for these areas, so a high score above says nothing about them. "
        "Rate them 0 to 1 by judgement and say so when you report.",
        "",
        "**Domains with no controls yet:** " + ", ".join(f"{k} ({v})" for k, v in DOMAINS.items() if k not in assessed) + ".",
        "",
        "**Planned policies:** " + ", ".join(f"{p['id']} {p['title']}" for p in planned_pol) + ".",
        "",
        "**Planned standards:** " + ", ".join(f"{s['id']} {s['title']}" for s in planned_std) + ".",
        "",
        "**Applicable frameworks with no requirements mapped:** "
        + (", ".join(f"{f['id']}" for f in unmapped) if unmapped else "none") + ".",
        "",
        "POL-01 clauses 5.7 to 5.12 (data risk strategy, architecture and lineage, classification, incident escalation, "
        "training for all data roles, critical data mapped to critical operations) are tagged with the release that brings "
        "their controls.",
    ]
    (GEN / "maturity-selfcheck.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Wrote {GEN.relative_to(ROOT)}/maturity-selfcheck.md and maturity-selfcheck.csv ({len(rows)} questions)")


def coverage(c) -> None:
    covered = {r for ct in c["controls"] for r in ct.get("satisfies", [])}
    stats = defaultdict(lambda: [0, 0])
    for r in c["requirements"]:
        stats[r["framework"]][1] += 1
        stats[r["framework"]][0] += r["id"] in covered
    print(f"{'Framework':<14}{'Covered':>8}{'Total':>7}{'%':>6}")
    for k, (a, t) in sorted(stats.items()):
        print(f"{k:<14}{a:>8}{t:>7}{100 * a // t:>5}%")


def trace(c, item_id: str) -> int:
    """Print the chain framework -> requirement -> control -> policy/standard/procedure -> metric -> incident -> playbook
    for any catalogue ID, walking up and down from where it starts."""
    fw = {f["id"]: f for f in c["frameworks"]}
    req = {r["id"]: r for r in c["requirements"]}
    ctl = {x["id"]: x for x in c["controls"]}
    met = {m["id"]: m for m in c["metrics"]}
    inc = {i["id"]: i for i in c["incidents"]}
    docs = {d["id"]: d for d in c["policies"] + c["standards"] + c["procedures"]}

    if item_id in ctl:
        controls = [ctl[item_id]]
    elif item_id in req:
        controls = [x for x in ctl.values() if item_id in x.get("satisfies", [])]
    elif item_id in fw:
        rids = {r["id"] for r in req.values() if r["framework"] == item_id}
        controls = [x for x in ctl.values() if rids & set(x.get("satisfies", []))]
    elif item_id in met:
        controls = [x for x in ctl.values() if item_id in x.get("metrics", [])]
    elif item_id in inc:
        controls = [x for x in ctl.values() if item_id in x.get("incident_types", [])]
    elif item_id in docs or any(inc_["playbook"] == item_id for inc_ in inc.values()):
        controls = [x for x in ctl.values()
                    if item_id in (x.get("policy"), x.get("standard"), x.get("procedure"))
                    or any(inc[i]["playbook"] == item_id for i in x.get("incident_types", []) if i in inc)]
        d = docs.get(item_id)
        if d:
            print(f"{item_id} {d['title']} [{d.get('status', '?')}] {d.get('path', '(no document yet)')}")
    else:
        print(f"Unknown ID: {item_id}")
        return 1

    if item_id in fw:
        f = fw[item_id]
        print(f"{item_id} {f['name']} [{f.get('status')}, applicable: {f.get('applicable')}, last reviewed {f.get('last_reviewed')}]")
        unmapped = [r for r in req.values() if r["framework"] == item_id
                    and not any(r["id"] in x.get("satisfies", []) for x in ctl.values())]
        for r in unmapped:
            print(f"  ! {r['id']} has no control")
    if item_id in met:
        m = met[item_id]
        print(f"{item_id} {m['name']} ({m['kind']}, {m['cadence']}, {m['audience']})\n  {m['formula']}")
    if item_id in inc:
        i = inc[item_id]
        print(f"{item_id} {i['name']} (default {i['default_severity']}, playbook {i['playbook']})")
    if item_id in req:
        r = req[item_id]
        print(f"{r['framework']} > {item_id} ({r['ref']})\n  {r['summary']}")
    if not controls:
        print("  No controls link to this ID.")
        return 0
    for x in controls:
        print(f"\n{x['id']} {x['title']} [{x.get('status')}; {x.get('owner_role')}; {x.get('frequency')}]")
        reqs = x.get("satisfies", [])
        if item_id in fw:
            reqs = [r for r in reqs if r in req and req[r]["framework"] == item_id]
        for r in reqs:
            rr = req.get(r, {})
            print(f"  satisfies {rr.get('framework', '?')} > {r}")
        for key in ("policy", "standard", "procedure"):
            if x.get(key):
                d = docs.get(x[key], {})
                print(f"  {key:<9} {x[key]} {d.get('title', '')} [{d.get('status', '?')}]")
        for m in x.get("metrics", []):
            mm = met.get(m, {})
            print(f"  metric    {m} {mm.get('name', '')} ({mm.get('kind', '')}, {mm.get('audience', '')})")
        for i in x.get("incident_types", []):
            ii = inc.get(i, {})
            print(f"  incident  {i} {ii.get('name', '')} -> playbook {ii.get('playbook', '?')}")
    return 0


def main() -> int:
    if len(sys.argv) == 3 and sys.argv[1] == "trace":
        return trace(catalogue(), sys.argv[2])
    if len(sys.argv) != 2 or sys.argv[1] not in {"validate", "crosswalk", "scorecard", "selfcheck", "generate", "coverage"}:
        print(__doc__)
        return 2
    c = catalogue()
    cmd = sys.argv[1]
    if cmd == "validate":
        return validate(c)
    if cmd == "crosswalk":
        crosswalk(c)
    elif cmd == "scorecard":
        scorecard(c)
    elif cmd == "selfcheck":
        selfcheck(c)
    elif cmd == "generate":
        crosswalk(c)
        scorecard(c)
        selfcheck(c)
    else:
        coverage(c)
    return 0


if __name__ == "__main__":
    sys.exit(main())
