# Cloud Security Standards Review I

## NimbusPay - DevSecOps Security Assurance

**Author:** Tariq Hussain

**Completed:** 1 December 2026

**Environment:** Ubuntu 24.04.5 LTS

**Final validation:** 42/42 PASS

![Validation](https://img.shields.io/badge/Validation-42%2F42_PASS-brightgreen)
![Controls](https://img.shields.io/badge/Security_Controls-16-blue)
![Evidence](https://img.shields.io/badge/Evidence-15%2F15-brightgreen)
![Domain](https://img.shields.io/badge/Domain-DevSecOps-blue)

## Executive Summary

An evidence-driven cloud security standards review
for NimbusPay, a simulated payments organisation.

The project integrates Linux host hardening, Docker
security, software supply-chain assurance, Terraform
security, Kubernetes hardening and policy-as-code.

All seven main tasks and four challenges were completed.

## Executive Dashboard

![Dashboard](portfolio/graphics/15-executive-dashboard.png)

## Final Validation

| Assessment | Result |
|---|---:|
| Original validator | 18/18 PASS |
| Challenge validator | 24/24 PASS |
| Combined validation | 42/42 PASS |
| Security controls | 16 |
| Required evidence | 15/15 |
| Missing evidence | 0 |
| Assessed metric gaps | 0 |

The combined validators include overlapping checks.

![Validation](portfolio/graphics/01-final-validation.png)

## Standards and Frameworks

- CIS Ubuntu Benchmark
- CIS Docker Benchmark
- CIS AWS Foundations Benchmark v1.4.0
- CIS Kubernetes Benchmark v1.8
- NIST SP 800-53
- ISO/IEC 27001:2022 Annex A
- CSA Cloud Controls Matrix
- Kubernetes Restricted Pod Security Standards
- NimbusPay NP-STD-07

## Technology Stack

| Tool | Purpose |
|---|---|
| Ubuntu | Host platform |
| Lynis | Host security assessment |
| Docker | Container runtime |
| Docker Bench Security | Docker CIS assessment |
| Trivy | Vulnerabilities, secrets, SBOM and configuration |
| Checkov | Infrastructure and custom policies |
| Terraform | AWS infrastructure definitions |
| kind | Local Kubernetes |
| kubectl | Kubernetes administration |
| kube-bench | Kubernetes CIS assessment |
| Python | Reporting, validation and graphics |
| GitHub | Source and evidence management |

## Security Improvements

| Metric | Before | After |
|---|---:|---:|
| Lynis hardening index | 59 | 65 |
| Docker benchmark score | 8 | 29 |
| Docker warnings | 44 | 26 |
| Total image vulnerability findings | 1150 | 235 |
| Critical image vulnerability findings | 31 | 0 |
| Checkov failures | 13 | 0 |
| Kubernetes CIS failures | 11 | 8 |
| Kubernetes profiling failures | 3 | 0 |
| Trivy IaC HIGH/CRITICAL findings | 10 | 2 |

## Main Tasks

### Task 1 - Security Standards Crosswalk

Mapped security controls to CIS, NIST, ISO and CSA CCM.

### Task 2 - Host Hardening

Applied SSH and kernel hardening and measured improvement.

![Host](portfolio/graphics/02-host-hardening.png)

### Task 3 - Docker Security

Hardened daemon settings and container runtime controls.

![Docker](portfolio/graphics/03-docker-benchmark.png)

### Task 4 - Image Security

Achieved a 79.57 percent reduction in vulnerability findings.

![Severity](portfolio/graphics/04-vulnerability-severity.png)

![Vulnerabilities](portfolio/graphics/05-total-vulnerabilities.png)

Generated a CycloneDX SBOM with 89 components.

![SBOM](portfolio/graphics/13-sbom-inventory.png)

### Task 5 - Infrastructure Security

Remediated all 13 failed scoped Checkov checks.

![Checkov](portfolio/graphics/06-checkov-cis.png)

### Task 6 - Kubernetes Security

Disabled control-plane profiling and enforced restricted
Pod Security Admission.

![Kubernetes](portfolio/graphics/07-kubernetes-cis.png)

### Task 7 - Security Assurance Report

Generated a consolidated evidence-backed assessment.

## Challenge Requirements

### C1 - Custom Classification Policy

Enforced approved DataClassification tags on S3 and EBS.

![Policy](portfolio/graphics/09-custom-policy.png)

### C2 - Automated Security Gates

Verified positive, negative and restored configurations.

![Gates](portfolio/graphics/10-security-gate-matrix.png)

### C3 - Reproducible Kubernetes Hardening

Rebuilt the cluster using declarative configuration.

![Rebuild](portfolio/graphics/08-reproducible-hardening.png)

### C4 - Extended Security Register

Expanded the register to sixteen controls.

![Responsibility](portfolio/graphics/11-shared-responsibility.png)

![Evidence](portfolio/graphics/12-evidence-coverage.png)

## Residual Risks

![Residual vulnerabilities](portfolio/graphics/14-residual-vulnerabilities.png)

Remaining findings include eight Kubernetes CIS failures,
59 Kubernetes benchmark warnings, two Terraform findings
and non-critical image vulnerabilities.

Four lab exceptions were documented.

Provider attestation was not independently verified.

Successful lab validation is not equivalent to full
production compliance or security certification.

## Repository Structure

| Directory | Purpose |
|---|---|
| register | Security control register |
| host | SSH, kernel and Docker configuration |
| app | Insecure and hardened application |
| iac | Terraform baseline and remediation |
| k8s | Kubernetes and kind manifests |
| policies | Custom security policy |
| tools | Validators, reporting and automation |
| evidence | Assessment reports and execution evidence |
| portfolio | Graphics and architecture diagrams |
| docs | Implementation and reproduction documentation |

## Architecture

- [Security architecture](portfolio/architecture/security-architecture.md)
- [Automated gates](portfolio/architecture/security-gates.md)
- [Kubernetes hardening](portfolio/architecture/kubernetes-hardening.md)
- [Shared responsibility](portfolio/architecture/shared-responsibility.md)
- [Evidence workflow](portfolio/architecture/evidence-workflow.md)

## Documentation and Evidence

- [Implementation decisions](docs/IMPLEMENTATION.md)
- [Reproduction guide](docs/REPRODUCTION.md)
- [Security controls](register/controls.csv)
- [Final security report](evidence/review-report.md)
- [Residual risks](evidence/residual-risk-report.md)
- [Original validation](evidence/original-validator-final.txt)
- [Challenge validation](evidence/challenge-validator-final.txt)
- [Machine-readable summary](evidence/review-summary.json)
- [Software bill of materials](evidence/sbom-payments-web.cdx.json)

## Validation

Run on the fully configured live lab instance:

```bash
source lab.sh
bash check-lab.sh
bash validate-challenge-aware.sh
```

## Regenerate Graphics

```bash
python tools/build_portfolio.py
```

## Evidence Integrity

```bash
sha256sum -c evidence/SHA256SUMS
```

## Author

**Tariq Hussain**

DevSecOps | Cloud Security | AIOps | Kubernetes |
Security Assurance | Infrastructure Automation
