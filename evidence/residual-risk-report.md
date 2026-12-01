# NimbusPay Residual Security Risks

**Author:** Tariq Hussain

## Kubernetes CIS residual failures

| Control | Finding |
|---|---|
| 1.1.12 | Ensure that the etcd data directory ownership is set to etcd:etcd (Automated) |
| 1.2.5 | Ensure that the --kubelet-certificate-authority argument is set as appropriate (Automated) |
| 1.2.17 | Ensure that the --audit-log-path argument is set (Automated) |
| 1.2.18 | Ensure that the --audit-log-maxage argument is set to 30 or as appropriate (Automated) |
| 1.2.19 | Ensure that the --audit-log-maxbackup argument is set to 10 or as appropriate (Automated) |
| 1.2.20 | Ensure that the --audit-log-maxsize argument is set to 100 or as appropriate (Automated) |
| 4.1.1 | Ensure that the kubelet service file permissions are set to 600 or more restrictive (Automated) |
| 4.1.9 | If the kubelet config.yaml configuration file is being used validate permissions set to 600 or more restrictive (Automated) |

Kubernetes residual failures: 8

Kubernetes warnings: 59

## Residual Terraform findings

| ID | Severity | Finding |
|---|---|---|
| AWS-0104 | CRITICAL | A security group rule should not allow unrestricted egress to any IP address. |
| AWS-0132 | HIGH | S3 encryption should use Customer Managed Keys |

## Container vulnerability exposure

| Severity | Legacy | Hardened |
|---|---:|---:|
| CRITICAL | 31 | 0 |
| HIGH | 312 | 54 |
| MEDIUM | 444 | 85 |
| LOW | 326 | 85 |
| UNKNOWN | 37 | 11 |

## Implementation decisions and limitations

- Ubuntu 24.04 used instead of the referenced Ubuntu 22.04.
- Existing Docker 29.9.0 installation retained.
- Invalid SSH configuration tested separately for safety.
- Independent second-session SSH login was not recorded.
- Legacy container host mount made read-only.
- Published application ports restricted to loopback.
- Single-node kind cluster used for resource efficiency.
- AMD64-specific image import resolved kind compatibility.
- Trivy database download recovery used GHCR.
- Diagnostic vulnerability rejection exit code 42 used.
- Trivy 0.69.3 retained; newer incompatible policy skipped.
- Six automated image compliance checks passed.
- Six manual image compliance checks remain unassessed.
- Terraform assessed statically; no AWS deployment performed.
- Provider attestations not independently verified.
- Report generator reconstructed with additional JSON output.

## Risk treatment

Residual findings remain open for review.
Production deployment requires further remediation,
risk-owner approval and independent validation.

Successful lab checks do not imply complete compliance.
