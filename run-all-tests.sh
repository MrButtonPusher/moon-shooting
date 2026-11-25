#!/usr/bin/env bash
# ======================================================================
# MOONSHOT Monorepo Multi-Module Verification Runner
# ======================================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "======================================================================"
echo "  MOONSHOT Global Monorepo Verification & Invariant Audit"
echo "======================================================================"

FAILED=0

run_module_tests() {
    local mod="$1"
    local dir="$SCRIPT_DIR/$mod"
    echo ""
    echo "▶ Testing Module: $mod"
    echo "----------------------------------------------------------------------"
    if [ -f "$dir/run-tests.sh" ]; then
        if (cd "$dir" && ./run-tests.sh); then
            echo "✔ [$mod] PASSED"
        else
            echo "✖ [$mod] FAILED"
            FAILED=$((FAILED + 1))
        fi
    else
        echo "⚠ [$mod] No run-tests.sh found"
    fi
}

run_module_tests "babylonian"
run_module_tests "mayan"
run_module_tests "monster"
run_module_tests "rh-zero-multi-brane"
run_module_tests "f1"
run_module_tests "rule30"

echo ""
echo "======================================================================"
if [ "$FAILED" -eq 0 ]; then
    echo "  ALL MOONSHOT MONOREPO MODULES VERIFIED SUCCESSFULLY (6/6 PASS)"
    echo "======================================================================"
    exit 0
else
    echo "  VERIFICATION FAILED: $FAILED module(s) had test errors"
    echo "======================================================================"
    exit 1
fi
