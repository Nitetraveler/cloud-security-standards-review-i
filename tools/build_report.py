#!/usr/bin/env python3

import csv
import json
from pathlib import Path
from datetime import datetime, timezone
from collections import Counter

BASE = Path(__file__).resolve().parent.parent
EV = BASE / "evidence"
REGISTER = BASE / "register/controls.csv"

SEVERITIES = (
    "CRITICAL", "HIGH", "MEDIUM", "LOW", "UNKNOWN"
)

EXCEPTIONS = [
    "Docker userland-proxy left enabled (CIS Docker s2): "
    "published ports on 127.0.0.1 depend on it; "
    "compensating control: ports bound to loopback only.",

    "Daemon-wide no-new-privileges not set (CIS Docker s2): "
    "conflicts with privileged kind nodes; "
    "applied per container instead.",

    "kind node containers run privileged (CIS Docker s5): "
    "lab-only Kubernetes; not permitted in production.",

    "Remaining Lynis suggestions (e.g. SSH Port, MaxSessions) "
    "accepted for this environment; review in next cycle."
]


def lynis_index(path):
    for line in path.read_text().splitlines():
        if line.startswith("hardening_index="):
            return int(line.split("=", 1)[1])

    raise ValueError(f"Hardening index missing: {path}")


def trivy_severity_counts(path):
    counts = dict.fromkeys(SEVERITIES, 0)
    data = json.loads(path.read_text())

    for result in data.get("Results") or []:
        for vuln in result.get("Vulnerabilities") or []:
            severity = vuln.get("Severity", "UNKNOWN")

            if severity not in counts:
                severity = "UNKNOWN"

            counts[severity] += 1

    return counts


def checkov_failed(path):
    data = json.loads(path.read_text())

    if isinstance(data, list):
        return sum(
            int(item["summary"]["failed"])
            for item in data
        )

    return int(data["summary"]["failed"])


def docker_bench_score(path):
    return int(json.loads(path.read_text())["score"])


def kube_bench_fail(path):
    return int(
        json.loads(path.read_text())["Totals"]["total_fail"]
    )


def verdict(before, after, lower_is_better, target=None):
    if target is not None:
        return "MEETS" if after == target else "GAP"

    if before == after:
        return "UNCHANGED"

    improved = (
        after < before if lower_is_better
        else after > before
    )

    return "IMPROVED" if improved else "REGRESSED"


def load_register():
    with REGISTER.open(newline="") as f:
        rows = list(csv.DictReader(f))

    for row in rows:
        if row["responsibility"] == "Provider":
            row["evidence_status"] = "attestation"
        else:
            path = BASE / row["evidence_file"]
            row["evidence_status"] = (
                "present" if path.is_file()
                and path.stat().st_size > 0
                else "MISSING"
            )

    return rows


def main():
    legacy = trivy_severity_counts(
        EV / "trivy-legacy.json"
    )

    hardened = trivy_severity_counts(
        EV / "trivy-hardened.json"
    )

    psa = (
        "violates PodSecurity"
        in (EV / "psa-rejection.txt").read_text()
    )

    measurements = [
        (
            "Host hardening index (Lynis)",
            lynis_index(EV / "lynis-before.dat"),
            lynis_index(EV / "lynis-after.dat"),
            False, None
        ),
        (
            "Docker CIS benchmark score",
            docker_bench_score(
                EV / "docker-bench-before.log.json"
            ),
            docker_bench_score(
                EV / "docker-bench-after.log.json"
            ),
            False, None
        ),
        (
            "Image CRITICAL vulnerabilities",
            legacy["CRITICAL"],
            hardened["CRITICAL"],
            True, 0
        ),
        (
            "IaC CIS AWS failed checks",
            checkov_failed(EV / "checkov-before.json"),
            checkov_failed(EV / "checkov-after.json"),
            True, 0
        ),
        (
            "Kubernetes CIS failed checks",
            kube_bench_fail(EV / "kube-bench-before.json"),
            kube_bench_fail(EV / "kube-bench-after.json"),
            True, None
        ),
        (
            "Pod Security restricted enforced",
            "No",
            "Yes" if psa else "No",
            False, "Yes"
        )
    ]

    metrics = [
        {
            "metric": name,
            "before": before,
            "after": after,
            "verdict": verdict(
                before, after, lower, target
            )
        }
        for name, before, after, lower, target
        in measurements
    ]

    rows = load_register()

    responsibilities = Counter(
        row["responsibility"] for row in rows
    )

    missing = [
        row["control_id"] for row in rows
        if row["evidence_status"] == "MISSING"
    ]

    gaps = [
        row["metric"] for row in metrics
        if row["verdict"] in ("GAP", "REGRESSED")
    ]

    timestamp = datetime.now(timezone.utc).isoformat()

    lines = [
        "# NimbusPay Cloud Security Standards Review - Summary",
        "",
        "**Author:** Tariq Hussain",
        "",
        f"**Generated (UTC):** {timestamp}",
        "",
        "## Security improvement metrics",
        "",
        "| Metric | Before | After | Verdict |",
        "|---|---:|---:|---|"
    ]

    print("SECURITY IMPROVEMENT METRICS")
    print("-" * 90)

    for row in metrics:
        print(
            f"{row['metric']:43} "
            f"{str(row['before']):>8} "
            f"{str(row['after']):>8} "
            f"{row['verdict']:>12}"
        )

        lines.append(
            f"| {row['metric']} | {row['before']} | "
            f"{row['after']} | {row['verdict']} |"
        )

    lines.extend([
        "",
        "## Control register",
        "",
        "| Control | Domain | CIS | NIST 800-53 | "
        "ISO 27001:2022 | Responsibility | Evidence |",
        "|---|---|---|---|---|---|---|"
    ])

    for row in rows:
        lines.append(
            f"| {row['control_id']} "
            f"| {row['domain']} "
            f"| {row['cis_ref']} "
            f"| {row['nist_800_53']} "
            f"| {row['iso27001_2022']} "
            f"| {row['responsibility']} "
            f"| {row['evidence_status']} |"
        )

    lines.extend([
        "",
        "## Shared responsibility",
        "",
        f"- Total controls: {len(rows)}",
        f"- Customer: {responsibilities['Customer']}",
        f"- Shared: {responsibilities['Shared']}",
        f"- Provider: {responsibilities['Provider']}",
        f"- Missing evidence: {len(missing)}",
        "",
        "Provider attestation is outside the local lab scope.",
        "No provider certification has been independently verified.",
        "",
        "## Accepted exceptions",
        ""
    ])

    for exception in EXCEPTIONS:
        lines.append(f"- {exception}")

    lines.extend([
        "",
        "## Assessment conclusion",
        "",
        f"- Metric gaps or regressions: {len(gaps)}",
        f"- Missing control evidence: {len(missing)}",
        "",
        "Results demonstrate the targeted lab controls.",
        "They do not establish full CIS, NIST, ISO or CSA compliance.",
        "Residual findings require separate risk assessment.",
        ""
    ])

    (EV / "review-report.md").write_text(
        "\n".join(lines) + "\n"
    )

    summary = {
        "author": "Tariq Hussain",
        "generated_utc": timestamp,
        "metrics": metrics,
        "control_count": len(rows),
        "responsibility": dict(responsibilities),
        "missing_evidence": missing,
        "metric_gaps": gaps,
        "accepted_exceptions": EXCEPTIONS,
        "vulnerabilities": {
            "legacy": legacy,
            "hardened": hardened
        }
    }

    (EV / "review-summary.json").write_text(
        json.dumps(summary, indent=2) + "\n"
    )

    print("-" * 90)
    print("Controls:", len(rows))
    print("Responsibilities:", dict(responsibilities))
    print("Missing evidence:", len(missing))
    print("Metric gaps:", len(gaps))
    print("Accepted exceptions:", len(EXCEPTIONS))
    print("Report:", EV / "review-report.md")

    return 1 if missing or gaps else 0


if __name__ == "__main__":
    raise SystemExit(main())
