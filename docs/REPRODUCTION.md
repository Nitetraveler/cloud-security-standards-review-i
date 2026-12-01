# Reproduction Guide

Author: Tariq Hussain

## Environment

Use a dedicated disposable Ubuntu instance.

Prefer 8 GB RAM and maintain a second SSH session.

Review evidence/tool-versions.txt for exact tool versions.

Install Docker, Lynis, Trivy, kind, kubectl and Checkov.

## Python Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r evidence/python-dependencies-final.txt
```

## Docker Benchmark

Clone the official docker/docker-bench-security repository
into tools/docker-bench-security.

Checkout the commit recorded in
evidence/docker-bench-upstream-commit.txt.

## Host Security

Capture Lynis baseline results before making changes.

Review the SSH and sysctl configurations in host/.

Validate SSH configuration before reloading SSH.

Verify a separate SSH connection.

Capture the remediated Lynis assessment.

## Docker Security

Review and validate host/daemon.json before installation.

Capture Docker Bench assessments before and after hardening.

Use isolated containers and loopback port bindings.

## Application Security

Build app/hardened as nimbus/payments-web:1.0.

Scan configuration, vulnerabilities and secrets using Trivy.

Generate a CycloneDX SBOM.

The insecure settings example contains no real credentials.

## Infrastructure Security

Scan iac/baseline and iac/remediated using Checkov.

Use the check IDs in iac/cis-aws-checks.txt.

Evaluate policies/np_std_07.yaml using Checkov.

Do not apply the illustrative Terraform to AWS.

## Kubernetes Security

Create the cluster using k8s/kind-hardened.yaml.

Create the payments namespace with restricted PSA v1.30.

Apply k8s/payments-api-pod.yaml.

Run the benchmark using k8s/kube-bench-job.yaml.

Verify all three profiling controls pass.

Verify rejection of an insecure workload.

## Validation and Reporting

With the complete live lab environment available:

```bash
source lab.sh
bash tools/gate.sh
python tools/build_report.py
bash check-lab.sh
bash validate-challenge-aware.sh
python tools/build_portfolio.py
```

## Cleanup

Preserve source, reports and original assessment evidence.

Remove only lab-specific runtime resources.

Restore original host configuration where appropriate.

Revoke temporary credentials after submission.

This is a guided reproduction reference, not a fully
automated clean-room installation script.
