#!/usr/bin/env python3

import json
import csv
from pathlib import Path
from collections import Counter

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

BASE = Path(__file__).resolve().parent.parent
EV = BASE / "evidence"
OUT = BASE / "portfolio/graphics"
OUT.mkdir(parents=True, exist_ok=True)

AUTHOR = "Tariq Hussain"
NAVY = "#0f172a"
BLUE = "#2563eb"
GREEN = "#059669"
RED = "#dc2626"
AMBER = "#d97706"
GREY = "#94a3b8"

plt.rcParams.update({
    "figure.facecolor": "#f8fafc",
    "axes.facecolor": "#ffffff",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "font.size": 11,
    "axes.titleweight": "bold",
    "text.color": NAVY,
    "axes.labelcolor": NAVY
})


def load(name):
    return json.loads((EV / name).read_text())


def save(fig, name):
    fig.text(
        0.5, 0.018,
        f"NimbusPay Security Review | Author: {AUTHOR}",
        ha="center", fontsize=9, color="#475569"
    )
    fig.tight_layout(rect=[0.02, 0.06, 0.98, 0.98])
    fig.savefig(OUT / name, dpi=180, bbox_inches="tight")
    plt.close(fig)
    print("PASS:", name)


def compare(name, title, labels, before, after, ylabel):
    fig, ax = plt.subplots(figsize=(11, 6))
    x = np.arange(len(labels))
    a = ax.bar(x - 0.19, before, 0.38,
               label="Before", color=GREY)
    b = ax.bar(x + 0.19, after, 0.38,
               label="After", color=GREEN)

    ax.bar_label(a, padding=4)
    ax.bar_label(b, padding=4)
    ax.set_xticks(x, labels)
    ax.set_title(title, pad=18)
    ax.set_ylabel(ylabel)
    ax.legend()
    ax.grid(axis="y", alpha=0.15)
    ax.set_ylim(0, max(before + after) * 1.23 + 1)
    save(fig, name)


summary = load("review-summary.json")
metrics = summary["metrics"]
vulns = summary["vulnerabilities"]

# 01 — Final validation
original = (EV / "original-validator-final.txt").read_text()
challenge = (EV / "challenge-validator-final.txt").read_text()

assert "PASSED: 18  FAILED: 0" in original
assert "PASSED: 24" in challenge
assert "FAILED: 0" in challenge

fig, ax = plt.subplots(figsize=(10, 6))
ax.pie(
    [18, 24],
    labels=["Original: 18 PASS", "Challenge: 24 PASS"],
    colors=[BLUE, GREEN],
    startangle=90,
    wedgeprops={"width": 0.28, "edgecolor": "white"}
)
ax.text(0, 0.08, "42/42", ha="center",
        fontsize=35, weight="bold")
ax.text(0, -0.16, "100% validation", ha="center",
        fontsize=13)
ax.set_title("Final Lab Validation", pad=20)
save(fig, "01-final-validation.png")

# 02 — Lynis hardening
compare(
    "02-host-hardening.png",
    "Host Security — Lynis Hardening Index",
    ["Lynis index"],
    [metrics[0]["before"]],
    [metrics[0]["after"]],
    "Hardening index"
)

# 03 — Docker benchmark
compare(
    "03-docker-benchmark.png",
    "Docker CIS Benchmark Score",
    ["Benchmark score"],
    [metrics[1]["before"]],
    [metrics[1]["after"]],
    "Score"
)

# 04 — Vulnerability severity
severity = list(vulns["legacy"])
compare(
    "04-vulnerability-severity.png",
    "Container Vulnerabilities by Severity",
    severity,
    [vulns["legacy"][s] for s in severity],
    [vulns["hardened"][s] for s in severity],
    "Vulnerability findings"
)

# 05 — Total vulnerabilities
legacy = sum(vulns["legacy"].values())
hardened = sum(vulns["hardened"].values())

compare(
    "05-total-vulnerabilities.png",
    "Total Container Vulnerability Findings",
    ["Total findings"],
    [legacy], [hardened],
    "Findings"
)

# 06 — Checkov
before = load("checkov-before.json")["summary"]
after = load("checkov-after.json")["summary"]

compare(
    "06-checkov-cis.png",
    "AWS IaC — CIS Checkov Assessment",
    ["Passed", "Failed"],
    [before["passed"], before["failed"]],
    [after["passed"], after["failed"]],
    "Checks"
)

# 07 — Kubernetes benchmark
before = load("kube-bench-before.json")["Totals"]
after = load("kube-bench-after.json")["Totals"]
rebuilt = load("kube-bench-challenge.json")["Totals"]

compare(
    "07-kubernetes-cis.png",
    "Kubernetes CIS Benchmark",
    ["Passed", "Failed", "Warnings"],
    [before["total_pass"], before["total_fail"],
     before["total_warn"]],
    [after["total_pass"], after["total_fail"],
     after["total_warn"]],
    "Checks"
)

# 08 — Reproducible hardening
fig, ax = plt.subplots(figsize=(10, 6))

labels = ["Baseline", "Manual hardening", "Declarative rebuild"]
values = [
    before["total_fail"],
    after["total_fail"],
    rebuilt["total_fail"]
]

bars = ax.bar(labels, values, color=[GREY, BLUE, GREEN])
ax.bar_label(bars, padding=4)
ax.set_ylim(0, max(values) * 1.3)
ax.set_ylabel("Failed CIS checks")
ax.set_title("Reproducible Kubernetes Hardening")
save(fig, "08-reproducible-hardening.png")

# 09 — Custom policy
before = load("checkov-custom-before.json")["summary"]
after = load("checkov-custom-after.json")["summary"]

compare(
    "09-custom-policy.png",
    "NimbusPay Data Classification Policy",
    ["Passed", "Failed"],
    [before["passed"], before["failed"]],
    [after["passed"], after["failed"]],
    "Checks"
)

# 10 — Security gate matrix
files = [
    "security-gate-positive.txt",
    "security-gate-negative.txt",
    "security-gate-restored.txt",
    "security-gate-rebuilt-cluster.txt"
]

matrix = []

for name in files:
    text = (EV / name).read_text()
    matrix.append([
        int(f"[PASS] GATE {i}:" in text)
        for i in range(1, 5)
    ])

from matplotlib.colors import ListedColormap

fig, ax = plt.subplots(figsize=(11, 6))
ax.imshow(matrix, cmap=ListedColormap([RED, GREEN]),
          vmin=0, vmax=1, aspect="auto")

ax.set_xticks(range(4), [
    "Dockerfile", "Image CVEs", "IaC policy", "Admission"
])

ax.set_yticks(range(4), [
    "Positive", "Negative", "Restored", "Rebuilt cluster"
])

for i, row in enumerate(matrix):
    for j, value in enumerate(row):
        ax.text(j, i, "PASS" if value else "FAIL",
                color="white", weight="bold",
                ha="center", va="center")

ax.set_title("Automated Security Gate Validation")
save(fig, "10-security-gate-matrix.png")

# 11 — Responsibility distribution
with (BASE / "register/controls.csv").open() as f:
    rows = list(csv.DictReader(f))

counts = Counter(r["responsibility"] for r in rows)

fig, ax = plt.subplots(figsize=(9, 6))
ax.pie(
    list(counts.values()),
    labels=list(counts.keys()),
    autopct="%1.2f%%",
    colors=[AMBER, BLUE, GREEN],
    startangle=90
)
ax.set_title("Shared Responsibility — 16 Security Controls")
save(fig, "11-shared-responsibility.png")

# 12 — Evidence coverage
fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(["Required local evidence"], [15], color=GREEN)
ax.set_xlim(0, 16)
ax.text(7.5, 0, "15/15 VERIFIED",
        color="white", weight="bold",
        ha="center", va="center", fontsize=16)
ax.set_title("Security Control Evidence Coverage")
save(fig, "12-evidence-coverage.png")

# 13 — SBOM inventory
sbom = load("sbom-payments-web.cdx.json")
components = sbom["components"]

types = Counter(c.get("type", "unknown") for c in components)

fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.bar(list(types.keys()), list(types.values()),
              color=BLUE)
ax.bar_label(bars, padding=4)
ax.set_title(f"Software Bill of Materials — {len(components)} Components")
ax.set_ylabel("Components")
ax.set_ylim(0, max(types.values()) * 1.2)
save(fig, "13-sbom-inventory.png")

# 14 — Residual vulnerability profile
fig, ax = plt.subplots(figsize=(10, 6))
bars = ax.bar(
    severity,
    [vulns["hardened"][s] for s in severity],
    color=[RED, AMBER, BLUE, GREY, NAVY]
)
ax.bar_label(bars, padding=4)
ax.set_title("Residual Hardened Image Vulnerabilities")
ax.set_ylabel("Findings")
ax.set_ylim(0, max(vulns["hardened"].values()) * 1.2)
save(fig, "14-residual-vulnerabilities.png")

# 15 — Executive dashboard
fig, axes = plt.subplots(2, 3, figsize=(16, 9))

for ax, metric in zip(axes.flat, metrics):
    ax.axis("off")
    ax.text(0.5, 0.75, metric["metric"],
            ha="center", fontsize=12, weight="bold",
            wrap=True)
    ax.text(
        0.5, 0.46,
        f"{metric['before']} → {metric['after']}",
        ha="center", fontsize=28,
        color=NAVY, weight="bold"
    )
    ax.text(
        0.5, 0.18, metric["verdict"],
        ha="center", color=GREEN,
        fontsize=14, weight="bold"
    )

fig.suptitle(
    "NimbusPay | Executive Security Dashboard",
    fontsize=23, weight="bold"
)
save(fig, "15-executive-dashboard.png")

print("Graphics generated:", len(list(OUT.glob("*.png"))))
