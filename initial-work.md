# Initial Work & Input Assumptions

## Dataset Overview
- Source file: `practice-data.csv` (simulated/practice delivery pipeline input)
- Expected input columns: `run_id`, `stage`, `status`, `duration`, `seconds`, `version`
- Policy: Preserve original field names and units; do NOT silently replace or impute missing values.

## Field & Unit Assumptions
- `run_id`: Unique identifier for each pipeline run
- `stage`: Pipeline stage name (e.g., build, test, deploy, release)
- `status`: Execution outcome (e.g., passed, failed, skipped, pending)
- `duration`: Reported duration value (confirm exact unit/scaling before aggregation)
- `seconds`: Elapsed time in seconds (verify consistency against `duration`)
- `version`: Release or build version identifier

## Constraints & Workflow Rules
- `main` is protected; changes move through feature/patch branches and Pull Requests.
- Synthetic/practice inputs only; no real production credentials or external systems.
