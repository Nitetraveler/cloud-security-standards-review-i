#!/usr/bin/env bash

set -uo pipefail

cd "$(dirname "$0")" || exit 1
source lab.sh

PASS=0
FAIL=0

check() {
    local DESC="$1"
    shift

    if "$@" >/dev/null 2>&1; then
        echo "[PASS] $DESC"
        PASS=$((PASS + 1))
    else
        echo "[FAIL] $DESC"
        FAIL=$((FAIL + 1))
    fi
}

check "C1: Custom policy exists" \
    test -s policies/np_std_07.yaml

check "C1: Both untagged resources rejected" \
    jq -e '.summary.failed == 2 and .summary.passed == 0' \
    evidence/checkov-custom-before.json

check "C1: Both classified resources accepted" \
    jq -e '.summary.passed == 2 and .summary.failed == 0' \
    evidence/checkov-custom-after.json

check "C1: Original CIS controls remain compliant" \
    jq -e '.summary.passed == 14 and .summary.failed == 0' \
    evidence/checkov-cis-challenge.json

check "C2: Positive gate passed" \
    grep -q 'PASSED: 4' \
    evidence/security-gate-positive.txt

check "C2: Negative gate rejected violation" \
    grep -q 'FAILED: 1' \
    evidence/security-gate-negative.txt

check "C2: Custom policy triggered rejection" \
    grep -q 'CKV2_NIMBUS_1' \
    evidence/security-gate-negative.txt

check "C2: Restored configuration passed" \
    grep -q 'FAILED: 0' \
    evidence/security-gate-restored.txt

check "C2: Compliant Terraform checksum preserved" \
    sha256sum -c evidence/classification-compliant.sha256

check "C3: Declarative cluster configuration exists" \
    test -s k8s/kind-hardened.yaml

check "C3: All three profiling controls passed" \
    jq -e '
        [
            .Controls[].tests[].results[] |
            select(.test_desc | test("profiling"; "i")) |
            .status
        ] |
        length == 3 and all(. == "PASS")
    ' evidence/kube-bench-challenge.json

check "C3: No CIS failure regression after rebuild" \
    jq -s -e '
        .[1].Totals.total_fail <=
        .[0].Totals.total_fail
    ' \
    evidence/kube-bench-after.json \
    evidence/kube-bench-challenge.json

check "C3: Rebuilt cluster rejects insecure workload" \
    grep -q 'violates PodSecurity' \
    evidence/challenge-psa-rejection.txt

check "C3: Rebuilt application responding" \
    grep -q 'Welcome to nginx' \
    evidence/challenge-payments-response.html

check "C3: Rebuilt cluster security gates passed" \
    grep -q 'FAILED: 0' \
    evidence/security-gate-rebuilt-cluster.txt

check "C3: Live control-plane profiling disabled" \
    bash -c '
        set -e
        for c in kube-apiserver kube-controller-manager kube-scheduler
        do
            docker exec review-control-plane \
                grep -q -- "--profiling=false" \
                "/etc/kubernetes/manifests/$c.yaml"
        done
    '

check "C4: NP-16 registered" \
    grep -q '^NP-16,' register/controls.csv

check "C4: All sixteen controls validated" \
    python3 tools/validate_register.py \
    register/controls.csv --check-evidence

check "C4: Final report contains sixteen controls" \
    jq -e '.control_count == 16' \
    evidence/review-summary.json

check "C4: No missing evidence or assessed metric gaps" \
    jq -e '
        (.missing_evidence | length) == 0 and
        (.metric_gaps | length) == 0
    ' evidence/review-summary.json

check "Integrity: Original assessment preserved" \
    sha256sum -c evidence/main-assessment.sha256

check "Integrity: Original Terraform baseline preserved" \
    sha256sum -c evidence/iac-baseline.sha256

check "Final: Original validator passed" \
    grep -Eq 'PASSED: 18[[:space:]]+FAILED: 0' \
    evidence/original-validator-final.txt

check "Final: Live automated security gates" \
    bash tools/gate.sh

echo
echo "=============================================="
echo " CHALLENGE-AWARE VALIDATION"
echo " PASSED: $PASS"
echo " FAILED: $FAIL"
echo "=============================================="

test "$FAIL" -eq 0
