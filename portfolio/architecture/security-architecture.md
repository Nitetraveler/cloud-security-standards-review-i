# Security Architecture

Author: Tariq Hussain

```mermaid
flowchart TD
    A[Security Standards] --> B[Control Register]
    B --> C[Host Security]
    B --> D[Docker Security]
    B --> E[Supply Chain]
    B --> F[Terraform]
    B --> G[Kubernetes]
    C --> H[Evidence Collection]
    D --> H
    E --> H
    F --> H
    G --> H
    H --> I[Validation]
    I --> J[Security Report]
```
