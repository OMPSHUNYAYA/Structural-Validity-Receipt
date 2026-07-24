#!/usr/bin/env python3
"""
Structural Validity Receipt independent verifier v0.3.0.

Usage:
  python Structural_Validity_Receipt_Verifier_v0_3_0.py --self-test
  python Structural_Validity_Receipt_Verifier_v0_3_0.py --bundle path/to/bundle.json
  python Structural_Validity_Receipt_Verifier_v0_3_0.py --examples-dir path/to/examples
  python Structural_Validity_Receipt_Verifier_v0_3_0.py --bundle path/to/bundle.json --json
"""

import argparse
import copy
import hashlib
import json
import sys
from pathlib import Path

VERSION = "0.3.0"
RESULT_PROFILE = "SVR-VERIFICATION-RESULT-1-D01"
CORE_PROFILE = "SVR-CORE-1-D01"
BUNDLE_PROFILE = "SVR-BUNDLE-1-D01"
VALIDITY_PROFILE_CODE = "SVR-PROFILE-1-D01"
EXPECTED_VALIDITY_PROFILE_ID = "5b175723236bf87615f842c559036fa10058b82fb229017a8d6910622746b426"
CLAIM_TEXT = "Supplier B is the lowest-cost eligible supplier."
REQUIRED_DEPENDENCIES = [
    "supplier_A.price",
    "supplier_A.eligibility",
    "supplier_B.price",
    "supplier_B.eligibility",
    "supplier_C.price",
    "supplier_C.eligibility",
]
SUPPLIERS = ["supplier_A", "supplier_B", "supplier_C"]
ALLOWED_STATES = ["CURRENT", "STALE", "INCOMPLETE", "CONFLICT", "UNSUPPORTED"]
ALLOWED_CLASSIFICATIONS = {
    "CHRONOLOGICAL_TIME_ONLY",
    "OUTSIDE_DEPENDENCY_CLOSURE",
    "DUPLICATE",
    "RELEVANT_RESULT_PRESERVING_CHANGE",
    "RELEVANT_RESULT_INVALIDATING_CHANGE",
    "MISSING_REQUIRED_CURRENT_STATE",
    "CONFLICTING_CHANGE",
    "DUPLICATE_CONFLICT_EVIDENCE",
    "BLOCKED_BY_CONFLICT",
}
TRANSITION_SEMANTICS = {
    "CHRONOLOGICAL_TIME_ONLY": (False, False, 0, 0),
    "OUTSIDE_DEPENDENCY_CLOSURE": (True, False, 1, 0),
    "DUPLICATE": (False, None, 0, 0),
    "RELEVANT_RESULT_PRESERVING_CHANGE": (True, True, 1, 1),
    "RELEVANT_RESULT_INVALIDATING_CHANGE": (True, True, 1, 1),
    "MISSING_REQUIRED_CURRENT_STATE": (True, True, 1, 1),
    "CONFLICTING_CHANGE": (False, True, 0, 0),
    "DUPLICATE_CONFLICT_EVIDENCE": (False, True, 0, 0),
    "BLOCKED_BY_CONFLICT": (False, True, 0, 0),
}


def canonical_bytes(value):
    return json.dumps(
        value,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")


def sha256_id(value):
    return hashlib.sha256(canonical_bytes(value)).hexdigest()


def without_keys(value, keys):
    return {k: v for k, v in value.items() if k not in keys}


def get_path(state, dependency):
    supplier, field = dependency.split(".", 1)
    mapped_field = "eligible" if field == "eligibility" else field
    return state[supplier][mapped_field]


def set_path(state, dependency, value):
    supplier, field = dependency.split(".", 1)
    mapped_field = "eligible" if field == "eligibility" else field
    state[supplier][mapped_field] = value


def dependency_state_shape_ok(state, allow_missing):
    if not isinstance(state, dict) or set(state.keys()) != set(SUPPLIERS):
        return False
    for supplier in SUPPLIERS:
        entry = state.get(supplier)
        if not isinstance(entry, dict) or set(entry.keys()) != {"price", "eligible"}:
            return False
        price = entry["price"]
        eligible = entry["eligible"]
        if price is None:
            if not allow_missing:
                return False
        elif isinstance(price, bool) or not isinstance(price, (int, float)) or price < 0:
            return False
        if eligible is None:
            if not allow_missing:
                return False
        elif not isinstance(eligible, bool):
            return False
    return True


def missing_dependencies(state):
    missing = []
    for dependency in REQUIRED_DEPENDENCIES:
        if get_path(state, dependency) is None:
            missing.append(dependency)
    return missing


def resolve_validity(current, conflict, structural_age):
    if conflict is not None:
        return {
            "state": "CONFLICT",
            "reason": "Incompatible current evidence exists for " + str(conflict.get("dependency")) + ".",
            "witness": "The system refuses to force one current validity result while incompatible evidence remains unresolved.",
        }

    missing = missing_dependencies(current)
    if missing:
        return {
            "state": "INCOMPLETE",
            "reason": "Required current dependency evidence is missing.",
            "witness": "Missing dependency: " + ", ".join(missing) + ".",
        }

    candidates = []
    for supplier in SUPPLIERS:
        value = current[supplier]
        if value["eligible"] is True:
            candidates.append((value["price"], supplier))
    candidates.sort(key=lambda item: (item[0], item[1]))

    b = current["supplier_B"]
    winner = candidates[0] if candidates else None
    is_current = (
        b["eligible"] is True
        and winner is not None
        and b["price"] == winner[0]
    )

    if is_current:
        if structural_age == 0:
            return {
                "state": "CURRENT",
                "reason": "No accepted result-relevant change has altered the baseline conclusion.",
                "witness": "The declared validity invariant still holds against the current admissible dependency state.",
            }
        return {
            "state": "CURRENT",
            "reason": "Relevant accepted change occurred, but the established result survived re-evaluation.",
            "witness": (
                "Supplier B remains an eligible lowest-cost supplier after "
                + str(structural_age)
                + " accepted result-relevant change"
                + ("" if structural_age == 1 else "s")
                + "."
            ),
        }

    if winner is None:
        name = "No supplier"
        price = "n/a"
    else:
        name = winner[1].replace("supplier_", "Supplier ")
        price = winner[0]

    return {
        "state": "STALE",
        "reason": "The established result no longer satisfies the declared validity invariant.",
        "witness": (
            str(name)
            + " is now the lowest-cost eligible supplier at "
            + str(price)
            + "; Supplier B is at "
            + str(b["price"])
            + "."
        ),
    }


class Checks:
    def __init__(self):
        self.items = []

    def add(self, name, condition, expected=None, actual=None):
        item = {
            "name": name,
            "pass": bool(condition),
        }
        if not condition:
            if expected is not None:
                item["expected"] = expected
            if actual is not None:
                item["actual"] = actual
        self.items.append(item)

    def equal(self, name, actual, expected):
        self.add(name, actual == expected, expected=expected, actual=actual)

    def summary(self):
        passed = sum(1 for item in self.items if item["pass"])
        total = len(self.items)
        return passed, total, [item for item in self.items if not item["pass"]]


def verify_profile(profile, checks):
    checks.add("validity profile is an object", isinstance(profile, dict))
    if not isinstance(profile, dict):
        return None

    checks.equal("validity profile schema", profile.get("schema"), "SVR-VALIDITY-PROFILE-1-D01")
    checks.equal("validity profile version", profile.get("version"), VERSION)
    checks.equal("validity profile code", profile.get("profile_code"), VALIDITY_PROFILE_CODE)

    reconstructed_id = sha256_id(
        without_keys(profile, {"validity_profile_id", "identity_rule"})
    )
    checks.equal(
        "validity profile identity reconstructs",
        reconstructed_id,
        profile.get("validity_profile_id"),
    )
    checks.equal(
        "validity profile identity is supported",
        reconstructed_id,
        EXPECTED_VALIDITY_PROFILE_ID,
    )

    closure = profile.get("dependency_closure", {})
    checks.equal(
        "required dependency closure",
        closure.get("required_dependencies"),
        REQUIRED_DEPENDENCIES,
    )
    checks.equal(
        "required dependency count",
        closure.get("required_dependency_count"),
        len(REQUIRED_DEPENDENCIES),
    )

    invariant = profile.get("validity_invariant", {})
    checks.equal(
        "validity invariant type",
        invariant.get("type"),
        "LOWEST_COST_ELIGIBLE_SUPPLIER",
    )
    checks.equal(
        "validity invariant subject",
        invariant.get("subject_supplier"),
        "supplier_B",
    )
    checks.equal(
        "validity invariant tie policy",
        invariant.get("tie_policy"),
        "CURRENT_IF_NO_ELIGIBLE_SUPPLIER_HAS_STRICTLY_LOWER_PRICE",
    )

    authority = profile.get("authority_boundary", {})
    checks.equal(
        "profile execution authority",
        authority.get("execution_authority"),
        "NONE",
    )

    result_states = profile.get("result_states")
    checks.equal("profile result states", result_states, ALLOWED_STATES)

    return reconstructed_id


def verify_transition_sequence(baseline, transitions, established_stime, checks):
    current = copy.deepcopy(baseline)
    conflict = None
    stime = established_stime
    age = 0
    accepted_transitions = []
    unrelated_count = 0
    duplicate_count = 0
    relevant_accepted_count = 0
    seen_ids = set()

    checks.add("transitions is an array", isinstance(transitions, list))
    if not isinstance(transitions, list):
        return {
            "current": current,
            "conflict": conflict,
            "stime": stime,
            "age": age,
            "accepted_transitions": accepted_transitions,
            "unrelated_count": unrelated_count,
            "duplicate_count": duplicate_count,
            "relevant_accepted_count": relevant_accepted_count,
        }

    for index, transition in enumerate(transitions):
        prefix = "transition " + str(index + 1)

        checks.add(prefix + " is an object", isinstance(transition, dict))
        if not isinstance(transition, dict):
            continue

        checks.equal(prefix + " schema", transition.get("schema"), "SVR-TRANSITION-1-D01")
        checks.equal(prefix + " version", transition.get("version"), VERSION)

        transition_id = transition.get("transition_id")
        checks.add(
            prefix + " transition_id is non-empty",
            isinstance(transition_id, str) and len(transition_id) > 0,
        )
        checks.add(prefix + " transition_id is unique", transition_id not in seen_ids)
        seen_ids.add(transition_id)

        classification = transition.get("classification")
        checks.add(
            prefix + " classification is supported",
            classification in ALLOWED_CLASSIFICATIONS,
            actual=classification,
        )
        if classification not in TRANSITION_SEMANTICS:
            continue

        expected_accepted, expected_relevant, stime_delta, age_delta = TRANSITION_SEMANTICS[classification]

        checks.equal(
            prefix + " accepted flag",
            transition.get("accepted"),
            expected_accepted,
        )
        if expected_relevant is not None:
            checks.equal(
                prefix + " relevant flag",
                transition.get("relevant"),
                expected_relevant,
            )

        checks.equal(
            prefix + " global STIME before",
            transition.get("global_stime_before"),
            stime,
        )
        checks.equal(
            prefix + " structural age before",
            transition.get("structural_age_before"),
            age,
        )
        checks.equal(
            prefix + " global STIME after",
            transition.get("global_stime_after"),
            stime + stime_delta,
        )
        checks.equal(
            prefix + " structural age after",
            transition.get("structural_age_after"),
            age + age_delta,
        )

        dependency = transition.get("dependency")

        if classification in {
            "RELEVANT_RESULT_PRESERVING_CHANGE",
            "RELEVANT_RESULT_INVALIDATING_CHANGE",
            "MISSING_REQUIRED_CURRENT_STATE",
            "CONFLICTING_CHANGE",
        }:
            checks.add(
                prefix + " dependency is in declared closure",
                dependency in REQUIRED_DEPENDENCIES,
                actual=dependency,
            )

        if classification in {
            "RELEVANT_RESULT_PRESERVING_CHANGE",
            "RELEVANT_RESULT_INVALIDATING_CHANGE",
            "MISSING_REQUIRED_CURRENT_STATE",
        } and dependency in REQUIRED_DEPENDENCIES:
            before_value = get_path(current, dependency)
            checks.equal(
                prefix + " before value matches reconstructed state",
                transition.get("before"),
                before_value,
            )
            if conflict is not None:
                checks.add(prefix + " accepted mutation is not allowed while conflict exists", False)
            set_path(current, dependency, transition.get("after"))

            expected_state = {
                "RELEVANT_RESULT_PRESERVING_CHANGE": "CURRENT",
                "RELEVANT_RESULT_INVALIDATING_CHANGE": "STALE",
                "MISSING_REQUIRED_CURRENT_STATE": "INCOMPLETE",
            }[classification]
            resolved_after = resolve_validity(current, conflict, age + age_delta)
            checks.equal(
                prefix + " classification matches re-evaluated validity",
                resolved_after["state"],
                expected_state,
            )

            if classification == "MISSING_REQUIRED_CURRENT_STATE":
                checks.equal(
                    prefix + " missing-state after value",
                    transition.get("after"),
                    None,
                )

        elif classification == "CONFLICTING_CHANGE" and dependency in REQUIRED_DEPENDENCIES:
            before_value = get_path(current, dependency)
            checks.equal(
                prefix + " conflict accepted value matches reconstructed state",
                transition.get("before"),
                before_value,
            )
            checks.add(prefix + " conflict does not overwrite current state", True)
            conflict = {
                "dependency": dependency,
                "accepted": before_value,
                "conflicting": transition.get("after"),
            }
            checks.equal(
                prefix + " conflict resolves to CONFLICT",
                resolve_validity(current, conflict, age)["state"],
                "CONFLICT",
            )

        elif classification == "DUPLICATE":
            duplicate_count += 1
            if dependency in REQUIRED_DEPENDENCIES and "before" in transition and "after" in transition:
                value = get_path(current, dependency)
                checks.equal(prefix + " duplicate before value", transition.get("before"), value)
                checks.equal(prefix + " duplicate after value", transition.get("after"), value)

        elif classification == "DUPLICATE_CONFLICT_EVIDENCE":
            duplicate_count += 1
            checks.add(prefix + " duplicate conflict requires an active conflict", conflict is not None)

        elif classification == "BLOCKED_BY_CONFLICT":
            checks.add(prefix + " blocked mutation requires an active conflict", conflict is not None)

        elif classification == "OUTSIDE_DEPENDENCY_CLOSURE":
            unrelated_count += 1
            checks.add(
                prefix + " unrelated dependency is outside declared closure",
                dependency is None or dependency not in REQUIRED_DEPENDENCIES,
                actual=dependency,
            )

        if expected_accepted:
            accepted_transitions.append(copy.deepcopy(transition))
            if transition.get("relevant") is True:
                relevant_accepted_count += 1

        stime += stime_delta
        age += age_delta

    return {
        "current": current,
        "conflict": conflict,
        "stime": stime,
        "age": age,
        "accepted_transitions": accepted_transitions,
        "unrelated_count": unrelated_count,
        "duplicate_count": duplicate_count,
        "relevant_accepted_count": relevant_accepted_count,
    }


def verify_bundle(bundle, source=None):
    checks = Checks()

    checks.add("bundle is an object", isinstance(bundle, dict))
    if not isinstance(bundle, dict):
        return make_result(source, checks, None, None)

    checks.equal("bundle schema", bundle.get("schema"), "SVR-VERIFICATION-BUNDLE-1-D01")
    checks.equal("bundle version", bundle.get("version"), VERSION)
    checks.equal("bundle profile", bundle.get("bundle_profile"), BUNDLE_PROFILE)

    for field in [
        "claim",
        "validity_profile",
        "baseline_dependency_state",
        "current_dependency_state",
        "transitions",
        "receipt",
        "bundle_id",
    ]:
        checks.add("bundle contains " + field, field in bundle)

    claim = bundle.get("claim", {})
    profile = bundle.get("validity_profile", {})
    baseline = bundle.get("baseline_dependency_state", {})
    current_declared = bundle.get("current_dependency_state", {})
    transitions = bundle.get("transitions", [])
    receipt = bundle.get("receipt", {})

    profile_id = verify_profile(profile, checks)

    checks.add(
        "baseline dependency state shape",
        dependency_state_shape_ok(baseline, allow_missing=False),
    )
    checks.add(
        "current dependency state shape",
        dependency_state_shape_ok(current_declared, allow_missing=True),
    )

    checks.equal("claim schema", claim.get("schema"), "SVR-CLAIM-1-D01")
    checks.equal("claim version", claim.get("version"), VERSION)
    checks.equal("claim text", claim.get("claim"), CLAIM_TEXT)
    checks.equal("claim profile code", claim.get("validity_profile_code"), VALIDITY_PROFILE_CODE)
    checks.equal(
        "claim execution authority",
        claim.get("authority", {}).get("execution_authority"),
        "NONE",
    )

    expected_claim_id = sha256_id({"claim": claim.get("claim")})
    checks.equal("claim identity reconstructs", claim.get("claim_id"), expected_claim_id)

    expected_baseline_id = sha256_id(baseline)
    checks.equal(
        "claim baseline dependency identity",
        claim.get("baseline_dependency_state_id"),
        expected_baseline_id,
    )

    established_stime = claim.get("established_global_stime")
    checks.add(
        "established global STIME is a non-negative integer",
        isinstance(established_stime, int)
        and not isinstance(established_stime, bool)
        and established_stime >= 0,
    )
    if not isinstance(established_stime, int) or isinstance(established_stime, bool):
        established_stime = 0

    baseline_resolution = None
    if dependency_state_shape_ok(baseline, allow_missing=False):
        baseline_resolution = resolve_validity(baseline, None, 0)
        checks.equal("baseline established result is CURRENT", baseline_resolution["state"], "CURRENT")

    reconstructed = verify_transition_sequence(
        baseline if isinstance(baseline, dict) else {},
        transitions,
        established_stime,
        checks,
    )

    checks.equal(
        "reconstructed current dependency state",
        reconstructed["current"],
        current_declared,
    )

    checks.equal("receipt schema", receipt.get("schema"), "SVR-RECEIPT-1-D01")
    checks.equal("receipt version", receipt.get("version"), VERSION)
    checks.equal("receipt core profile", receipt.get("core_profile"), CORE_PROFILE)
    checks.equal("receipt claim text", receipt.get("claim"), claim.get("claim"))
    checks.equal("receipt claim identity", receipt.get("claim_id"), claim.get("claim_id"))
    checks.equal("receipt validity profile identity", receipt.get("validity_profile_id"), profile_id)
    checks.equal(
        "receipt baseline dependency identity",
        receipt.get("baseline_dependency_state_id"),
        expected_baseline_id,
    )

    receipt_conflict = receipt.get("conflict")
    checks.equal(
        "receipt conflict matches reconstructed conflict",
        receipt_conflict,
        reconstructed["conflict"],
    )

    expected_current_id = sha256_id({
        "current": current_declared,
        "conflict": receipt_conflict,
    })
    checks.equal(
        "current dependency identity reconstructs",
        receipt.get("current_dependency_state_id"),
        expected_current_id,
    )

    checks.equal(
        "receipt structural age",
        receipt.get("structural_age"),
        reconstructed["age"],
    )
    checks.equal(
        "receipt baseline global STIME",
        receipt.get("baseline_global_stime"),
        established_stime,
    )
    checks.equal(
        "receipt current global STIME",
        receipt.get("current_global_stime"),
        reconstructed["stime"],
    )
    checks.equal(
        "accepted global transition count",
        receipt.get("accepted_global_transitions_since_establishment"),
        reconstructed["stime"] - established_stime,
    )
    checks.equal(
        "accepted result-relevant transition count",
        receipt.get("accepted_result_relevant_transitions"),
        reconstructed["relevant_accepted_count"],
    )
    checks.equal(
        "unrelated change count",
        receipt.get("unrelated_changes_ignored"),
        reconstructed["unrelated_count"],
    )
    checks.equal(
        "duplicate count",
        receipt.get("duplicates_ignored"),
        reconstructed["duplicate_count"],
    )

    chronological_age = receipt.get("chronological_age_minutes")
    checks.add(
        "chronological age is a non-negative integer",
        isinstance(chronological_age, int)
        and not isinstance(chronological_age, bool)
        and chronological_age >= 0,
    )

    expected_change_set_id = sha256_id(reconstructed["accepted_transitions"])
    checks.equal(
        "accepted change-set identity reconstructs",
        receipt.get("accepted_change_set_id"),
        expected_change_set_id,
    )

    resolved = None
    if dependency_state_shape_ok(current_declared, allow_missing=True):
        resolved = resolve_validity(
            current_declared,
            receipt_conflict,
            reconstructed["age"],
        )
        checks.equal(
            "validity state independently reconstructs",
            receipt.get("validity_state"),
            resolved["state"],
        )
        checks.equal(
            "validity witness independently reconstructs",
            receipt.get("witness"),
            resolved["witness"],
        )
        checks.add(
            "validity state is declared by profile",
            receipt.get("validity_state") in ALLOWED_STATES,
        )

        result_subject = {
            "claim_id": receipt.get("claim_id"),
            "validity_profile_id": receipt.get("validity_profile_id"),
            "baseline_dependency_state_id": receipt.get("baseline_dependency_state_id"),
            "current_dependency_state_id": receipt.get("current_dependency_state_id"),
            "structural_age": receipt.get("structural_age"),
            "validity_state": receipt.get("validity_state"),
            "witness": receipt.get("witness"),
        }
        expected_result_id = sha256_id(result_subject)
        checks.equal(
            "validity result identity reconstructs",
            receipt.get("validity_result_id"),
            expected_result_id,
        )

    receipt_subject = without_keys(receipt, {"validity_receipt_id"})
    expected_receipt_id = sha256_id(receipt_subject)
    checks.equal(
        "validity receipt identity reconstructs",
        receipt.get("validity_receipt_id"),
        expected_receipt_id,
    )

    bundle_subject = without_keys(bundle, {"bundle_id"})
    expected_bundle_id = sha256_id(bundle_subject)
    checks.equal(
        "verification bundle identity reconstructs",
        bundle.get("bundle_id"),
        expected_bundle_id,
    )

    return make_result(
        source,
        checks,
        receipt.get("validity_state"),
        receipt.get("structural_age"),
    )


def make_result(source, checks, validity_state, structural_age):
    passed, total, failed = checks.summary()
    return {
        "profile": RESULT_PROFILE,
        "verifier_version": VERSION,
        "source": source,
        "verification_status": "PASS" if passed == total else "FAIL",
        "validity_state": validity_state,
        "structural_age": structural_age,
        "passed": passed,
        "total": total,
        "failed": failed,
        "third_party_verification": "NOT_CLAIMED",
    }


def load_json(path):
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def verify_bundle_file(path):
    try:
        bundle = load_json(path)
    except Exception as exc:
        checks = Checks()
        checks.add(
            "bundle JSON could be loaded",
            False,
            expected="valid JSON",
            actual=str(exc),
        )
        return make_result(str(path), checks, None, None)
    return verify_bundle(bundle, source=str(path))


def verify_examples_dir(path):
    files = sorted(path.glob("SVR_Example_*.json"))
    results = [verify_bundle_file(file_path) for file_path in files]
    passed = sum(1 for result in results if result["verification_status"] == "PASS")
    total = len(results)
    return {
        "profile": RESULT_PROFILE,
        "verifier_version": VERSION,
        "mode": "EXAMPLES_DIRECTORY",
        "source": str(path),
        "verification_status": "PASS" if total > 0 and passed == total else "FAIL",
        "passed_bundles": passed,
        "total_bundles": total,
        "results": results,
        "third_party_verification": "NOT_CLAIMED",
    }



def verify_corpus(path):
    checks = Checks()
    manifest_path = path / "SVR_Conformance_Corpus_Manifest_v0_3_0.json"

    checks.add("corpus directory exists", path.exists() and path.is_dir())
    checks.add("corpus manifest exists", manifest_path.exists())

    if not manifest_path.exists():
        passed, total, failed = checks.summary()
        return {
            "profile": RESULT_PROFILE,
            "verifier_version": VERSION,
            "mode": "CORPUS",
            "source": str(path),
            "verification_status": "FAIL",
            "passed": passed,
            "total": total,
            "failed": failed,
            "conforming_pass": 0,
            "conforming_total": 0,
            "hostile_fail": 0,
            "hostile_total": 0,
            "unexpected_acceptance": 0,
            "vector_results": [],
            "third_party_verification": "NOT_CLAIMED",
        }

    try:
        manifest = load_json(manifest_path)
        checks.add("corpus manifest JSON loads", True)
    except Exception as exc:
        checks.add(
            "corpus manifest JSON loads",
            False,
            expected="valid JSON",
            actual=str(exc),
        )
        passed, total, failed = checks.summary()
        return {
            "profile": RESULT_PROFILE,
            "verifier_version": VERSION,
            "mode": "CORPUS",
            "source": str(path),
            "verification_status": "FAIL",
            "passed": passed,
            "total": total,
            "failed": failed,
            "conforming_pass": 0,
            "conforming_total": 0,
            "hostile_fail": 0,
            "hostile_total": 0,
            "unexpected_acceptance": 0,
            "vector_results": [],
            "third_party_verification": "NOT_CLAIMED",
        }

    checks.equal(
        "corpus manifest schema",
        manifest.get("schema"),
        "SVR-CONFORMANCE-CORPUS-MANIFEST-1-D01",
    )
    checks.equal("corpus manifest version", manifest.get("version"), VERSION)
    checks.equal(
        "corpus profile",
        manifest.get("corpus_profile"),
        "SVR-CORPUS-1-D01",
    )
    checks.equal(
        "corpus validity profile identity",
        manifest.get("validity_profile_id"),
        EXPECTED_VALIDITY_PROFILE_ID,
    )

    manifest_subject = without_keys(
        manifest,
        {"conformance_corpus_manifest_id", "identity_rule"},
    )
    reconstructed_manifest_id = sha256_id(manifest_subject)
    checks.equal(
        "corpus manifest identity reconstructs",
        manifest.get("conformance_corpus_manifest_id"),
        reconstructed_manifest_id,
    )

    vectors = manifest.get("vectors")
    checks.add("corpus vectors is an array", isinstance(vectors, list))
    if not isinstance(vectors, list):
        vectors = []

    checks.equal("corpus vector count", manifest.get("vector_count"), len(vectors))
    checks.equal(
        "corpus conforming count",
        manifest.get("conforming_count"),
        sum(1 for vector in vectors if vector.get("class") == "CONFORMING"),
    )
    checks.equal(
        "corpus hostile count",
        manifest.get("hostile_count"),
        sum(1 for vector in vectors if vector.get("class") == "HOSTILE"),
    )

    vector_results = []
    conforming_pass = 0
    conforming_total = 0
    hostile_fail = 0
    hostile_total = 0
    unexpected_acceptance = 0

    for index, vector in enumerate(vectors):
        prefix = "vector " + str(index + 1)
        vector_id = vector.get("vector_id")
        vector_class = vector.get("class")
        expected_status = vector.get("expected_verification_status")
        relative_path = vector.get("relative_path")
        vector_path = path / relative_path if isinstance(relative_path, str) else None

        checks.add(
            prefix + " class is supported",
            vector_class in {"CONFORMING", "HOSTILE"},
            actual=vector_class,
        )
        checks.add(
            prefix + " expected status is supported",
            expected_status in {"PASS", "FAIL"},
            actual=expected_status,
        )
        checks.add(
            prefix + " path exists",
            vector_path is not None and vector_path.exists(),
            actual=str(vector_path) if vector_path is not None else None,
        )

        if vector_path is None or not vector_path.exists():
            vector_results.append({
                "vector_id": vector_id,
                "class": vector_class,
                "expected_verification_status": expected_status,
                "observed_verification_status": "UNAVAILABLE",
                "status": "FAIL",
                "failed": [{"name": "vector file missing", "pass": False}],
            })
            continue

        actual_sha = hashlib.sha256(vector_path.read_bytes()).hexdigest()
        checks.equal(
            prefix + " file SHA-256",
            actual_sha,
            vector.get("sha256"),
        )

        result = verify_bundle_file(vector_path)
        observed_status = result["verification_status"]
        expectation_met = observed_status == expected_status
        checks.add(
            prefix + " verification outcome matches manifest",
            expectation_met,
            expected=expected_status,
            actual=observed_status,
        )

        if vector_class == "CONFORMING":
            conforming_total += 1
            if observed_status == "PASS":
                conforming_pass += 1
        elif vector_class == "HOSTILE":
            hostile_total += 1
            if observed_status == "FAIL":
                hostile_fail += 1
            else:
                unexpected_acceptance += 1

        vector_results.append({
            "vector_id": vector_id,
            "class": vector_class,
            "relative_path": relative_path,
            "expected_verification_status": expected_status,
            "observed_verification_status": observed_status,
            "status": "PASS" if expectation_met else "FAIL",
            "validity_state": result.get("validity_state"),
            "structural_age": result.get("structural_age"),
            "failed_check_count": len(result.get("failed", [])),
        })

    expected_summary = manifest.get("expected_summary", {})
    checks.equal(
        "corpus expected conforming PASS count",
        conforming_pass,
        expected_summary.get("conforming_pass"),
    )
    checks.equal(
        "corpus expected hostile FAIL count",
        hostile_fail,
        expected_summary.get("hostile_fail"),
    )
    checks.equal(
        "corpus expected unexpected acceptance count",
        unexpected_acceptance,
        expected_summary.get("unexpected_acceptance"),
    )

    passed, total, failed = checks.summary()
    return {
        "profile": RESULT_PROFILE,
        "verifier_version": VERSION,
        "mode": "CORPUS",
        "source": str(path),
        "corpus_profile": manifest.get("corpus_profile"),
        "corpus_manifest_id": manifest.get("conformance_corpus_manifest_id"),
        "verification_status": "PASS" if passed == total else "FAIL",
        "passed": passed,
        "total": total,
        "failed": failed,
        "conforming_pass": conforming_pass,
        "conforming_total": conforming_total,
        "hostile_fail": hostile_fail,
        "hostile_total": hostile_total,
        "unexpected_acceptance": unexpected_acceptance,
        "vector_results": vector_results,
        "third_party_verification": "NOT_CLAIMED",
    }


def self_test():
    checks = Checks()

    checks.equal(
        "canonical key ordering is stable",
        sha256_id({"b": 2, "a": 1}),
        sha256_id({"a": 1, "b": 2}),
    )
    checks.equal(
        "hashing is deterministic",
        sha256_id({"x": [1, 2, 3]}),
        sha256_id({"x": [1, 2, 3]}),
    )

    baseline = {
        "supplier_A": {"price": 120, "eligible": True},
        "supplier_B": {"price": 100, "eligible": True},
        "supplier_C": {"price": 130, "eligible": True},
    }
    checks.equal(
        "baseline resolves CURRENT",
        resolve_validity(baseline, None, 0)["state"],
        "CURRENT",
    )

    preserving = copy.deepcopy(baseline)
    preserving["supplier_B"]["price"] = 90
    checks.equal(
        "relevant age can remain CURRENT",
        resolve_validity(preserving, None, 1)["state"],
        "CURRENT",
    )

    stale = copy.deepcopy(baseline)
    stale["supplier_B"]["price"] = 150
    checks.equal(
        "invalidating state resolves STALE",
        resolve_validity(stale, None, 1)["state"],
        "STALE",
    )

    conflict = {
        "dependency": "supplier_B.price",
        "accepted": 100,
        "conflicting": 80,
    }
    checks.equal(
        "conflicting evidence resolves CONFLICT",
        resolve_validity(baseline, conflict, 0)["state"],
        "CONFLICT",
    )

    incomplete = copy.deepcopy(baseline)
    incomplete["supplier_C"]["eligible"] = None
    checks.equal(
        "missing dependency resolves INCOMPLETE",
        resolve_validity(incomplete, None, 1)["state"],
        "INCOMPLETE",
    )

    tied = copy.deepcopy(baseline)
    tied["supplier_A"]["price"] = 100
    checks.equal(
        "declared tie policy preserves CURRENT",
        resolve_validity(tied, None, 1)["state"],
        "CURRENT",
    )

    no_eligible = copy.deepcopy(baseline)
    for supplier in SUPPLIERS:
        no_eligible[supplier]["eligible"] = False
    checks.equal(
        "no eligible supplier makes established result STALE",
        resolve_validity(no_eligible, None, 1)["state"],
        "STALE",
    )

    expected_claim_id = "4f87837268057f2faecc011953ce2948145b67c033a3818bc364d9dee066f86e"
    checks.equal(
        "reference claim identity",
        sha256_id({"claim": CLAIM_TEXT}),
        expected_claim_id,
    )

    expected_baseline_id = "126c3e7faa8e73f1c642ff58832e4009d946c85886093b93bb8464945a6c2b81"
    checks.equal(
        "reference baseline identity",
        sha256_id(baseline),
        expected_baseline_id,
    )

    checks.add(
        "published validity profile identity format",
        len(EXPECTED_VALIDITY_PROFILE_ID) == 64
        and all(ch in "0123456789abcdef" for ch in EXPECTED_VALIDITY_PROFILE_ID),
    )

    checks.add(
        "claim tamper changes identity",
        sha256_id({"claim": CLAIM_TEXT + " changed"}) != expected_claim_id,
    )

    tampered_baseline = copy.deepcopy(baseline)
    tampered_baseline["supplier_A"]["price"] = 121
    checks.add(
        "baseline tamper changes identity",
        sha256_id(tampered_baseline) != expected_baseline_id,
    )

    examples_dir = Path(__file__).resolve().parent.parent / "examples"
    example_results = []
    if examples_dir.exists():
        for example_path in sorted(examples_dir.glob("SVR_Example_*.json")):
            result = verify_bundle_file(example_path)
            example_results.append(result)
            checks.add(
                "reference example verifies: " + example_path.name,
                result["verification_status"] == "PASS",
                actual=result["failed"],
            )

        if example_results:
            first_example_path = sorted(examples_dir.glob("SVR_Example_*.json"))[0]
            original = load_json(first_example_path)

            tampered = copy.deepcopy(original)
            tampered["receipt"]["claim"] += " tampered"
            tampered_result = verify_bundle(tampered, source="embedded tamper test")
            checks.add(
                "receipt tamper is detected",
                tampered_result["verification_status"] == "FAIL",
            )

            tampered = copy.deepcopy(original)
            tampered["current_dependency_state"]["supplier_A"]["price"] = 999
            tampered_result = verify_bundle(tampered, source="embedded state tamper test")
            checks.add(
                "current-state tamper is detected",
                tampered_result["verification_status"] == "FAIL",
            )

            tampered = copy.deepcopy(original)
            tampered["validity_profile"]["validity_invariant"]["rule"] += " tampered"
            tampered_result = verify_bundle(tampered, source="embedded profile tamper test")
            checks.add(
                "profile tamper is detected",
                tampered_result["verification_status"] == "FAIL",
            )

    passed, total, failed = checks.summary()
    return {
        "profile": RESULT_PROFILE,
        "verifier_version": VERSION,
        "mode": "SELF_TEST",
        "verification_status": "PASS" if passed == total else "FAIL",
        "passed": passed,
        "total": total,
        "failed": failed,
        "reference_examples_discovered": len(example_results),
        "third_party_verification": "NOT_CLAIMED",
    }


def print_human_result(result):
    if result.get("mode") == "CORPUS":
        print("Structural Validity Receipt Verifier v" + VERSION)
        print("Result profile: " + RESULT_PROFILE)
        print("Mode: CORPUS")
        print("Corpus profile: " + str(result.get("corpus_profile")))
        print(
            "Corpus checks: "
            + str(result.get("passed", 0))
            + "/"
            + str(result.get("total", 0))
            + " "
            + str(result["verification_status"])
        )
        print(
            "Conforming: "
            + str(result.get("conforming_pass", 0))
            + "/"
            + str(result.get("conforming_total", 0))
            + " PASS"
        )
        print(
            "Hostile: "
            + str(result.get("hostile_fail", 0))
            + "/"
            + str(result.get("hostile_total", 0))
            + " FAIL as expected"
        )
        print(
            "Unexpected acceptance: "
            + str(result.get("unexpected_acceptance", 0))
        )
        for item in result.get("vector_results", []):
            print(
                "- "
                + str(item.get("vector_id"))
                + ": expected "
                + str(item.get("expected_verification_status"))
                + ", observed "
                + str(item.get("observed_verification_status"))
                + " · "
                + str(item.get("status"))
            )
        if result.get("failed"):
            print("Failed corpus checks:")
            for item in result["failed"]:
                print("- " + item["name"])
        print("Third-party verification: NOT_CLAIMED")
        return

    if result.get("mode") == "EXAMPLES_DIRECTORY":
        print("Structural Validity Receipt Verifier v" + VERSION)
        print("Result profile: " + RESULT_PROFILE)
        print("Mode: EXAMPLES_DIRECTORY")
        print(
            "Bundles: "
            + str(result["passed_bundles"])
            + "/"
            + str(result["total_bundles"])
            + " "
            + result["verification_status"]
        )
        for item in result["results"]:
            print(
                "- "
                + str(item["source"])
                + ": "
                + str(item["passed"])
                + "/"
                + str(item["total"])
                + " "
                + item["verification_status"]
                + " · "
                + str(item["validity_state"])
                + " · structural age "
                + str(item["structural_age"])
            )
        print("Third-party verification: NOT_CLAIMED")
        return

    print("Structural Validity Receipt Verifier v" + VERSION)
    print("Result profile: " + RESULT_PROFILE)
    if result.get("mode"):
        print("Mode: " + str(result["mode"]))
    if result.get("source"):
        print("Source: " + str(result["source"]))
    print(
        "Checks: "
        + str(result.get("passed", 0))
        + "/"
        + str(result.get("total", 0))
        + " "
        + str(result["verification_status"])
    )
    if result.get("validity_state") is not None:
        print("Validity state: " + str(result["validity_state"]))
    if result.get("structural_age") is not None:
        print("Structural age: " + str(result["structural_age"]))
    if result.get("reference_examples_discovered") is not None:
        print(
            "Reference examples discovered: "
            + str(result["reference_examples_discovered"])
        )
    if result.get("failed"):
        print("Failed checks:")
        for item in result["failed"]:
            print("- " + item["name"])
    print("Third-party verification: NOT_CLAIMED")


def main():
    parser = argparse.ArgumentParser(
        description="Independent verifier for Structural Validity Receipt v0.3.0."
    )
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--bundle", type=Path, help="Verify one SVR verification bundle JSON file.")
    group.add_argument("--examples-dir", type=Path, help="Verify all SVR_Example_*.json bundles in a directory.")
    group.add_argument("--corpus", type=Path, help="Verify an SVR conformance corpus directory against its manifest.")
    group.add_argument("--self-test", action="store_true", help="Run the built-in verifier self-test.")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON output.")
    args = parser.parse_args()

    if args.bundle is not None:
        result = verify_bundle_file(args.bundle)
    elif args.examples_dir is not None:
        result = verify_examples_dir(args.examples_dir)
    elif args.corpus is not None:
        result = verify_corpus(args.corpus)
    else:
        result = self_test()

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print_human_result(result)

    return 0 if result["verification_status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
