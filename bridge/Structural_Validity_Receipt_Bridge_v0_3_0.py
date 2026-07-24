#!/usr/bin/env python3
"""
Structural Validity Receipt Bridge v0.3.0.

The bridge converts a bounded source structure into:
- an SVR verification bundle; and
- a provenance-preserving bridge receipt.

It preserves source origin and never assumes semantic equivalence.
It grants no execution authority.

Usage:
  python Structural_Validity_Receipt_Bridge_v0_3_0.py --self-test
  python Structural_Validity_Receipt_Bridge_v0_3_0.py --input source.json --output bridged.json
  python Structural_Validity_Receipt_Bridge_v0_3_0.py --input source.json --bundle-out bundle.json
  python Structural_Validity_Receipt_Bridge_v0_3_0.py --input source.json --json
"""

import argparse
import copy
import hashlib
import json
import sys
from pathlib import Path

VERSION = "0.3.0"
BRIDGE_PROFILE = "SVR-BRIDGE-1-D01"
BRIDGE_RESULT_PROFILE = "SVR-BRIDGE-RESULT-1-D01"
CORE_PROFILE = "SVR-CORE-1-D01"
BUNDLE_PROFILE = "SVR-BUNDLE-1-D01"
VALIDITY_PROFILE_CODE = "SVR-PROFILE-1-D01"
EXPECTED_VALIDITY_PROFILE_ID = "5b175723236bf87615f842c559036fa10058b82fb229017a8d6910622746b426"
CLAIM_TEXT = "Supplier B is the lowest-cost eligible supplier."
BASE_STIME_DEFAULT = 42
ALLOWED_ORIGIN_CLASSES = {"NATIVE", "DERIVED", "WRAPPED"}
SEMANTIC_EQUIVALENCE = "NOT_ASSUMED"

REQUIRED_DEPENDENCIES = [
    "supplier_A.price",
    "supplier_A.eligibility",
    "supplier_B.price",
    "supplier_B.eligibility",
    "supplier_C.price",
    "supplier_C.eligibility",
]
SUPPLIERS = ["supplier_A", "supplier_B", "supplier_C"]

VALIDITY_PROFILE = {'schema': 'SVR-VALIDITY-PROFILE-1-D01', 'version': '0.3.0', 'profile_code': 'SVR-PROFILE-1-D01', 'name': 'Supplier Selection Validity', 'question': 'Does the established result that Supplier B is the lowest-cost eligible supplier still satisfy the declared validity invariant against the current admissible dependency state?', 'established_result': 'Supplier B is the lowest-cost eligible supplier.', 'dependency_closure': {'required_dependencies': ['supplier_A.price', 'supplier_A.eligibility', 'supplier_B.price', 'supplier_B.eligibility', 'supplier_C.price', 'supplier_C.eligibility'], 'required_dependency_count': 6, 'closure_rule': 'Only changes affecting declared required dependencies are result-relevant for this profile.'}, 'validity_invariant': {'type': 'LOWEST_COST_ELIGIBLE_SUPPLIER', 'subject_supplier': 'supplier_B', 'rule': 'Supplier B remains CURRENT iff Supplier B is eligible and no other eligible supplier has a lower current price.', 'tie_policy': 'CURRENT_IF_NO_ELIGIBLE_SUPPLIER_HAS_STRICTLY_LOWER_PRICE'}, 'transition_rules': {'chronological_time_only': {'classification': 'CHRONOLOGICAL_TIME_ONLY', 'accepted_structural_transition': False, 'advances_global_stime': False, 'advances_structural_age': False}, 'outside_dependency_closure': {'classification': 'OUTSIDE_DEPENDENCY_CLOSURE', 'accepted_structural_transition': True, 'advances_global_stime': True, 'advances_structural_age': False}, 'exact_duplicate': {'classification': 'DUPLICATE', 'accepted_structural_transition': False, 'advances_global_stime': False, 'advances_structural_age': False}, 'relevant_result_preserving_change': {'classification': 'RELEVANT_RESULT_PRESERVING_CHANGE', 'accepted_structural_transition': True, 'advances_global_stime': True, 'advances_structural_age': True, 'validity_state_after_re_evaluation': 'CURRENT'}, 'relevant_result_invalidating_change': {'classification': 'RELEVANT_RESULT_INVALIDATING_CHANGE', 'accepted_structural_transition': True, 'advances_global_stime': True, 'advances_structural_age': True, 'validity_state_after_re_evaluation': 'STALE'}, 'missing_required_current_state': {'classification': 'MISSING_REQUIRED_CURRENT_STATE', 'accepted_structural_transition': True, 'advances_global_stime': True, 'advances_structural_age': True, 'validity_state_after_re_evaluation': 'INCOMPLETE'}, 'conflicting_change': {'classification': 'CONFLICTING_CHANGE', 'accepted_structural_transition': False, 'advances_global_stime': False, 'advances_structural_age': False, 'validity_state_after_re_evaluation': 'CONFLICT'}}, 'result_states': ['CURRENT', 'STALE', 'INCOMPLETE', 'CONFLICT', 'UNSUPPORTED'], 'resolution_rules': {'conflict_precedence': 'CONFLICT', 'missing_required_dependency_precedence_after_conflict_check': 'INCOMPLETE', 'current_rule': 'If no conflict or missing required dependency exists, evaluate the validity invariant against the current dependency state.', 'stale_rule': 'STALE is returned when the established result no longer satisfies the validity invariant.', 'structural_age_rule': 'Structural age counts accepted result-relevant transitions since the baseline and is not itself a validity state.', 'result_preservation_rule': 'structural_age > 0 does not automatically imply STALE.'}, 'witness_rules': {'current': 'Record why the established result still satisfies the validity invariant.', 'stale': 'Identify the current lower-cost eligible supplier and the current Supplier B price.', 'conflict': 'Identify the dependency carrying incompatible current evidence and withhold a forced validity result.', 'incomplete': 'Identify each missing required current dependency.'}, 'authority_boundary': {'execution_authority': 'NONE', 'claims': ['Structural validity is not factual truth.', 'Structural validity is not authenticity.', 'Structural validity is not approval.', 'Structural validity is not legal validity.', 'Structural validity is not safety certification.', 'Structural validity is not execution authority.']}, 'limitations': ['This profile is bounded to the three-supplier reference demonstration.', 'It does not establish whether the original supplier data is factually correct or authentic.', 'It does not authorize purchasing, payment, contracting, or any other execution.', 'It does not claim that elapsed time is irrelevant where a separate chronological rule applies.', 'It does not define a universal supplier-selection policy.'], 'validity_profile_id': '5b175723236bf87615f842c559036fa10058b82fb229017a8d6910622746b426', 'identity_rule': 'validity_profile_id = SHA256(canonical(profile_subject_without_validity_profile_id_and_identity_rule))'}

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
    mapped = "eligible" if field == "eligibility" else field
    return state[supplier][mapped]


def set_path(state, dependency, value):
    supplier, field = dependency.split(".", 1)
    mapped = "eligible" if field == "eligibility" else field
    state[supplier][mapped] = value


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
    return [
        dependency
        for dependency in REQUIRED_DEPENDENCIES
        if get_path(state, dependency) is None
    ]


def resolve_validity(current, conflict, structural_age):
    if conflict is not None:
        return {
            "state": "CONFLICT",
            "reason": "Incompatible current evidence exists for "
            + str(conflict.get("dependency"))
            + ".",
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


def validate_bridge_input(source):
    errors = []

    if not isinstance(source, dict):
        return ["bridge input must be a JSON object"]

    if source.get("schema") != "SVR-BRIDGE-INPUT-1-D01":
        errors.append("unsupported bridge input schema")

    if source.get("version") != VERSION:
        errors.append("unsupported bridge input version")

    if source.get("origin_class") not in ALLOWED_ORIGIN_CLASSES:
        errors.append("origin_class must be NATIVE, DERIVED, or WRAPPED")

    if source.get("semantic_equivalence") != SEMANTIC_EQUIVALENCE:
        errors.append("semantic_equivalence must be NOT_ASSUMED")

    if source.get("claim") != CLAIM_TEXT:
        errors.append("claim is unsupported by the bounded bridge profile")

    baseline = source.get("baseline_dependency_state")
    if not dependency_state_shape_ok(baseline, allow_missing=False):
        errors.append("baseline_dependency_state is malformed")

    transitions = source.get("transitions")
    if not isinstance(transitions, list):
        errors.append("transitions must be an array")

    chronological_age = source.get("chronological_age_minutes", 0)
    if (
        not isinstance(chronological_age, int)
        or isinstance(chronological_age, bool)
        or chronological_age < 0
    ):
        errors.append("chronological_age_minutes must be a non-negative integer")

    established_stime = source.get("established_global_stime", BASE_STIME_DEFAULT)
    if (
        not isinstance(established_stime, int)
        or isinstance(established_stime, bool)
        or established_stime < 0
    ):
        errors.append("established_global_stime must be a non-negative integer")

    return errors


def reconstruct_transitions(baseline, transitions, established_stime):
    current = copy.deepcopy(baseline)
    conflict = None
    stime = established_stime
    age = 0
    accepted_transitions = []
    unrelated_count = 0
    duplicate_count = 0
    relevant_accepted_count = 0
    seen_ids = set()

    for index, transition in enumerate(transitions):
        if not isinstance(transition, dict):
            raise ValueError("transition " + str(index + 1) + " must be an object")

        if transition.get("schema") != "SVR-TRANSITION-1-D01":
            raise ValueError("transition " + str(index + 1) + " has unsupported schema")

        if transition.get("version") != VERSION:
            raise ValueError("transition " + str(index + 1) + " has unsupported version")

        transition_id = transition.get("transition_id")
        if not isinstance(transition_id, str) or not transition_id:
            raise ValueError("transition " + str(index + 1) + " has invalid transition_id")
        if transition_id in seen_ids:
            raise ValueError("duplicate transition_id: " + transition_id)
        seen_ids.add(transition_id)

        classification = transition.get("classification")
        if classification not in TRANSITION_SEMANTICS:
            raise ValueError("unsupported transition classification: " + str(classification))

        expected_accepted, expected_relevant, stime_delta, age_delta = TRANSITION_SEMANTICS[classification]

        if transition.get("accepted") is not expected_accepted:
            raise ValueError("transition accepted flag contradicts classification")

        if expected_relevant is not None and transition.get("relevant") is not expected_relevant:
            raise ValueError("transition relevant flag contradicts classification")

        if transition.get("global_stime_before") != stime:
            raise ValueError("transition global_stime_before does not match reconstruction")

        if transition.get("structural_age_before") != age:
            raise ValueError("transition structural_age_before does not match reconstruction")

        if transition.get("global_stime_after") != stime + stime_delta:
            raise ValueError("transition global_stime_after contradicts classification")

        if transition.get("structural_age_after") != age + age_delta:
            raise ValueError("transition structural_age_after contradicts classification")

        dependency = transition.get("dependency")

        if classification in {
            "RELEVANT_RESULT_PRESERVING_CHANGE",
            "RELEVANT_RESULT_INVALIDATING_CHANGE",
            "MISSING_REQUIRED_CURRENT_STATE",
            "CONFLICTING_CHANGE",
        } and dependency not in REQUIRED_DEPENDENCIES:
            raise ValueError("result-relevant transition dependency is outside declared closure")

        if classification in {
            "RELEVANT_RESULT_PRESERVING_CHANGE",
            "RELEVANT_RESULT_INVALIDATING_CHANGE",
            "MISSING_REQUIRED_CURRENT_STATE",
        }:
            if conflict is not None:
                raise ValueError("accepted mutation cannot proceed while conflict remains unresolved")

            before_value = get_path(current, dependency)
            if transition.get("before") != before_value:
                raise ValueError("transition before value does not match reconstructed state")

            set_path(current, dependency, transition.get("after"))

            expected_state = {
                "RELEVANT_RESULT_PRESERVING_CHANGE": "CURRENT",
                "RELEVANT_RESULT_INVALIDATING_CHANGE": "STALE",
                "MISSING_REQUIRED_CURRENT_STATE": "INCOMPLETE",
            }[classification]

            resolved_after = resolve_validity(current, conflict, age + age_delta)
            if resolved_after["state"] != expected_state:
                raise ValueError("transition classification contradicts re-evaluated validity")

            if (
                classification == "MISSING_REQUIRED_CURRENT_STATE"
                and transition.get("after") is not None
            ):
                raise ValueError("missing-state transition must set the dependency to null")

        elif classification == "CONFLICTING_CHANGE":
            before_value = get_path(current, dependency)
            if transition.get("before") != before_value:
                raise ValueError("conflict accepted value does not match reconstructed state")
            conflict = {
                "dependency": dependency,
                "accepted": before_value,
                "conflicting": transition.get("after"),
            }

        elif classification == "DUPLICATE":
            duplicate_count += 1
            if dependency in REQUIRED_DEPENDENCIES:
                value = get_path(current, dependency)
                if transition.get("before") != value or transition.get("after") != value:
                    raise ValueError("duplicate transition does not match current dependency value")

        elif classification == "DUPLICATE_CONFLICT_EVIDENCE":
            duplicate_count += 1
            if conflict is None:
                raise ValueError("duplicate conflict evidence requires an active conflict")

        elif classification == "BLOCKED_BY_CONFLICT":
            if conflict is None:
                raise ValueError("blocked mutation requires an active conflict")

        elif classification == "OUTSIDE_DEPENDENCY_CLOSURE":
            unrelated_count += 1
            if dependency in REQUIRED_DEPENDENCIES:
                raise ValueError("outside-closure transition names a declared dependency")

        if expected_accepted:
            accepted_transitions.append(copy.deepcopy(transition))
            if transition.get("relevant") is True:
                relevant_accepted_count += 1

        stime += stime_delta
        age += age_delta

    return {
        "current": current,
        "conflict": conflict,
        "current_global_stime": stime,
        "structural_age": age,
        "accepted_transitions": accepted_transitions,
        "unrelated_count": unrelated_count,
        "duplicate_count": duplicate_count,
        "relevant_accepted_count": relevant_accepted_count,
    }


def build_verification_bundle(source):
    errors = validate_bridge_input(source)
    if errors:
        raise ValueError("; ".join(errors))

    baseline = copy.deepcopy(source["baseline_dependency_state"])
    transitions = copy.deepcopy(source["transitions"])
    established_stime = source.get("established_global_stime", BASE_STIME_DEFAULT)
    chronological_age = source.get("chronological_age_minutes", 0)

    reconstructed = reconstruct_transitions(
        baseline,
        transitions,
        established_stime,
    )

    current = reconstructed["current"]
    conflict = reconstructed["conflict"]
    structural_age = reconstructed["structural_age"]
    current_global_stime = reconstructed["current_global_stime"]

    validity = resolve_validity(current, conflict, structural_age)

    claim_id = sha256_id({"claim": CLAIM_TEXT})
    baseline_id = sha256_id(baseline)
    current_id = sha256_id({"current": current, "conflict": conflict})
    accepted_change_set_id = sha256_id(reconstructed["accepted_transitions"])

    result_subject = {
        "claim_id": claim_id,
        "validity_profile_id": EXPECTED_VALIDITY_PROFILE_ID,
        "baseline_dependency_state_id": baseline_id,
        "current_dependency_state_id": current_id,
        "structural_age": structural_age,
        "validity_state": validity["state"],
        "witness": validity["witness"],
    }
    validity_result_id = sha256_id(result_subject)

    receipt_subject = {
        "schema": "SVR-RECEIPT-1-D01",
        "version": VERSION,
        "core_profile": CORE_PROFILE,
        "claim": CLAIM_TEXT,
        "claim_id": claim_id,
        "validity_profile_id": EXPECTED_VALIDITY_PROFILE_ID,
        "baseline_dependency_state_id": baseline_id,
        "current_dependency_state_id": current_id,
        "structural_age": structural_age,
        "validity_state": validity["state"],
        "witness": validity["witness"],
        "validity_result_id": validity_result_id,
        "baseline_global_stime": established_stime,
        "current_global_stime": current_global_stime,
        "chronological_age_minutes": chronological_age,
        "accepted_global_transitions_since_establishment": (
            current_global_stime - established_stime
        ),
        "accepted_result_relevant_transitions": reconstructed["relevant_accepted_count"],
        "unrelated_changes_ignored": reconstructed["unrelated_count"],
        "duplicates_ignored": reconstructed["duplicate_count"],
        "conflict": conflict,
        "accepted_change_set_id": accepted_change_set_id,
    }
    receipt = {
        **receipt_subject,
        "validity_receipt_id": sha256_id(receipt_subject),
    }

    claim = {
        "schema": "SVR-CLAIM-1-D01",
        "version": VERSION,
        "claim": CLAIM_TEXT,
        "claim_id": claim_id,
        "validity_profile_code": VALIDITY_PROFILE_CODE,
        "baseline_dependency_state_id": baseline_id,
        "established_global_stime": established_stime,
        "chronological_context": {
            "established_at": source.get("established_at"),
            "chronological_expiry_rule": source.get("chronological_expiry_rule"),
        },
        "authority": {
            "execution_authority": "NONE",
        },
    }

    bundle_subject = {
        "schema": "SVR-VERIFICATION-BUNDLE-1-D01",
        "version": VERSION,
        "bundle_profile": BUNDLE_PROFILE,
        "claim": claim,
        "validity_profile": copy.deepcopy(VALIDITY_PROFILE),
        "baseline_dependency_state": baseline,
        "current_dependency_state": current,
        "transitions": transitions,
        "receipt": receipt,
        "limitations": [
            "This bundle is bounded to the supplier-selection validity profile.",
            "Bridge construction does not establish factual truth, authenticity, approval, legal validity, safety certification, or execution authority.",
            "Source semantic equivalence is not assumed.",
        ],
    }
    bundle = {
        **bundle_subject,
        "bundle_id": sha256_id(bundle_subject),
    }

    return bundle


def bridge_source(source):
    bundle = build_verification_bundle(source)

    source_subject = source.get("source_subject")
    if source_subject is None:
        source_subject = {
            "claim": source.get("claim"),
            "baseline_dependency_state": source.get("baseline_dependency_state"),
            "transitions": source.get("transitions"),
        }

    source_subject_id = sha256_id(source_subject)

    bridge_receipt_subject = {
        "schema": "SVR-BRIDGE-RECEIPT-1-D01",
        "version": VERSION,
        "bridge_profile": BRIDGE_PROFILE,
        "origin_class": source["origin_class"],
        "semantic_equivalence": SEMANTIC_EQUIVALENCE,
        "source_subject_id": source_subject_id,
        "source_reference": source.get("source_reference"),
        "generated_bundle_id": bundle["bundle_id"],
        "generated_validity_receipt_id": bundle["receipt"]["validity_receipt_id"],
        "validity_state": bundle["receipt"]["validity_state"],
        "structural_age": bundle["receipt"]["structural_age"],
        "execution_authority": "NONE",
    }
    bridge_receipt = {
        **bridge_receipt_subject,
        "bridge_receipt_id": sha256_id(bridge_receipt_subject),
    }

    result_subject = {
        "schema": "SVR-BRIDGE-RESULT-1-D01",
        "version": VERSION,
        "bridge_profile": BRIDGE_PROFILE,
        "status": "BRIDGED",
        "origin_class": source["origin_class"],
        "semantic_equivalence": SEMANTIC_EQUIVALENCE,
        "source_subject_id": source_subject_id,
        "verification_bundle": bundle,
        "bridge_receipt": bridge_receipt,
        "third_party_verification": "NOT_CLAIMED",
    }
    return {
        **result_subject,
        "bridge_result_id": sha256_id(result_subject),
    }


def load_json(path):
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def make_transition(
    transition_id,
    classification,
    dependency,
    before,
    after,
    accepted,
    relevant,
    stime_before,
    stime_after,
    age_before,
    age_after,
    note,
):
    return {
        "schema": "SVR-TRANSITION-1-D01",
        "version": VERSION,
        "transition_id": transition_id,
        "classification": classification,
        "dependency": dependency,
        "before": before,
        "after": after,
        "note": note,
        "accepted": accepted,
        "relevant": relevant,
        "global_stime_before": stime_before,
        "global_stime_after": stime_after,
        "structural_age_before": age_before,
        "structural_age_after": age_after,
    }


def reference_source(origin_class="NATIVE"):
    return {
        "schema": "SVR-BRIDGE-INPUT-1-D01",
        "version": VERSION,
        "origin_class": origin_class,
        "semantic_equivalence": "NOT_ASSUMED",
        "source_reference": "reference-source",
        "source_subject": {
            "source_type": "REFERENCE",
            "source_key": "supplier-selection-baseline",
        },
        "claim": CLAIM_TEXT,
        "baseline_dependency_state": {
            "supplier_A": {"price": 120, "eligible": True},
            "supplier_B": {"price": 100, "eligible": True},
            "supplier_C": {"price": 130, "eligible": True},
        },
        "transitions": [],
        "chronological_age_minutes": 0,
        "established_global_stime": 42,
    }


def self_test():
    checks = []

    def check(name, condition):
        checks.append({"name": name, "pass": bool(condition)})

    source = reference_source("NATIVE")
    result1 = bridge_source(source)
    result2 = bridge_source(source)

    check("native origin is preserved", result1["origin_class"] == "NATIVE")
    check("semantic equivalence is not assumed", result1["semantic_equivalence"] == "NOT_ASSUMED")
    check("bridge grants no execution authority", result1["bridge_receipt"]["execution_authority"] == "NONE")
    check("baseline bridge resolves CURRENT", result1["verification_bundle"]["receipt"]["validity_state"] == "CURRENT")
    check("baseline bridge structural age is 0", result1["verification_bundle"]["receipt"]["structural_age"] == 0)
    check("bridge result is deterministic", result1["bridge_result_id"] == result2["bridge_result_id"])
    check("bridge receipt is deterministic", result1["bridge_receipt"]["bridge_receipt_id"] == result2["bridge_receipt"]["bridge_receipt_id"])
    check("verification bundle is deterministic", result1["verification_bundle"]["bundle_id"] == result2["verification_bundle"]["bundle_id"])

    derived = reference_source("DERIVED")
    derived["transitions"] = [
        make_transition(
            "SVR-BRIDGE-T-0001",
            "RELEVANT_RESULT_PRESERVING_CHANGE",
            "supplier_B.price",
            100,
            90,
            True,
            True,
            42,
            43,
            0,
            1,
            "Supplier B price changed from 100 to 90.",
        )
    ]
    derived_result = bridge_source(derived)
    check("derived origin is preserved", derived_result["origin_class"] == "DERIVED")
    check("relevant preserving bridge remains CURRENT", derived_result["verification_bundle"]["receipt"]["validity_state"] == "CURRENT")
    check("relevant preserving bridge structural age is 1", derived_result["verification_bundle"]["receipt"]["structural_age"] == 1)

    wrapped = reference_source("WRAPPED")
    wrapped["transitions"] = [
        make_transition(
            "SVR-BRIDGE-T-0002",
            "RELEVANT_RESULT_INVALIDATING_CHANGE",
            "supplier_B.price",
            100,
            150,
            True,
            True,
            42,
            43,
            0,
            1,
            "Supplier B price changed from 100 to 150.",
        )
    ]
    wrapped_result = bridge_source(wrapped)
    check("wrapped origin is preserved", wrapped_result["origin_class"] == "WRAPPED")
    check("invalidating bridge resolves STALE", wrapped_result["verification_bundle"]["receipt"]["validity_state"] == "STALE")

    conflict_source = reference_source()
    conflict_source["transitions"] = [
        make_transition(
            "SVR-BRIDGE-T-0003",
            "CONFLICTING_CHANGE",
            "supplier_B.price",
            100,
            80,
            False,
            True,
            42,
            42,
            0,
            0,
            "Conflicting Supplier B price evidence.",
        )
    ]
    conflict_result = bridge_source(conflict_source)
    check("conflict bridge resolves CONFLICT", conflict_result["verification_bundle"]["receipt"]["validity_state"] == "CONFLICT")
    check("conflict bridge does not advance structural age", conflict_result["verification_bundle"]["receipt"]["structural_age"] == 0)

    incomplete_source = reference_source()
    incomplete_source["transitions"] = [
        make_transition(
            "SVR-BRIDGE-T-0004",
            "MISSING_REQUIRED_CURRENT_STATE",
            "supplier_C.eligibility",
            True,
            None,
            True,
            True,
            42,
            43,
            0,
            1,
            "Supplier C eligibility became unavailable.",
        )
    ]
    incomplete_result = bridge_source(incomplete_source)
    check("incomplete bridge resolves INCOMPLETE", incomplete_result["verification_bundle"]["receipt"]["validity_state"] == "INCOMPLETE")

    unrelated_source = reference_source()
    unrelated_source["transitions"] = [
        make_transition(
            "SVR-BRIDGE-T-0005",
            "OUTSIDE_DEPENDENCY_CLOSURE",
            "employee.phone",
            "old",
            "new",
            True,
            False,
            42,
            43,
            0,
            0,
            "Unrelated employee phone change.",
        )
    ]
    unrelated_result = bridge_source(unrelated_source)
    check("unrelated accepted change advances global STIME", unrelated_result["verification_bundle"]["receipt"]["current_global_stime"] == 43)
    check("unrelated accepted change leaves structural age at 0", unrelated_result["verification_bundle"]["receipt"]["structural_age"] == 0)
    check("unrelated accepted change preserves CURRENT", unrelated_result["verification_bundle"]["receipt"]["validity_state"] == "CURRENT")

    duplicate_source = reference_source()
    duplicate_source["transitions"] = [
        make_transition(
            "SVR-BRIDGE-T-0006",
            "DUPLICATE",
            "supplier_B.price",
            100,
            100,
            False,
            True,
            42,
            42,
            0,
            0,
            "Exact duplicate price replay.",
        )
    ]
    duplicate_result = bridge_source(duplicate_source)
    check("duplicate bridge leaves global STIME unchanged", duplicate_result["verification_bundle"]["receipt"]["current_global_stime"] == 42)
    check("duplicate bridge leaves structural age unchanged", duplicate_result["verification_bundle"]["receipt"]["structural_age"] == 0)
    check("duplicate bridge records duplicate count", duplicate_result["verification_bundle"]["receipt"]["duplicates_ignored"] == 1)

    changed_source_subject = copy.deepcopy(source)
    changed_source_subject["source_subject"]["source_key"] = "changed"
    changed_result = bridge_source(changed_source_subject)
    check("source provenance changes source_subject_id", changed_result["source_subject_id"] != result1["source_subject_id"])
    check("source provenance changes bridge receipt identity", changed_result["bridge_receipt"]["bridge_receipt_id"] != result1["bridge_receipt"]["bridge_receipt_id"])

    bad_origin = reference_source()
    bad_origin["origin_class"] = "UNKNOWN"
    try:
        bridge_source(bad_origin)
        bad_origin_rejected = False
    except ValueError:
        bad_origin_rejected = True
    check("unsupported origin class is rejected", bad_origin_rejected)

    bad_equivalence = reference_source()
    bad_equivalence["semantic_equivalence"] = "ASSUMED"
    try:
        bridge_source(bad_equivalence)
        bad_equivalence_rejected = False
    except ValueError:
        bad_equivalence_rejected = True
    check("semantic equivalence escalation is rejected", bad_equivalence_rejected)

    bad_claim = reference_source()
    bad_claim["claim"] = "Different claim"
    try:
        bridge_source(bad_claim)
        bad_claim_rejected = False
    except ValueError:
        bad_claim_rejected = True
    check("unsupported claim is rejected", bad_claim_rejected)

    malformed = reference_source()
    malformed["baseline_dependency_state"]["supplier_A"].pop("price")
    try:
        bridge_source(malformed)
        malformed_rejected = False
    except ValueError:
        malformed_rejected = True
    check("malformed baseline is rejected", malformed_rejected)

    passed = sum(1 for item in checks if item["pass"])
    total = len(checks)
    return {
        "profile": "SVR-BRIDGE-SELF-TEST-1-D01",
        "version": VERSION,
        "status": "PASS" if passed == total else "FAIL",
        "passed": passed,
        "total": total,
        "failed": [item for item in checks if not item["pass"]],
        "third_party_verification": "NOT_CLAIMED",
    }


def print_human(result):
    if result.get("profile") == "SVR-BRIDGE-SELF-TEST-1-D01":
        print("Structural Validity Receipt Bridge v" + VERSION)
        print("Mode: SELF_TEST")
        print(
            "Checks: "
            + str(result["passed"])
            + "/"
            + str(result["total"])
            + " "
            + result["status"]
        )
        print("Third-party verification: NOT_CLAIMED")
        return

    print("Structural Validity Receipt Bridge v" + VERSION)
    print("Bridge profile: " + BRIDGE_PROFILE)
    print("Status: " + result["status"])
    print("Origin class: " + result["origin_class"])
    print("Semantic equivalence: " + result["semantic_equivalence"])
    print(
        "Validity: "
        + result["verification_bundle"]["receipt"]["validity_state"]
        + " · structural age "
        + str(result["verification_bundle"]["receipt"]["structural_age"])
    )
    print("Bundle ID: " + result["verification_bundle"]["bundle_id"])
    print("Bridge receipt ID: " + result["bridge_receipt"]["bridge_receipt_id"])
    print("Third-party verification: NOT_CLAIMED")


def main():
    parser = argparse.ArgumentParser(
        description="Bridge bounded source structures into Structural Validity Receipt verification bundles."
    )
    parser.add_argument("--input", type=Path, help="Bridge input JSON file.")
    parser.add_argument("--output", type=Path, help="Write the full bridge result JSON.")
    parser.add_argument("--bundle-out", type=Path, help="Write only the generated verification bundle JSON.")
    parser.add_argument("--self-test", action="store_true", help="Run the built-in bridge self-test.")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON.")
    args = parser.parse_args()

    if args.self_test or args.input is None:
        result = self_test()
        if args.json:
            print(json.dumps(result, indent=2, ensure_ascii=False))
        else:
            print_human(result)
        return 0 if result["status"] == "PASS" else 1

    try:
        source = load_json(args.input)
        result = bridge_source(source)
    except Exception as exc:
        failure = {
            "profile": BRIDGE_RESULT_PROFILE,
            "version": VERSION,
            "status": "REFUSED",
            "reason": str(exc),
            "third_party_verification": "NOT_CLAIMED",
        }
        if args.json:
            print(json.dumps(failure, indent=2, ensure_ascii=False))
        else:
            print("Structural Validity Receipt Bridge v" + VERSION)
            print("Status: REFUSED")
            print("Reason: " + str(exc))
            print("Third-party verification: NOT_CLAIMED")
        return 1

    if args.output is not None:
        args.output.write_text(
            json.dumps(result, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )

    if args.bundle_out is not None:
        args.bundle_out.write_text(
            json.dumps(result["verification_bundle"], indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )

    if args.json or (args.output is None and args.bundle_out is None):
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print_human(result)

    return 0


if __name__ == "__main__":
    sys.exit(main())
