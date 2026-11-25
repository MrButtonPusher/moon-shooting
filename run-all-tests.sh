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

# 1. Rust Ethnomathematical Crates
echo ""
echo "▶ Testing Ethnomathematical Tensor Crates (babylonian & mayan)"
echo "----------------------------------------------------------------------"
if (cd "$SCRIPT_DIR/crates" && cargo test); then
    echo "✔ [crates] PASSED"
else
    echo "✖ [crates] FAILED"
    FAILED=$((FAILED + 1))
fi

# Subsystems
run_module_tests() {
    local mod="$1"
    local dir="$SCRIPT_DIR/$mod"
    echo ""
    echo "▶ Testing Subsystem: $mod"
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

run_module_tests "monster"
run_module_tests "rh-zero-multi-brane"
run_module_tests "f1"
run_module_tests "rule30"

echo ""
echo "======================================================================"
echo "  Generating Executive PDF Reports (Kuramoto Verification Standard)"
echo "======================================================================"
if python3 "$SCRIPT_DIR/generate_pdf_reports.py"; then
    echo "✔ [pdf-reports] Successfully generated publication-grade PDFs"
else
    echo "✖ [pdf-reports] PDF generation failed"
    FAILED=$((FAILED + 1))
fi

echo ""
echo "======================================================================"
if [ "$FAILED" -eq 0 ]; then
    echo "  ALL MOONSHOT MONOREPO MODULES & PDF REPORTS VERIFIED (100% PASS)"
    echo "======================================================================"
    exit 0
else
    echo "  VERIFICATION FAILED: $FAILED step(s) had errors"
    echo "======================================================================"
    exit 1
fi
