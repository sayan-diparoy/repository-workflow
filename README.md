# repository-workflow

DevOps internship project for creating a branch workflow and protected release path.

## Workflow Diagram
```mermaid
flowchart LR
  A[feature/workflow] -->|PR & Review| B[develop]
  B -->|Release PR| C((Protected main))
## CI Lint & Test Gates
- Workflow config: `.github/workflows/ci.yml`
- Validation script: `scripts/validate_data.py`
- Run locally: `python scripts/validate_data.py`

## Validation Summary & Evidence
- See `validation-template.csv` for Normal Case, Missing Input (no silent imputation), and Constraint Violation records.
- CI checks run on pull requests targeting `main` and `develop`.

## Assumptions & Limitations
- Uses synthetic/practice data (`practice-data.csv`); missing fields are preserved without silent replacement.
## Containerize Demo

- **Non-root container:** `Dockerfile` runs as `appuser` (UID != 0) on `python:3.11-slim` with `practice-data.csv` and `scripts/validate_data.py`.
- **Environment config:** `.env.example` defines `DATA_PATH` and `APP_ENV`; `.dockerignore` excludes `.git`, `.github`, `__pycache__`, `*.pyc`, and `.env`.
- **Inputs & assumptions:** Uses `practice-data.csv` (`duration_seconds` column) with no silent imputation; synthetic cases are documented below.
- **Limitations:** Local Docker CLI run is verified via CI runner checks; production secrets are not bundled in the image.

### Validation Cases

| Case | Type | Expected Result | Observed Result | Evidence |
| --- | --- | --- | --- | --- |
| VC-01 | Normal Case | Container builds and validates `practice-data.csv` cleanly | Passed validation in CI | PR #18 / Actions run screenshot |
| VC-02 | Missing Input | Missing values are not silently imputed | Preserved/flagged without silent edit | `scripts/validate_data.py` check |
| VC-03 | Constraint Violation | Runs as non-root user (`UID != 0`) and rejects invalid data | Verified non-root UID in CI | CI `id -u` check |
## Deployment & Rollback Validation

- **Workflow:** `.github/workflows/rollback-check.yml` verifies baseline data (`practice-data.csv`), simulates a failed deployment candidate, and rolls back to the known-good state.
- **Inputs & assumptions:** Uses `practice-data.csv` as the baseline input; synthetic failure simulation runs in an isolated CI step without mutating repository history after rollback.
- **Limitations:** Simulated CI rollback rather than live cloud/Kubernetes traffic shifting; secrets and production credentials are out of scope.

### Rollback Validation Cases

| Case | Type | Expected Result | Observed Result | Evidence |
| --- | --- | --- | --- | --- |
| VR-01 | Baseline Check | Known-good `practice-data.csv` passes validation | Passed in CI | `rollback-check.yml` baseline step |
| VR-02 | Failed Deployment | Broken candidate is caught by validation gate | Failed as expected | CI candidate simulation log |
| VR-03 | Rollback Recovery | Restored baseline passes validation again | Recovered cleanly | CI rollback screenshot/log |
