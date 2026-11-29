#!/usr/bin/env python3
r"""Verify the signed RH-ZMB intersection-pairing obstruction note.

This checker is deliberately narrow. It verifies exact integer linear algebra
for the recorded matrix, confirms the recorded inertia and the impossibility of
the recorded target signature, checks hash/signature provenance from every active
reviewer, and confirms that no claim was promoted. It does not evaluate RH and
does not turn the obstruction into a theorem about the RH program.

Usage:
    python3 scripts/check_rh_obstruction.py
"""

from __future__ import annotations

import ast
import hashlib
import re
from fractions import Fraction
from pathlib import Path

from check_vote_records import SIDECAR, reviewer_registry, verify_signature

ROOT = Path(__file__).resolve().parents[1]
RECORD = ROOT / "reviews" / "RH-ZMB-obstruction.md"
REGISTRY = ROOT / "REVIEWERS.md"
EXPECTED_MATRIX = [[0, 1, 1], [1, 0, 1], [1, 1, 2]]
EXPECTED_FIELDS = (
    "Record",
    "Date",
    "Reviewer",
    "Status",
    "Matrix",
    "Determinant",
    "Rank",
    "NullVector",
    "CharacteristicPolynomial",
    "Eigenvalues",
    "Inertia",
    "NonzeroSignature",
    "TargetSignature",
    "Conclusion",
    "ClaimStatus",
)


def field(text: str, name: str) -> str:
    match = re.search(rf"^{re.escape(name)}: (.+)$", text, re.M)
    return match.group(1).strip() if match else ""


def active_identities() -> set[str]:
    pattern = (
        r"^\|\s*([^|]+?)\s*\|\s*`([0-9A-Fa-f]+)`\s*\|\s*`([0-9A-Fa-f]+)`\s*"
        r"\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|"
    )
    return {
        identity.strip()
        for identity, _key, _fingerprint, _scope, status in re.findall(
            pattern, REGISTRY.read_text(), re.M
        )
        if status.strip().lower() == "active"
    }


def det3(matrix: list[list[int]]) -> int:
    (a, b, c), (d, e, f), (g, h, i) = matrix
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def rank3(matrix: list[list[int]]) -> int:
    rows = [[Fraction(value) for value in row] for row in matrix]
    pivot_row = 0
    for col in range(3):
        pivot = next((r for r in range(pivot_row, 3) if rows[r][col] != 0), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        lead = rows[pivot_row][col]
        rows[pivot_row] = [value / lead for value in rows[pivot_row]]
        for r in range(3):
            if r != pivot_row and rows[r][col] != 0:
                factor = rows[r][col]
                rows[r] = [value - factor * other for value, other in zip(rows[r], rows[pivot_row])]
        pivot_row += 1
        if pivot_row == 3:
            break
    return pivot_row


def polynomial_string(trace: int, second: int, determinant: int) -> str:
    terms = ["lambda^3", f"- {trace}*lambda^2"]
    if second < 0:
        terms.append(f"- {-second}*lambda")
    elif second > 0:
        terms.append(f"+ {second}*lambda")
    if determinant < 0:
        terms.append(f"- {-determinant}")
    elif determinant > 0:
        terms.append(f"+ {determinant}")
    return " ".join(terms)


def main() -> None:
    active, all_keys = reviewer_registry()
    if not active:
        raise SystemExit("FAIL: REVIEWERS.md has no active reviewer keys")
    if not RECORD.is_file():
        raise SystemExit(f"FAIL: missing obstruction record {RECORD}")

    text = RECORD.read_text()
    errors: list[str] = []
    fields = {name: field(text, name) for name in EXPECTED_FIELDS}
    for name, value in fields.items():
        if not value:
            errors.append(f"missing {name}: field")

    if fields["Record"] != "RH-ZMB intersection pairing obstruction":
        errors.append("Record field does not name the RH-ZMB obstruction")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", fields["Date"]):
        errors.append("Date is not YYYY-MM-DD")
    if fields["Reviewer"] not in active_identities():
        errors.append("Reviewer is not an active registered reviewer")
    if fields["Status"] != "OPEN_QUESTION":
        errors.append("Status is not OPEN_QUESTION")

    try:
        matrix = ast.literal_eval(fields["Matrix"])
    except (SyntaxError, ValueError):
        matrix = None
    if matrix != EXPECTED_MATRIX:
        errors.append(f"Matrix is {matrix!r}, expected {EXPECTED_MATRIX!r}")
    else:
        determinant = det3(matrix)
        rank = rank3(matrix)
        trace = sum(matrix[index][index] for index in range(3))
        second = sum(
            matrix[i][i] * matrix[j][j] - matrix[i][j] * matrix[j][i]
            for i, j in ((0, 1), (0, 2), (1, 2))
        )

        if fields["Determinant"] != str(determinant):
            errors.append(f"Determinant is {fields['Determinant']!r}, computed {determinant}")
        if fields["Rank"] != str(rank):
            errors.append(f"Rank is {fields['Rank']!r}, computed {rank}")
        if rank != 2 or determinant != 0:
            errors.append("computed obstruction requires det=0 and rank=2")

        try:
            null_vector = ast.literal_eval(fields["NullVector"])
        except (SyntaxError, ValueError):
            null_vector = None
        if not isinstance(null_vector, list) or len(null_vector) != 3:
            errors.append("NullVector is not a 3-element list")
        else:
            product = [sum(row[k] * null_vector[k] for k in range(3)) for row in matrix]
            if null_vector != [1, 1, -1] or product != [0, 0, 0]:
                errors.append("NullVector is not the verified kernel vector (1,1,-1)")

        expected_poly = polynomial_string(trace, second, determinant)
        if fields["CharacteristicPolynomial"] != expected_poly:
            errors.append(
                f"CharacteristicPolynomial is {fields['CharacteristicPolynomial']!r}, "
                f"computed {expected_poly!r}"
            )
        positive = negative = zero = -1
        try:
            eigenvalues = ast.literal_eval(fields["Eigenvalues"])
        except (SyntaxError, ValueError):
            eigenvalues = None
        if (
            not isinstance(eigenvalues, list)
            or len(eigenvalues) != 3
            or sorted(eigenvalues) != [-1, 0, 3]
        ):
            errors.append("Eigenvalues are not [3, -1, 0]")
        else:
            if sum(eigenvalues) != trace:
                errors.append("eigenvalue sum does not match trace")
            pairwise = sum(
                eigenvalues[i] * eigenvalues[j] for i, j in ((0, 1), (0, 2), (1, 2))
            )
            if pairwise != second:
                errors.append("eigenvalue pairwise sum does not match characteristic polynomial")
            product = eigenvalues[0] * eigenvalues[1] * eigenvalues[2]
            if product != determinant:
                errors.append("eigenvalue product does not match determinant")
            positive = sum(1 for value in eigenvalues if value > 0)
            negative = sum(1 for value in eigenvalues if value < 0)
            zero = sum(1 for value in eigenvalues if value == 0)
            inertia = (positive, negative, zero)
            nonzero_signature = (positive, negative)
            if fields["Inertia"] != str(inertia):
                errors.append(f"Inertia is {fields['Inertia']!r}, computed {inertia!r}")
            if fields["NonzeroSignature"] != str(nonzero_signature):
                errors.append(
                    f"NonzeroSignature is {fields['NonzeroSignature']!r}, "
                    f"computed {nonzero_signature!r}"
                )

        try:
            target = ast.literal_eval(fields["TargetSignature"])
        except (SyntaxError, ValueError):
            target = None
        if target != (1, 2):
            errors.append("TargetSignature is not (1, 2)")
        elif target == (positive, negative) or sum(target) == rank:
            errors.append("target signature is not actually obstructed by rank/inertia")
        if "Sylvester" not in fields["Conclusion"]:
            errors.append("Conclusion must cite Sylvester's law of inertia")

    claim_tokens = set(fields["ClaimStatus"].split())
    for index in range(1, 8):
        token = f"F1C-{index:03d}=NOT_EVALUATED"
        if token not in claim_tokens:
            errors.append(f"ClaimStatus is missing {token}")
    if "RH_BRIDGE=NOT_EVALUATED" not in claim_tokens:
        errors.append("ClaimStatus is missing RH_BRIDGE=NOT_EVALUATED")

    sidecar = RECORD.with_name(RECORD.name + ".sha256")
    if not sidecar.is_file():
        errors.append("missing SHA-256 sidecar")
    else:
        match = SIDECAR.match(sidecar.read_text().strip())
        if not match:
            errors.append("malformed `<sha256>  <filename>` sidecar line")
        else:
            if match.group(2) != RECORD.name:
                errors.append(f"sidecar names {match.group(2)!r}")
            actual = hashlib.sha256(RECORD.read_bytes()).hexdigest()
            if match.group(1).lower() != actual:
                errors.append("SHA-256 mismatch")

    signed_keys: set[str] = set()
    for signature in sorted(RECORD.parent.glob(f"{RECORD.name}.*.asc")):
        key_id = signature.name[len(RECORD.name) + 1 : -4].upper()
        if key_id not in all_keys:
            errors.append(f"{signature.name}: signer key is not registered")
            continue
        signed_keys.add(key_id)
        reason = verify_signature(signature, RECORD, all_keys[key_id])
        if reason:
            errors.append(f"{signature.name}: {reason}")
    for missing in sorted(set(active) - signed_keys):
        errors.append(f"missing active reviewer signature {missing}")

    for error in errors:
        print(f"FAIL: {error}")
    if errors:
        raise SystemExit(1)
    print(
        "rh-obstruction: OK (det=0, rank=2, inertia=(1, 1, 1), "
        f"nonzero signature (1, 1), target (1, 2) impossible, "
        f"{len(signed_keys)} signatures)"
    )
    print("claim status: F1C-001..F1C-007 and RH_BRIDGE remain NOT_EVALUATED")


if __name__ == "__main__":
    main()
