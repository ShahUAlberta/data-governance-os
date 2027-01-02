# Examples

Worked examples that run against the DGOS tools. Everything here is illustrative: names, systems, identifiers and amounts are made up.

## Data contract and runnable DQ checks
- [data-contracts/loan-facility-balances.odcs.yaml](data-contracts/loan-facility-balances.odcs.yaml): a data contract in [Open Data Contract Standard](https://bitol-io.github.io/open-data-contract-standard/latest/home) (ODCS) v3.2.0 format for the interface that carries CDE-DOM03-001 (outstanding principal balance, from the [CDE inventory template](../templates/cde-inventory.csv)) to regulatory reporting.
- [data/loan-facility-balances-sample.csv](data/loan-facility-balances-sample.csv): a 12-row month-end extract.

Run the checks:

```
python tools/dgos.py dqcheck examples/data-contracts/loan-facility-balances.odcs.yaml examples/data/loan-facility-balances-sample.csv
```

`dqcheck` runs the contract's ODCS library rules (`rowCount`, `nullValues`, `missingValues`, `invalidValues`, `duplicateValues`, with `mustBe`-style thresholds in rows or percent), plus checks implied by `required`, `unique` or `primaryKey`, and `logicalType` (the type check covers integer, number, boolean and date). Rules of other types (for example `sql`) are listed as skipped, because they run in the warehouse or DQ tool. It exits 1 if any rule fails, so it can gate a pipeline. CI runs it on this example.

DGOS reads three optional `customProperties` on a CDE property: `dgosCdeId`, `dgosWeight` (STD-DQ-01 §2.1 weight) and `dgosRequiredDimensions` (STD-DQ-01 §1 dimensions; validity maps to the ODCS `conformity` dimension).

## How the output feeds the DQ metrics

| Metric | What `dqcheck` gives | What else is needed |
|---|---|---|
| MET-DQ-01 CDE quality score | Weighted pass rate for the extract | Aggregate across all CDE interfaces and runs in the period |
| MET-DQ-02 DQ rule coverage | Whether each CDE has rules for every required dimension (object-level rules and SLA latency or frequency count for all CDEs in the object) | Repeat for every CDE in the inventory |
| MET-DQ-03 DQ issue ageing | n/a: a process metric | DQ issue register (STD-DQ-01 §4) |
| MET-DQ-04 Regulatory report restatements | n/a: a process metric | Report inventory and incident log (STD-RPT-01, INC-DQ-02) |

A failed rule on a regulatory reporting CDE at red opens INC-DQ-01 ([PB-DQ-01](../docs/06-respond/playbooks/PB-DQ-01-dq-threshold-breach.md)).

## Maturity assessment
- [maturity/assessment-example.csv](maturity/assessment-example.csv): an illustrative completed copy of the [maturity assessment workbook](../docs/generated/maturity-assessment.md) for a programme in its first year. Answers and evidence references are made up.

Score it:

```
python tools/dgos.py assess examples/maturity/assessment-example.csv
```

`assess` prints each capability's level, its target from `catalogue/maturity.yaml`, the gap and the first unmet criterion, then the average, the lowest capability and the share at target (MET-GOV-13). It warns when criteria are missing, unanswered or marked Y without an evidence reference, and when the file has criteria the model no longer has (for example after a control is retired). CI runs it on this example.

## Dashboard values
- [dashboard/metric-values-example.csv](dashboard/metric-values-example.csv): illustrative values for 17 metrics in one quarter. Columns: `metric_id`, `period`, `value`, `rag_override` (optional, to set the status by hand) and `commentary`.

Build the dashboard:

```
python tools/dgos.py dashboard examples/dashboard/metric-values-example.csv
```

It writes `dist/dashboard.html`: counts by status, a table by audience and every reported metric with its status (computed from the thresholds in `catalogue/metrics.yaml`, shown with an icon and label as well as a colour), target, owning control and commentary. CI builds it from this example.

