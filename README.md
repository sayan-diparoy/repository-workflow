# repository-workflow

DevOps internship project for creating a branch workflow and protected release path.

## Workflow Diagram
```mermaid
flowchart LR
  A[feature/workflow] -->|PR & Review| B[develop]
  B -->|Release PR| C((Protected main))
