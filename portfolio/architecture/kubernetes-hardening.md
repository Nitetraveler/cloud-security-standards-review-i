# Kubernetes Hardening

Author: Tariq Hussain

```mermaid
flowchart TD
    A[Baseline Cluster] --> B[CIS Assessment]
    B --> C[Disable Profiling]
    C --> D[Reassessment]
    D --> E[Declarative Configuration]
    E --> F[Rebuild Cluster]
    F --> G[Restricted PSA]
    G --> H[Negative Test]
    G --> I[Compliant Workload]
    H --> J[Final Validation]
    I --> J
```
