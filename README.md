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
