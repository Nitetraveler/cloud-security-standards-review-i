# Implementation Decisions

Author: Tariq Hussain

- Ubuntu 24.04.5 was used instead of Ubuntu 22.04.
- Existing Docker installation was retained.
- Temporary swap supported the constrained instance.
- Invalid SSH configuration was tested independently.
- A separate second SSH login was not recorded.
- Legacy container ports were bound to loopback.
- Legacy host filesystem mount was read-only.
- Trivy database retrieval required GHCR recovery.
- Initial scanner errors were not counted as valid rejection.
- Diagnostic exit code 42 identified vulnerability rejection.
- Pinned Trivy version was retained.
- Six image compliance checks passed automatically.
- Six manual image compliance checks remained unassessed.
- No actual AWS infrastructure was provisioned.
- A single-node kind cluster was used.
- Platform-specific image import resolved compatibility issues.
- The original validator was reconstructed from lab instructions.
- Register validation and report generation were reconstructed.
- Byte-for-byte starter file identity was not established.
- All original acceptance criteria were retained.
- Both final validators passed.
- Original assessment checksums were preserved.
- Sensitive fixtures and selected raw configurations remain local.
- Docker Bench Security is referenced by its upstream commit.
- Provider attestation remains independently unverified.

See evidence/residual-risk-report.md for remaining findings.
