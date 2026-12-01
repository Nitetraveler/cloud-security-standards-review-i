#!/usr/bin/env bash

set -uo pipefail

cd "$(dirname "$0")/.." || exit 1

source lab.sh

PASS=0
FAIL=0

gate() {
    local NAME="$1"
    shift

    echo
    echo "========== $NAME =========="

    if "$@"; then
        echo "[PASS] $NAME"
        PASS=$((PASS + 1))
    else
        echo "[FAIL] $NAME"
        FAIL=$((FAIL + 1))
    fi
}

gate "GATE 1: Hardened Dockerfile" \
    trivy config \
    --skip-check-update \
    --quiet \
    --exit-code 1 \
    app/hardened

gate "GATE 2: Fixable CRITICAL image vulnerabilities" \
    trivy image \
    --skip-db-update \
    --skip-java-db-update \
    --scanners vuln \
    --severity CRITICAL \
    --ignore-unfixed \
    --exit-code 1 \
    --quiet \
    nimbus/payments-web:1.0

gate "GATE 3: CIS AWS and custom classification policy" \
    checkov \
    -d iac/remediated \
    --framework terraform \
    --external-checks-dir policies \
    --check "$(cat iac/cis-aws-checks.txt),CKV2_NIMBUS_1" \
    --skip-download \
    --quiet \
    --compact

gate "GATE 4: Kubernetes restricted admission" \
    kubectl --context kind-review \
    apply --dry-run=server \
    -f k8s/payments-api-pod.yaml

echo
echo "=============================================="
echo " SECURITY GATE RESULTS"
echo " PASSED: $PASS"
echo " FAILED: $FAIL"
echo "=============================================="

test "$FAIL" -eq 0
