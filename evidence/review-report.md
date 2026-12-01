# NimbusPay Cloud Security Standards Review - Summary

**Author:** Tariq Hussain

**Generated (UTC):** 2026-12-01T19:47:57.409888+00:00

## Security improvement metrics

| Metric | Before | After | Verdict |
|---|---:|---:|---|
| Host hardening index (Lynis) | 59 | 65 | IMPROVED |
| Docker CIS benchmark score | 8 | 29 | IMPROVED |
| Image CRITICAL vulnerabilities | 31 | 0 | MEETS |
| IaC CIS AWS failed checks | 13 | 0 | MEETS |
| Kubernetes CIS failed checks | 11 | 8 | IMPROVED |
| Pod Security restricted enforced | No | Yes | MEETS |

## Control register

| Control | Domain | CIS | NIST 800-53 | ISO 27001:2022 | Responsibility | Evidence |
|---|---|---|---|---|---|---|
| NP-01 | Physical security | N/A (provider scope) | PE-3 | A.7.2 | Provider | attestation |
| NP-02 | Host hardening | CIS Ubuntu 22.04 s1-s5 | CM-6 | A.8.9 | Customer | present |
| NP-03 | Remote administration | CIS Ubuntu 22.04 s5.2 | AC-17 | A.8.20 | Customer | present |
| NP-04 | Container platform | CIS Docker 1.6 s2 | CM-6 | A.8.9 | Customer | present |
| NP-05 | Container runtime | CIS Docker 1.6 s5 | CM-7 | A.8.9 | Customer | present |
| NP-06 | Vulnerability management | CIS Docker 1.6 s4 | RA-5;SI-2 | A.8.8 | Customer | present |
| NP-07 | Software inventory | N/A (supply chain) | CM-8 | A.5.9 | Customer | present |
| NP-08 | Secrets management | CIS Docker 1.6 s4 | IA-5(7) | A.5.17 | Customer | present |
| NP-09 | Least privilege | CIS AWS 1.4.0 1.16 | AC-6 | A.8.2 | Customer | present |
| NP-10 | Authentication | CIS AWS 1.4.0 1.8;1.9 | IA-5 | A.5.17 | Customer | present |
| NP-11 | Logging | CIS AWS 1.4.0 3.1;3.2;3.7 | AU-2 | A.8.15 | Customer | present |
| NP-12 | Encryption | CIS AWS 1.4.0 2.2.1;3.8 | SC-28;SC-12 | A.8.24 | Shared | present |
| NP-13 | Network security | CIS AWS 1.4.0 5.2;2.1.5 | SC-7 | A.8.20 | Customer | present |
| NP-14 | Kubernetes control plane | CIS Kubernetes 1.8 s1 | CM-6 | A.8.9 | Customer | present |
| NP-15 | Workload isolation | CIS Kubernetes 1.8 s5.2 | AC-6;CM-7 | A.8.9 | Customer | present |
| NP-16 | Data classification | N/A (NimbusPay NP-STD-07) | CM-8 | A.5.12 | Customer | present |

## Shared responsibility

- Total controls: 16
- Customer: 14
- Shared: 1
- Provider: 1
- Missing evidence: 0

Provider attestation is outside the local lab scope.
No provider certification has been independently verified.

## Accepted exceptions

- Docker userland-proxy left enabled (CIS Docker s2): published ports on 127.0.0.1 depend on it; compensating control: ports bound to loopback only.
- Daemon-wide no-new-privileges not set (CIS Docker s2): conflicts with privileged kind nodes; applied per container instead.
- kind node containers run privileged (CIS Docker s5): lab-only Kubernetes; not permitted in production.
- Remaining Lynis suggestions (e.g. SSH Port, MaxSessions) accepted for this environment; review in next cycle.

## Assessment conclusion

- Metric gaps or regressions: 0
- Missing control evidence: 0

Results demonstrate the targeted lab controls.
They do not establish full CIS, NIST, ISO or CSA compliance.
Residual findings require separate risk assessment.

