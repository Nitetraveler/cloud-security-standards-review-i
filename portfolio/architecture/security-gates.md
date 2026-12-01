# Security Gates

Author: Tariq Hussain

```mermaid
flowchart TD
    A[Source] --> B{Dockerfile}
    B -->|Pass| C{Image CVEs}
    C -->|Pass| D{Terraform Policy}
    D -->|Pass| E{Pod Admission}
    E -->|Pass| F[Accepted]
    B -->|Fail| G[Reject]
    C -->|Fail| G
    D -->|Fail| G
    E -->|Fail| G
    G --> H[Remediate]
    H --> A
```
