#!/usr/bin/env python3
"""DGOS catalogue tool.

Usage:
  python tools/dgos.py validate     # check integrity and coverage; exit 1 on errors
  python tools/dgos.py crosswalk    # regenerate docs/generated/crosswalk.md and .csv
  python tools/dgos.py scorecard    # regenerate docs/generated/scorecard.md and .csv
  python tools/dgos.py selfcheck    # regenerate docs/generated/maturity-selfcheck.md and .csv
  python tools/dgos.py maturity     # regenerate docs/generated/maturity-assessment.md and .csv (full workbook)
                                    # and docs/generated/maturity-tool.html (browser self-assessment)
  python tools/dgos.py horizon      # regenerate docs/generated/regulatory-horizon.md (framework review dates)
  python tools/dgos.py policypack   # regenerate docs/generated/policy-pack.md (policy pack index)
  python tools/dgos.py calendar     # regenerate docs/generated/governance-calendar.md and .csv
  python tools/dgos.py csa          # regenerate docs/generated/control-self-assessment.md and .csv
  python tools/dgos.py generate     # regenerate every generated output
  python tools/dgos.py export [DIR] # build Excel, CSV and Word exports in dist/ (or DIR)
  python tools/dgos.py dashboard VALUES.csv [OUT.html]
                                    # build the starter dashboard (dist/dashboard.html) from metric values
  python tools/dgos.py assess FILE.csv
                                    # score a completed maturity assessment workbook against targets
  python tools/dgos.py coverage     # print coverage summary by framework
  python tools/dgos.py trace ID     # print the traceability chain for any catalogue ID
  python tools/dgos.py dqcheck CONTRACT DATA.csv [OBJECT]
                                    # run an ODCS data contract's quality rules on a CSV extract; exit 1 on failure
"""
from __future__ import annotations

import csv
import datetime as dt
import re
import sys
from collections import defaultdict
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import dgos_toolkit  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CAT = ROOT / "catalogue"
GEN = ROOT / "docs" / "generated"
PLAYBOOKS = ROOT / "docs" / "06-respond" / "playbooks"
SKILLS = ROOT / ".claude" / "skills"
# A catalogue ID cited in a skill: known prefix, then upper-case segments.
# Placeholders such as REQ-OSFI-B10-<section>-<nn> are skipped.
SKILL_ID = re.compile(r"\b(?:REQ|CTL|MET|INC|PB|POL|STD|PRC)-[A-Z0-9][A-Z0-9.\-]*[A-Z0-9](?![\w<{-])")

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
# Values that do not count as an answer in a required field.
PLACEHOLDERS = {"", "TBD", "TBC", "TODO", "N/A", "NONE"}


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
        "maturity": load("maturity") if (CAT / "maturity.yaml").exists() else {"levels": [], "capabilities": []},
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
            if str(ct.get(field) or "").strip().upper().rstrip(".") in PLACEHOLDERS:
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
            if ct.get("status") != "retired":  # a retired control covers nothing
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
        if not lr:
            errors.append(f"{f['id']}: missing last_reviewed")
        if lr and (today - lr).days > STALE_DAYS:
            warnings.append(f"{f['id']}: last reviewed {lr}, older than {STALE_DAYS} days")
        rb = f.get("review_by")
        if isinstance(rb, str):
            rb = dt.date.fromisoformat(rb)
        if rb and today > rb:
            warnings.append(f"{f['id']}: review_by date {rb} has passed")

    errors.extend(_validate_maturity(c))
    errors.extend(_validate_skills(c))
    errors.extend(_validate_tables(c))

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


def _validate_skills(c) -> list:
    """Every catalogue ID cited in a Claude skill under .claude/skills must exist."""
    known = {x["id"] for k in ("frameworks", "requirements", "controls", "metrics", "incidents",
                                "policies", "standards", "procedures") for x in c[k]}
    known |= {i["playbook"] for i in c["incidents"] if i.get("playbook")}
    errors = []
    for path in sorted(SKILLS.glob("**/*.md")) if SKILLS.exists() else []:
        text = path.read_text(encoding="utf-8")
        for ref in sorted(set(SKILL_ID.findall(text))):
            if ref not in known:
                errors.append(f"{path.relative_to(ROOT)}: cites unknown ID {ref}")
    return errors


def _validate_tables(c) -> list:
    """Hand-written tables that repeat the catalogue must match it: the BCBS 239 and NIST CSF mapping pages, the BCBS 239
    self-assessment template, and the KRI tables in the data risk appetite template."""
    by_req = defaultdict(set)
    for ct in c["controls"]:
        if ct.get("status") != "retired":
            for r in ct.get("satisfies", []):
                by_req[r].add(ct["id"])
    errors = []

    def compare(where, req_cell, ctl_cell):
        prefix = re.search(r"REQ-[A-Z0-9]+-", req_cell)
        if not prefix:
            return
        reqs = [x if x.startswith("REQ-") else prefix.group() + x
                for x in re.split(r"[;,]\s*", req_cell.strip())]
        want = set().union(*(by_req.get(r, set()) for r in reqs))
        have = set(re.findall(r"CTL-[A-Z]+-\d{3}", ctl_cell))
        if want != have:
            errors.append(f"{where}: {', '.join(reqs)} lists other controls than the catalogue "
                          f"(missing {sorted(want - have)}, extra {sorted(have - want)})")

    for name, req_col, ctl_col in (("bcbs-239.md", 1, 2), ("nist-csf-2.md", 2, 3)):
        path = ROOT / "frameworks" / name
        for ln in path.read_text(encoding="utf-8").splitlines() if path.exists() else []:
            cells = [x.strip() for x in ln.strip().strip("|").split("|")]
            if ln.startswith("|") and len(cells) > ctl_col and "CTL-" in cells[ctl_col]:
                compare(f"frameworks/{name}", cells[req_col], cells[ctl_col])
    path = ROOT / "templates" / "bcbs239-self-assessment.csv"
    if path.exists():
        with open(path, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                compare(f"templates/{path.name}", row["dgos_requirements"], row["dgos_controls"])
    met = {m["id"]: m for m in c["metrics"]}
    path = ROOT / "templates" / "data-risk-appetite-statement.md"
    for ln in path.read_text(encoding="utf-8").splitlines() if path.exists() else []:
        for m in re.findall(r"MET-[A-Z]+-\d{2}", ln):
            if m not in met:
                errors.append(f"templates/{path.name}: unknown metric {m}")
        first = re.match(r"\| (MET-[A-Z]+-\d{2}) \| ([^|(]+)", ln)
        if first and first.group(1) in met and first.group(2).strip() != met[first.group(1)]["name"].split(" (")[0]:
            errors.append(f"templates/{path.name}: {first.group(1)} is named \"{met[first.group(1)]['name']}\" in the catalogue")
    return errors


def crosswalk(c) -> None:
    GEN.mkdir(parents=True, exist_ok=True)
    fw = {f["id"]: f for f in c["frameworks"]}
    by_req = defaultdict(list)
    for ct in c["controls"]:
        if ct.get("status") == "retired":
            continue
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
        "\"Satisfies\" means the control covers all or part of the requirement. Where a requirement lists several controls, "
        "read them together.",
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


CONTROL_DEFAULTS = ("Frequencies, test windows, sample sizes and time limits here are DGOS defaults to calibrate, "
                    "unless a law or guideline is named beside them.")
METRIC_DEFAULTS = ("Targets, thresholds, cadences and time limits here are DGOS defaults to calibrate, "
                   "unless a law or guideline is named beside them.")
TARGET_DEFAULTS = "Targets are DGOS defaults. Your Executive Risk Committee sets its own."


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
            "note": m.get("note", ""),
            "defaults": METRIC_DEFAULTS,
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
        "fill in value, RAG, trend and commentary. " + METRIC_DEFAULTS + " "
        "Target is the end state the programme aims for; green is the acceptable band for a period.",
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
    out += ["", "## Formulas and notes", "", "| Metric | Formula | Note |", "|---|---|---|"]
    for r in sorted(rows, key=lambda x: x["metric"]):
        out.append(f"| {r['metric']} | {r['formula']} | {r['note']} |")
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
        f"{len(rows)} questions, one for each control in `catalogue/controls.yaml`. This is the short self-check for a quick read; "
        "for the full evidence-based assessment use the [maturity assessment workbook](maturity-assessment.md). Copy `maturity-selfcheck.csv`, rate each question, "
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
        "## Quick score",
        "",
        "Average the ratings in each domain. Report the lowest domain as well as the average: one weak domain matters more "
        "than a good average.",
        "",
        "A quick score is not a maturity level. If any control is rated below 3, level 3 is not met.",
    ]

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
    gaps = [
        ("Domains with no controls yet", [f"{k} ({v})" for k, v in DOMAINS.items() if k not in assessed]),
        ("Planned policies", [f"{p['id']} {p['title']}" for p in planned_pol]),
        ("Planned standards", [f"{s['id']} {s['title']}" for s in planned_std]),
        ("Applicable frameworks with no requirements mapped", [f["id"] for f in unmapped]),
    ]
    out += ["", "## Not yet assessable", ""]
    if any(items for _, items in gaps):
        out.append("The catalogue does not yet have controls for these areas, so a high score above says nothing about them. "
                   "Rate them 0 to 1 by judgement and say so when you report.")
        for label, items in gaps:
            if items:
                out += ["", f"**{label}:** " + ", ".join(items) + "."]
    else:
        out.append("None. Every domain has controls, every policy and standard is written, and every applicable framework "
                   "has requirements mapped.")
    (GEN / "maturity-selfcheck.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Wrote {GEN.relative_to(ROOT)}/maturity-selfcheck.md and maturity-selfcheck.csv ({len(rows)} questions)")


# ---------------------------------------------------------------- maturity

def _capability_controls(c) -> dict:
    """Map each capability to its controls: an explicit list wins, otherwise every unclaimed control in its domains."""
    caps = c["maturity"]["capabilities"]
    claimed = {ct for cap in caps for ct in cap.get("controls", [])}
    out = {}
    for cap in caps:
        if cap.get("controls"):
            out[cap["id"]] = list(cap["controls"])
        else:
            out[cap["id"]] = [ct["id"] for ct in c["controls"]
                              if ct["domain"] in cap.get("domains", []) and ct["id"] not in claimed]
    return out


def _validate_maturity(c) -> list:
    errs = []
    caps = c["maturity"]["capabilities"]
    if not caps:
        return errs
    ctl_ids = {ct["id"] for ct in c["controls"]}
    doc_ids = {p["id"] for p in c["policies"] + c["standards"] + c["procedures"]}
    seen = set()
    for cap in caps:
        if cap["id"] in seen:
            errs.append(f"maturity: duplicate capability {cap['id']}")
        seen.add(cap["id"])
        for d in cap.get("domains", []):
            if d not in DOMAINS:
                errs.append(f"maturity {cap['id']}: unknown domain {d}")
        for ct in cap.get("controls", []):
            if ct not in ctl_ids:
                errs.append(f"maturity {cap['id']}: unknown control {ct}")
        for d in cap.get("documents", []):
            if d not in doc_ids:
                errs.append(f"maturity {cap['id']}: unknown document {d}")
        if not 1 <= int(cap.get("target", 3)) <= 5:
            errs.append(f"maturity {cap['id']}: target must be 1 to 5")
        if not cap.get("enhanced"):
            errs.append(f"maturity {cap['id']}: no enhanced (level 5) criteria")
    in_cap = {ct for cts in _capability_controls(c).values() for ct in cts}
    for ct in sorted(ctl_ids - in_cap):
        errs.append(f"maturity: control {ct} is not in any capability")
    for d in DOMAINS:
        if not any(d in cap.get("domains", []) for cap in caps):
            errs.append(f"maturity: domain {d} has no capability")
    return errs


def _maturity_rows(c) -> list:
    """Criteria rows for the full assessment workbook. IDs are stable: they embed catalogue IDs where they can."""
    ctl = {ct["id"]: ct for ct in c["controls"]}
    met = {m["id"]: m for m in c["metrics"]}
    docs = {p["id"]: p for p in c["policies"] + c["standards"] + c["procedures"]}
    cap_ctls = _capability_controls(c)
    rows = []

    def add(cap, level, cid, text, links, evidence):
        rows.append({"capability": cap["id"], "capability_name": cap["name"], "level": level,
                     "criterion_id": f"{cap['id']}-L{level}-{cid}", "criterion": text, "links": links,
                     "evidence_to_look_for": evidence, "met_Y_P_N_NA": "", "evidence_reference": "",
                     "assessor_note": "", "challenge_note": ""})

    for cap in c["maturity"]["capabilities"]:
        dl = cap.get("documents", [])
        names = "; ".join(f"{d} {docs[d]['title']}" for d in dl if d in docs)
        not_ready = [d for d in dl if d in docs and docs[d].get("status") == "planned"]
        add(cap, 2, "01", "Policies, standards and procedures for this capability are approved and published"
            + (f" (planned, not yet written: {', '.join(not_ready)})" if not_ready else ""),
            "; ".join(dl), f"Approved versions of: {names}")
        add(cap, 2, "02", f"Scope is known: {cap['foundation']}", "", "The register or inventory named, with owners")
        add(cap, 2, "03", "Accountable owners are named for this capability's controls", "; ".join(cap_ctls[cap["id"]]),
            "RACI or accountability map entries")
        mets = []
        for cid in cap_ctls[cap["id"]]:
            ct = ctl[cid]
            add(cap, 3, cid, f"Operating at baseline: {ct['title']}", cid, "; ".join(ct.get("evidence", [])))
            mets += [m for m in ct.get("metrics", []) if m not in mets]
        for cid in cap_ctls[cap["id"]]:
            add(cap, 4, cid, f"Last test passed: {ctl[cid]['title']}", cid, "Control test record (second line or self-test)")
        for m in mets:
            add(cap, 4, m, f"Reported on cadence ({met[m]['cadence']}) and green, or amber or red with an approved plan: "
                f"{met[m]['name']}", m, "Scorecard entries for the last 12 months")
        for i, e in enumerate(cap.get("enhanced", []), 1):
            add(cap, 5, f"{i:02d}", e, "", "Evidence of enhanced practice")
        add(cap, 5, "LRN", "Lessons from incidents, findings and metric trends changed this capability in the last 12 months",
            "", "Improvement backlog items closed for this capability")
    return rows


def maturity(c) -> None:
    """Full maturity assessment workbook generated from catalogue/maturity.yaml and the catalogue."""
    GEN.mkdir(parents=True, exist_ok=True)
    rows = _maturity_rows(c)
    with open(GEN / "maturity-assessment.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    caps = c["maturity"]["capabilities"]
    out = [
        "<!-- GENERATED by tools/dgos.py maturity. Do not edit by hand. -->",
        "# Data governance maturity assessment (full workbook)",
        "",
        f"{len(caps)} capabilities, {len(rows)} criteria. Method: [maturity model](../07-improve/maturity-model.md). "
        "Copy `maturity-assessment.csv`, mark each criterion Y (met, with evidence), P (partly), N (not met) or NA "
        "(not applicable, with a reason), have Operational Risk challenge it, then run "
        "`python tools/dgos.py assess <your copy>.csv`.",
        "",
        "A capability is at the highest level for which it meets every criterion at that level and every level below "
        "(level 1 needs nothing). P counts as not met.",
        "",
        TARGET_DEFAULTS,
        "",
        "## Levels",
        "",
        "| Level | Name | Summary |",
        "|---|---|---|",
    ]
    out += [f"| {l['level']} | {l['name']} | {l['summary']} |" for l in c["maturity"]["levels"]]
    out += ["", "## Capabilities and targets", "", "| Capability | Name | Target level | Criteria |",
            "|---|---|---|---|"]
    for cap in caps:
        n = sum(1 for r in rows if r["capability"] == cap["id"])
        out.append(f"| {cap['id']} | {cap['name']} | {cap.get('target', 3)} | {n} |")
    for cap in caps:
        out += ["", f"## {cap['id']} · {cap['name']} (target {cap.get('target', 3)})", "",
                "| Criterion | Level | Criterion text | Evidence to look for |", "|---|---|---|---|"]
        for r in rows:
            if r["capability"] == cap["id"]:
                out.append(f"| {r['criterion_id']} | {r['level']} | {r['criterion']} | {r['evidence_to_look_for']} |")
    (GEN / "maturity-assessment.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Wrote {GEN.relative_to(ROOT)}/maturity-assessment.md and maturity-assessment.csv ({len(rows)} criteria)")
    dgos_toolkit.maturity_tool(c, rows, GEN)


def assess(c, path: str) -> int:
    """Score a completed workbook: level per capability, gap to target, first unmet criterion."""
    expected = {r["criterion_id"]: r for r in _maturity_rows(c)}
    try:
        with open(path, encoding="utf-8") as f:
            given = {r["criterion_id"]: r for r in csv.DictReader(f)}
    except (OSError, KeyError) as e:
        print(f"Cannot read {path}: {e}")
        return 2
    unknown = sorted(set(given) - set(expected))
    missing = sorted(set(expected) - set(given))
    if unknown:
        print(f"WARN  {len(unknown)} criteria in the file are no longer in the model (ignored), e.g. {unknown[0]}")
    if missing:
        print(f"WARN  {len(missing)} current criteria are missing from the file (counted as not met), e.g. {missing[0]}")
    blank = [k for k, r in given.items() if k in expected and not (r.get("met_Y_P_N_NA") or "").strip()]
    if blank:
        print(f"WARN  {len(blank)} criteria have no answer (counted as not met)")
    no_ev = [k for k, r in given.items() if k in expected and (r.get("met_Y_P_N_NA") or "").strip().upper() == "Y"
             and not (r.get("evidence_reference") or "").strip()]
    if no_ev:
        print(f"WARN  {len(no_ev)} criteria marked Y have no evidence reference, e.g. {no_ev[0]}")

    def ok(cid):
        v = (given.get(cid, {}).get("met_Y_P_N_NA") or "").strip().upper()
        return v in ("Y", "NA")

    results = []
    for cap in c["maturity"]["capabilities"]:
        level, first_gap = 1, ""
        for lv in (2, 3, 4, 5):
            crit = [k for k, r in expected.items() if r["capability"] == cap["id"] and r["level"] == lv]
            gaps = [k for k in crit if not ok(k)]
            if gaps:
                first_gap = gaps[0]
                break
            level = lv
        tgt = int(cap.get("target", 3))
        results.append((cap["id"], cap["name"], level, tgt, first_gap))

    print("\n| Capability | Level | Target | Gap | First unmet criterion |")
    print("|---|---|---|---|---|")
    for cid, name, level, tgt, gap in results:
        print(f"| {cid} {name} | {level} | {tgt} | {max(0, tgt - level)} | {gap or '-'} |")
    lv = [r[2] for r in results]
    at = sum(1 for r in results if r[2] >= r[3])
    low = min(results, key=lambda r: r[2])
    print(f"\nAverage level {sum(lv) / len(lv):.1f}; lowest {low[0]} at level {low[2]}; "
          f"{at} of {len(results)} capabilities at or above target (MET-GOV-13: {100 * at / len(results):.0f}%).")
    return 0


# Shown in the regulatory horizon where the `type` field alone could read as binding.
TYPE_LABELS = {"OSFI-AI-BULLETIN": "OSFI sound practice, optional"}


def horizon(c) -> None:
    """Framework register by next review date. Deterministic: lists dates only, never days from today."""
    GEN.mkdir(parents=True, exist_ok=True)
    nreq = defaultdict(int)
    for r in c["requirements"]:
        nreq[r["framework"]] += 1

    def d(v):
        return dt.date.fromisoformat(v) if isinstance(v, str) else v

    rows = []
    for f in c["frameworks"]:
        lr, rb = d(f.get("last_reviewed")), d(f.get("review_by"))
        stale = lr + dt.timedelta(days=STALE_DAYS) if lr else None
        due = min(x for x in (rb, stale) if x) if (rb or stale) else None
        rows.append((due or dt.date.max, f, lr, rb))
    rows.sort(key=lambda x: (x[0], x[1]["id"]))
    out = [
        "<!-- GENERATED by tools/dgos.py horizon. Do not edit by hand. -->",
        "# Regulatory horizon (framework review dates)",
        "",
        "Each framework's next review is the earlier of its `review_by` date (if set) and "
        f"{STALE_DAYS} days after `last_reviewed`. `dgos.py validate` warns once either is passed. "
        "Work items go through [PRC-GOV-01](../07-improve/PRC-GOV-01-regulatory-change.md).",
        "",
        "In-force means this is the current version. It does not mean that a voluntary framework or standard binds you.",
        "",
        "| Next review | Framework | Type | Status | Applicable | Effective or full adherence date | Last reviewed | Requirements mapped |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for due, f, lr, rb in rows:
        nxt = "not set" if due == dt.date.max else (f"{due} (review_by)" if rb and due == rb else str(due))
        out.append(f"| {nxt} | {f['id']}: {f['name']} | {TYPE_LABELS.get(f['id']) or f.get('type', '').replace('-', ' ')} | {f.get('status', '')} | {'yes' if f.get('applicable') else 'no'} | "
                   f"{f.get('effective_note') or f.get('effective', '') or ''} | {lr or ''} | {nreq.get(f['id'], 0)} |")
    (GEN / "regulatory-horizon.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Wrote {GEN.relative_to(ROOT)}/regulatory-horizon.md ({len(rows)} frameworks)")


FREQ_ORDER = ["daily", "weekly", "monthly", "quarterly", "semi-annual", "annual", "biennial"]
FREQ_EVENT = {
    "per-report": "Before each regulatory or risk report is submitted",
    "per-model": "Before each model is approved, and on significant change",
    "per-change": "For each project or change, before go-live",
    "per-domain": "For each data domain, when it is onboarded",
    "per-exception": "For each exception request, and at expiry",
}


def _freq_key(f: str):
    return (FREQ_ORDER.index(f) if f in FREQ_ORDER else len(FREQ_ORDER), f)


def calendar(c) -> None:
    """Governance calendar: every control by how often it runs and every metric by reporting cadence."""
    GEN.mkdir(parents=True, exist_ok=True)
    met = {m["id"]: m for m in c["metrics"]}
    rows = []
    for ct in sorted(c["controls"], key=lambda x: (_freq_key(x["frequency"]), x["id"])):
        rows.append({
            "frequency": ct["frequency"],
            "control": ct["id"],
            "activity": ct["title"],
            "owner_role": ct["owner_role"],
            "standard_or_procedure": "; ".join(x for x in (ct.get("standard"), ct.get("procedure")) if x),
            "metrics": "; ".join(ct.get("metrics", [])),
        })
    with open(GEN / "governance-calendar.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    out = [
        "<!-- GENERATED by tools/dgos.py calendar. Do not edit by hand. -->",
        "# Governance calendar",
        "",
        f"Every control in `catalogue/controls.yaml` ({len(rows)}) by how often it runs, and every metric "
        f"({len(c['metrics'])}) by how often it is reported. Use it to build the institution's annual governance "
        "calendar: put each recurring control in the owner's diary and each metric in the meeting that receives it. "
        "Event-driven controls run whenever the trigger happens. The [Operate](../04-operate/README.md) stage page "
        "shows the core rhythm.",
        "",
        CONTROL_DEFAULTS,
        "",
        "## Controls by frequency",
    ]
    current = None
    for r in rows:
        if r["frequency"] != current:
            current = r["frequency"]
            title = current.capitalize() if current in FREQ_ORDER else f"Event-driven: {current}"
            out += ["", f"### {title}", ""]
            if current in FREQ_EVENT:
                out += [f"Trigger: {FREQ_EVENT[current]}.", ""]
            out += ["| Control | Activity | Owner | Standard or procedure | Metrics |", "|---|---|---|---|---|"]
        out.append(f"| {r['control']} | {r['activity']} | {r['owner_role']} | {r['standard_or_procedure']} | "
                   f"{r['metrics'].replace('; ', ', ')} |")

    out += ["", "## Metrics by reporting cadence and audience", ""]
    by = defaultdict(list)
    for m in c["metrics"]:
        by[(m["cadence"], m.get("audience", ""))].append(m["id"])
    out += ["| Cadence | Audience | Metrics |", "|---|---|---|"]
    for (cad, aud) in sorted(by, key=lambda k: (_freq_key(k[0]), k[1])):
        out.append(f"| {cad} | {aud} | {', '.join(sorted(by[(cad, aud)]))} |")
    unused = sorted(set(met) - {m for ct in c["controls"] for m in ct.get("metrics", [])})
    if unused:
        out += ["", "Metrics not evidenced by any control: " + ", ".join(unused) + "."]
    (GEN / "governance-calendar.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Wrote {GEN.relative_to(ROOT)}/governance-calendar.md and .csv ({len(rows)} controls)")


CSA_RATINGS = ["Effective", "Needs improvement", "Ineffective", "Not tested"]


def csa(c) -> None:
    """Control self-assessment workbook: one row per control with its test and evidence, and columns to fill in."""
    GEN.mkdir(parents=True, exist_ok=True)
    rows = []
    for ct in sorted(c["controls"], key=lambda x: x["id"]):
        rows.append({
            "control": ct["id"],
            "title": ct["title"],
            "domain": ct["domain"],
            "owner_role": ct["owner_role"],
            "frequency": ct["frequency"],
            "test": ct["test"],
            "evidence_expected": "; ".join(ct.get("evidence", [])),
            "metrics": "; ".join(ct.get("metrics", [])),
            "period": "",
            "assessor": "",
            "design_rating": "",
            "operating_rating": "",
            "evidence_reference": "",
            "metric_rag": "",
            "issues_raised": "",
            "first_line_sign_off": "",
            "second_line_sample": "",
            "second_line_rating": "",
        })
    with open(GEN / "control-self-assessment.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    out = [
        "<!-- GENERATED by tools/dgos.py csa. Do not edit by hand. -->",
        "# Control self-assessment workbook",
        "",
        f"One row per control ({len(rows)}). Copy `control-self-assessment.csv` for each assessment period; the control "
        "owner runs the test, records the evidence reference and rates design and operation; the second line samples "
        "rows and records its own rating (CTL-GOV-014). Any rating other than Effective raises an issue under "
        "[PRC-GOV-02](../04-operate/PRC-GOV-02-data-issue-management.md); record its ID in `issues_raised`.",
        "",
        "Ratings: " + ", ".join(f"**{r}**" for r in CSA_RATINGS) + ". Design asks whether the control, done as "
        "written, would meet its requirement; operation asks whether it ran as written for the whole period, with evidence.",
        "",
        CONTROL_DEFAULTS,
        "",
        "| Control | Title | Owner | Frequency | Test | Evidence expected | Metrics |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in rows:
        test = r["test"].replace("|", "/")
        out.append(f"| {r['control']} | {r['title']} | {r['owner_role']} | {r['frequency']} | {test} | "
                   f"{r['evidence_expected']} | {r['metrics'].replace('; ', ', ')} |")
    (GEN / "control-self-assessment.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(f"Wrote {GEN.relative_to(ROOT)}/control-self-assessment.md and .csv ({len(rows)} controls)")


def coverage(c) -> None:
    covered = {r for ct in c["controls"] if ct.get("status") != "retired" for r in ct.get("satisfies", [])}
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


# --- dqcheck: run ODCS (v3.1 and v3.2) library quality rules against a CSV extract ---------------------------

# DGOS dimension names (STD-DQ-01 s.1) mapped to ODCS dimension values.
ODCS_DIMENSIONS = {
    "ac": "accuracy", "accuracy": "accuracy", "cp": "completeness", "completeness": "completeness",
    "cf": "conformity", "conformity": "conformity", "cs": "consistency", "consistency": "consistency",
    "cv": "coverage", "coverage": "coverage", "tm": "timeliness", "timeliness": "timeliness",
    "uq": "uniqueness", "uniqueness": "uniqueness",
}
DGOS_TO_ODCS = {"completeness": "completeness", "validity": "conformity", "accuracy": "accuracy",
                "consistency": "consistency", "timeliness": "timeliness", "uniqueness": "uniqueness"}
OPERATORS = {
    "mustBe": lambda v, t: v == t,
    "mustNotBe": lambda v, t: v != t,
    "mustBeGreaterThan": lambda v, t: v > t,
    "mustBeGreaterOrEqualTo": lambda v, t: v >= t,
    "mustBeLessThan": lambda v, t: v < t,
    "mustBeLessOrEqualTo": lambda v, t: v <= t,
    "mustBeBetween": lambda v, t: t[0] < v < t[1],
    "mustNotBeBetween": lambda v, t: not (t[0] < v < t[1]),
}


def _custom(item) -> dict:
    return {cp.get("property"): cp.get("value") for cp in (item or {}).get("customProperties", []) or []}


def _is_blank(v) -> bool:
    return v is None or str(v).strip() == ""


def _type_ok(v: str, logical: str | None, fmt: str | None) -> bool:
    if _is_blank(v) or not logical:
        return True
    try:
        if logical == "integer":
            int(v)
        elif logical == "number":
            float(v)
        elif logical == "boolean":
            return v.strip().lower() in {"true", "false", "0", "1"}
        elif logical == "date":
            dt.datetime.strptime(v, (fmt or "yyyy-MM-dd").replace("yyyy", "%Y").replace("MM", "%m").replace("dd", "%d"))
    except ValueError:
        return False
    return True


def _measure(rule: dict, rows: list[dict], prop: str | None) -> int | None:
    metric = rule.get("metric")
    args = rule.get("arguments") or {}
    values = [r.get(prop) for r in rows] if prop else []
    if metric == "rowCount":
        return len(rows)
    if metric == "nullValues":
        return sum(1 for v in values if _is_blank(v))
    if metric == "missingValues":
        missing = {str(m) for m in args.get("missingValues", []) if m is not None}
        return sum(1 for v in values if _is_blank(v) or str(v) in missing)
    if metric == "invalidValues":
        valid = args.get("validValues")
        pattern = args.get("pattern")
        bad = 0
        for v in values:
            if _is_blank(v):
                continue
            if valid is not None and v not in {str(x) for x in valid}:
                bad += 1
            elif pattern and not re.fullmatch(pattern, v):
                bad += 1
        return bad
    if metric == "duplicateValues":
        keys = args.get("properties") or ([prop] if prop else [])
        seen, dup = set(), 0
        for r in rows:
            k = tuple(r.get(x) for x in keys)
            if any(_is_blank(x) for x in k):
                continue
            dup += k in seen
            seen.add(k)
        return dup
    return None


def dqcheck(contract_path: str, data_path: str, object_name: str | None = None) -> int:
    """Run an ODCS data contract's library quality rules (plus required, unique and type checks) on a CSV."""
    with open(contract_path, encoding="utf-8") as f:
        contract = yaml.safe_load(f)
    objects = contract.get("schema") or []
    obj = next((o for o in objects if o.get("name") == object_name), None) if object_name else (objects[0] if len(objects) == 1 else None)
    if obj is None:
        print("Name the schema object to check: " + ", ".join(o.get("name", "?") for o in objects))
        return 2
    with open(data_path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    n = len(rows)

    results = []  # (property, rule id, dimension, measured, expectation, status, weight)
    cde_weight = {}
    declared = defaultdict(set)
    required_dims = {}

    def evaluate(rule, prop, weight):
        rid = rule.get("id") or rule.get("name") or rule.get("metric") or rule.get("type", "rule")
        dim = ODCS_DIMENSIONS.get(str(rule.get("dimension", "")).lower(), rule.get("dimension", ""))
        if prop:
            declared[prop].add(dim)
        rtype = rule.get("type", "library")
        if rtype != "library":
            results.append((prop or obj["name"], rid, dim, "", f"{rtype} rule", "SKIP", weight))
            return
        measured = _measure(rule, rows, prop)
        if measured is None:
            results.append((prop or obj["name"], rid, dim, "", f"unsupported metric {rule.get('metric')}", "SKIP", weight))
            return
        value = round(100.0 * measured / n, 4) if rule.get("unit") == "percent" and n else measured
        ops = [(k, rule[k]) for k in OPERATORS if k in rule]
        if not ops:
            results.append((prop or obj["name"], rid, dim, value, "no threshold", "SKIP", weight))
            return
        ok = all(OPERATORS[k](value, t) for k, t in ops)
        expect = ", ".join(f"{k} {t}" for k, t in ops) + (" %" if rule.get("unit") == "percent" else "")
        results.append((prop or obj["name"], rid, dim, value, expect, "PASS" if ok else "FAIL", weight))

    for rule in obj.get("quality", []) or []:
        evaluate(rule, None, 1)
    for p in obj.get("properties", []) or []:
        name = p["name"]
        cp = _custom(p)
        weight = int(cp.get("dgosWeight", 3 if p.get("criticalDataElement") else 1))
        if p.get("criticalDataElement"):
            cde_weight[name] = (cp.get("dgosCdeId", ""), weight)
            dims = cp.get("dgosRequiredDimensions") or []
            required_dims[name] = {DGOS_TO_ODCS.get(str(d).lower(), str(d).lower()) for d in dims}
        if name not in (rows[0].keys() if rows else []):
            results.append((name, "column-present", "completeness", "missing", "column in extract", "FAIL", weight))
            continue
        if p.get("required"):
            evaluate({"id": f"{name}-required", "metric": "nullValues", "mustBe": 0, "dimension": "completeness"}, name, weight)
        if p.get("unique") or p.get("primaryKey"):
            evaluate({"id": f"{name}-unique", "metric": "duplicateValues", "mustBe": 0, "dimension": "uniqueness"}, name, weight)
        fmt = (p.get("logicalTypeOptions") or {}).get("format")
        bad_type = sum(1 for r in rows if not _type_ok(r.get(name), p.get("logicalType"), fmt))
        results.append((name, f"{name}-type", "conformity", bad_type, f"logicalType {p.get('logicalType')}", "PASS" if bad_type == 0 else "FAIL", weight))
        declared[name].add("conformity")
        for rule in p.get("quality", []) or []:
            evaluate(rule, name, weight)

    print(f"Contract {contract.get('id', '?')} {contract.get('name', '')} v{contract.get('version', '?')} "
          f"(ODCS {contract.get('apiVersion', '?')}), object {obj['name']}, {n} rows from {data_path}")
    print()
    print(f"{'property':32} {'rule':40} {'dimension':13} {'measured':>9}  {'expectation':36} status")
    for prop, rid, dim, val, exp, st, _ in results:
        print(f"{str(prop)[:32]:32} {str(rid)[:40]:40} {str(dim)[:13]:13} {str(val):>9}  {str(exp)[:36]:36} {st}")

    run = [r for r in results if r[5] in ("PASS", "FAIL")]
    failed = [r for r in run if r[5] == "FAIL"]
    wsum = sum(r[6] for r in run)
    score = 100.0 * sum(r[6] for r in run if r[5] == "PASS") / wsum if wsum else 0.0
    print()
    print(f"{len(run)} rules run, {len(failed)} failed, {sum(1 for r in results if r[5] == 'SKIP')} skipped "
          f"(non-library rules run elsewhere).")
    print(f"Weighted pass rate (input to MET-DQ-01, weights per STD-DQ-01 s.2.1): {score:.1f}%")
    # Object-level rules, and SLA latency or frequency on the object, count towards every CDE in it.
    object_dims = {ODCS_DIMENSIONS.get(str(r.get("dimension", "")).lower(), "") for r in obj.get("quality", []) or []}
    for sla in contract.get("slaProperties", []) or []:
        if str(sla.get("property", "")).lower() in {"latency", "ly", "frequency", "fy"} and \
                str(sla.get("element", "")).split(".")[0] == obj["name"]:
            object_dims.add("timeliness")
    for name in required_dims:
        declared[name] |= object_dims
    if required_dims:
        covered = 0
        print("Required dimension coverage by CDE (input to MET-DQ-02):")
        for name, dims in required_dims.items():
            missing = sorted(dims - declared[name])
            covered += not missing
            cde = cde_weight[name][0]
            print(f"  {cde or name}: " + ("all required dimensions have rules" if not missing else "missing " + ", ".join(missing)))
        print(f"  {covered} of {len(required_dims)} CDEs fully covered.")
    return 1 if failed else 0


def main() -> int:
    if len(sys.argv) == 3 and sys.argv[1] == "trace":
        return trace(catalogue(), sys.argv[2])
    if len(sys.argv) in (4, 5) and sys.argv[1] == "dqcheck":
        return dqcheck(*sys.argv[2:])
    if len(sys.argv) in (2, 3) and sys.argv[1] == "export":
        return dgos_toolkit.export(catalogue(), sys.argv[2] if len(sys.argv) == 3 else None)
    if len(sys.argv) in (3, 4) and sys.argv[1] == "dashboard":
        return dgos_toolkit.dashboard(catalogue(), *sys.argv[2:])
    if len(sys.argv) == 3 and sys.argv[1] == "assess":
        return assess(catalogue(), sys.argv[2])
    if len(sys.argv) != 2 or sys.argv[1] not in {"validate", "crosswalk", "scorecard", "selfcheck", "maturity",
                                                  "horizon", "policypack", "calendar", "csa",
                                                  "generate", "coverage"}:
        if len(sys.argv) > 1:
            print(f"Unknown command or wrong number of arguments: {' '.join(sys.argv[1:])}")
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
    elif cmd == "maturity":
        maturity(c)
    elif cmd == "horizon":
        horizon(c)
    elif cmd == "policypack":
        dgos_toolkit.policypack(c)
    elif cmd == "calendar":
        calendar(c)
    elif cmd == "csa":
        csa(c)
    elif cmd == "generate":
        crosswalk(c)
        scorecard(c)
        selfcheck(c)
        maturity(c)
        horizon(c)
        dgos_toolkit.policypack(c)
        calendar(c)
        csa(c)
    else:
        coverage(c)
    return 0


if __name__ == "__main__":
    sys.exit(main())
