# ⭐ Structural Validity Receipt — Quickstart

## Structural Age and Deterministic Validity Resolution for Established Results

**Version:** `v0.3.0`  
**Core:** `SVR-CORE-1-D01`  
**Validity Profile:** `SVR-PROFILE-1-D01`  
**Audit:** `SVR-AUDIT-1-D02`

**Deterministic • Dependency-Scoped • Change-Aware • Verification-Oriented**

---

# What Structural Validity Receipt Demonstrates

Structural Validity Receipt (SVR) is a bounded reference architecture for determining whether an established result still survives the structural changes that actually matter to it.

Its central principle is:

`Structural age tells how much relevant accepted change occurred.`

`Structural validity tells whether the established result survived that change.`

The current implementation separates:

`chronological age`

`global accepted structural progression`

`claim-specific structural age`

`claim-specific structural validity`

The current v0.3.0 reference model demonstrates:

- a declared established result;
- an explicit result-affecting dependency closure;
- a baseline dependency state;
- declared structural transition lineage, including accepted changes and conflict evidence;
- claim-specific structural age;
- deterministic validity re-evaluation;
- explicit `CURRENT`, `STALE`, `INCOMPLETE`, `CONFLICT`, and `UNSUPPORTED` states;
- result-preserving relevant change;
- duplicate immunity;
- unrelated-change isolation;
- deterministic receipts and witnesses;
- independently reconstructable verification bundles;
- five conforming reference examples;
- a 17-vector conformance corpus;
- hostile-vector rejection;
- a separate Python verifier;
- a standalone browser verifier;
- bridge-based one-sided adoption.

The adoption principle is:

`Adopt on one side. Verify on the other. Integrate only when useful.`

---

# Choose Your Starting Path

You do not need to use every part of the repository.

Choose the path that matches what you want to do.

## Path A — Explore Structural Validity

Open:

[demo/Structural_Validity_Receipt_Reference_Demo_v0_3_0.html](demo/Structural_Validity_Receipt_Reference_Demo_v0_3_0.html)

Use the browser reference to observe how chronological age, global STIME, structural age, and validity behave independently.

---

## Path B — Verify an SVR Bundle

Open:

[verify/Structural_Validity_Receipt_Standalone_Verifier_v0_3_0.html](verify/Structural_Validity_Receipt_Standalone_Verifier_v0_3_0.html)

Load a supported SVR verification bundle.

The path is:

`receive bundle -> load locally -> reconstruct -> PASS or FAIL`

No shared database, live producer connection, or central registry is required for the demonstrated local verification path.

---

## Path C — Verify with Python

Use:

[verify/Structural_Validity_Receipt_Verifier_v0_3_0.py](verify/Structural_Validity_Receipt_Verifier_v0_3_0.py)

The Python verifier can:

- run its self-test;
- verify one bundle;
- verify all reference examples;
- verify the complete conformance corpus;
- emit machine-readable JSON.

---

## Path D — Adopt from an Existing Structured Result

Use:

[bridge/Structural_Validity_Receipt_Bridge_v0_3_0.py](bridge/Structural_Validity_Receipt_Bridge_v0_3_0.py)

The bridge supports:

`NATIVE`

`DERIVED`

`WRAPPED`

and preserves:

`semantic_equivalence = NOT_ASSUMED`

The bridge produces an independently verifiable SVR bundle without silently claiming semantic equivalence or execution authority.

---

# 60-Second Browser Start

Open:

[demo/Structural_Validity_Receipt_Reference_Demo_v0_3_0.html](demo/Structural_Validity_Receipt_Reference_Demo_v0_3_0.html)

The established result is:

`Supplier B is the lowest-cost eligible supplier.`

The baseline is:

| Supplier | Price | Eligible |
|---|---:|---|
| Supplier A | 120 | true |
| Supplier B | 100 | true |
| Supplier C | 130 | true |

Try these actions.

## 1. Advance Chronological Time

Expected:

`Chronological Age increases`

while:

`Global STIME unchanged`

`Structural Age unchanged`

This demonstrates:

`time passing != structural aging`

## 2. Apply an Unrelated Change

Expected:

`Global STIME increases`

while:

`Structural Age remains 0`

This demonstrates:

`global change != result-relevant change`

## 3. Replay an Exact Duplicate

Expected:

`Global STIME unchanged`

`Structural Age unchanged`

This demonstrates:

`duplicate replay != new accepted structure`

## 4. Lower Supplier B Price to 90

Expected:

`Structural Age becomes 1`

and:

`Validity remains CURRENT`

This demonstrates:

`relevant change != automatic invalidation`

## 5. Reset, Then Raise Supplier B Price to 150

Expected:

`Structural Age becomes 1`

and:

`Validity becomes STALE`

## 6. Introduce Conflicting Price Evidence

Expected:

`Validity = CONFLICT`

The current accepted dependency value is not silently overwritten.

## 7. Remove Required Eligibility State

Expected:

`Validity = INCOMPLETE`

The missing required dependency is not silently inferred.

---

# Run the Browser Audit

Open the developer console in the reference demo and run:

```javascript
await SVR_AUDIT.runAll()
```

Expected current result:

```text
156/156 PASS
```

Current grouped results:

```text
CORE                 15/15 PASS
TIME_AND_RELEVANCE   20/20 PASS
VALIDITY_STATES      23/23 PASS
IDENTITY             34/34 PASS
REGRESSIONS          37/37 PASS
FEATURE_COVERAGE     27/27 PASS
```

Inspect the current demo state with:

```javascript
SVR_AUDIT.inspect()
```

Read the latest full audit with:

```javascript
SVR_AUDIT.last()
```

The browser result is a reference implementation audit.

It is not third-party verification.

---

# Minimum Requirements

For the browser reference and standalone verifier:

- a current browser;
- JavaScript enabled;
- local file access sufficient to open HTML files.

For the Python verifier and bridge:

- Python 3;
- access to the local repository files.

The demonstrated local paths do not require:

- a server;
- a database;
- a central registry;
- a cloud service;
- an external AI model;
- an internet connection for ordinary local execution.

---

# Current Repository Layout

```text
Structural-Validity-Receipt/
│
├── README.md
├── Quickstart.md
├── FAQ.md
├── VERIFY.md
├── LICENSE
├── SHA256SUMS.txt
│
├── demo/
│   └── Structural_Validity_Receipt_Reference_Demo_v0_3_0.html
│
├── verify/
│   ├── Structural_Validity_Receipt_Verifier_v0_3_0.py
│   └── Structural_Validity_Receipt_Standalone_Verifier_v0_3_0.html
│
├── bridge/
│   └── Structural_Validity_Receipt_Bridge_v0_3_0.py
│
├── profiles/
│   ├── SVR_Supplier_Selection_Validity_Profile_v0_3_0.json
│   └── SVR_Validity_Profile_Manifest_v0_3_0.json
│
├── schemas/
│   ├── SVR_Claim_Schema_v0_3_0.json
│   ├── SVR_Dependency_State_Schema_v0_3_0.json
│   ├── SVR_Transition_Schema_v0_3_0.json
│   ├── SVR_Validity_Profile_Schema_v0_3_0.json
│   ├── SVR_Validity_Profile_Manifest_Schema_v0_3_0.json
│   ├── SVR_Validity_Receipt_Schema_v0_3_0.json
│   └── SVR_Verification_Bundle_Schema_v0_3_0.json
│
├── examples/
│   ├── SVR_Example_01_Current_Baseline_v0_3_0.json
│   ├── SVR_Example_02_Current_After_Relevant_Change_v0_3_0.json
│   ├── SVR_Example_03_Stale_After_Invalidating_Change_v0_3_0.json
│   ├── SVR_Example_04_Conflict_v0_3_0.json
│   ├── SVR_Example_05_Incomplete_v0_3_0.json
│   └── SVR_Reference_Examples_Manifest_v0_3_0.json
│
├── corpus/
│   ├── conforming/
│   ├── hostile/
│   ├── SVR_Conformance_Corpus_Manifest_v0_3_0.json
│   └── SVR_Conformance_Corpus_Guide_v0_3_0.txt
│
├── evidence/
│   ├── SVR_Verification_Evidence_v0_3_0.json
│   ├── SVR_Evidence_Manifest_v0_3_0.json
│   └── SVR_Verification_Summary_v0_3_0.txt
│
└── docs/
    ├── Structural-Validity-Receipt-Architecture-Diagram.png
    ├── Structural_Validity_Receipt_Core_Architecture_v0_3_0.txt
    ├── Structural_Validity_Receipt_Conformance_v0_3_0.txt
    └── Structural_Validity_Receipt_Audit_and_Verification_Guide_v0_3_0.txt
```

All paths in this Quickstart are relative to the repository root.

---

# The Current Validity States

The current bounded result states are:

`CURRENT`

`STALE`

`INCOMPLETE`

`CONFLICT`

`UNSUPPORTED`

The resolver precedence is:

`unresolved conflict -> CONFLICT`

`else missing required dependency -> INCOMPLETE`

`else validity invariant holds -> CURRENT`

`else -> STALE`

---

# The Current Dependency Closure

The current reference validity profile depends on exactly:

`supplier_A.price`

`supplier_A.eligibility`

`supplier_B.price`

`supplier_B.eligibility`

`supplier_C.price`

`supplier_C.eligibility`

A structurally accepted change outside this closure may advance global structural progression.

It does not advance claim-specific structural age.

---

# The Current Validity Invariant

The current reference invariant is:

`Supplier B remains CURRENT iff Supplier B is eligible and no other eligible supplier has a lower current price.`

The tie policy is:

`CURRENT_IF_NO_ELIGIBLE_SUPPLIER_HAS_STRICTLY_LOWER_PRICE`

Therefore an equal-price eligible competitor does not automatically make the result STALE.

---

# Structural Age Quick Reference

## Chronological-only change

Expected:

`Global STIME +0`

`Structural Age +0`

## Unrelated accepted change

Expected:

`Global STIME +1`

`Structural Age +0`

## Exact duplicate

Expected:

`Global STIME +0`

`Structural Age +0`

## Relevant accepted change

Expected:

`Global STIME +1`

`Structural Age +1`

The validity result is then independently re-evaluated.

It may become:

`CURRENT`

`STALE`

or:

`INCOMPLETE`

depending on the resulting admissible dependency state.

---

# Verify One Bundle with Python

From the repository root:

```bat
python verify\Structural_Validity_Receipt_Verifier_v0_3_0.py --bundle examples\SVR_Example_02_Current_After_Relevant_Change_v0_3_0.json
```

This example demonstrates:

`Validity = CURRENT`

`Structural Age = 1`

For machine-readable output:

```bat
python verify\Structural_Validity_Receipt_Verifier_v0_3_0.py --bundle examples\SVR_Example_02_Current_After_Relevant_Change_v0_3_0.json --json
```

---

# Run the Python Verifier Self-Test

Run:

```bat
python verify\Structural_Validity_Receipt_Verifier_v0_3_0.py --self-test
```

Expected current result:

```text
22/22 PASS
```

The current verifier declaration preserves:

`third_party_verification = NOT_CLAIMED`

---

# Verify All Reference Examples

Run:

```bat
python verify\Structural_Validity_Receipt_Verifier_v0_3_0.py --examples-dir examples
```

The current reference example set contains five conforming bundles.

Expected bounded outcomes:

| Example | Validity | Structural age |
|---|---|---:|
| Baseline | `CURRENT` | 0 |
| Relevant result-preserving change | `CURRENT` | 1 |
| Relevant result-invalidating change | `STALE` | 1 |
| Conflicting evidence | `CONFLICT` | 0 |
| Missing required dependency | `INCOMPLETE` | 1 |

---

# Verify the Complete Conformance Corpus with Python

Run:

```bat
python verify\Structural_Validity_Receipt_Verifier_v0_3_0.py --corpus corpus
```

Expected current result:

```text
Corpus checks: 100/100 PASS
Conforming: 5/5 PASS
Hostile: 12/12 FAIL as expected
Unexpected acceptance: 0
```

The key hostile-corpus safety indicator is:

`unexpected acceptance = 0`

---

# Verify One Bundle in the Standalone Browser Verifier

Open:

[verify/Structural_Validity_Receipt_Standalone_Verifier_v0_3_0.html](verify/Structural_Validity_Receipt_Standalone_Verifier_v0_3_0.html)

Choose:

`examples/SVR_Example_02_Current_After_Relevant_Change_v0_3_0.json`

Then select:

**Verify Loaded Bundle**

The current recorded result is:

`76/76 PASS`

with:

`Validity State = CURRENT`

`Structural Age = 1`

---

# Verify the Complete Corpus in the Standalone Browser Verifier

Open the standalone verifier.

Select:

**Choose Corpus Folder**

Choose the entire:

`corpus`

folder.

The current folder contains 19 files in total.

Then select:

**Verify Loaded Corpus**

Expected:

```text
100/100 PASS
Conforming 5/5 PASS
Hostile 12/12 FAIL as expected
Unexpected acceptance 0
```

The same corpus path is also available from the console after the folder is loaded:

```javascript
await SVR_VERIFY_AUDIT.corpus()
```

Inspect the verifier state with:

```javascript
SVR_VERIFY_AUDIT.inspect()
```

---

# Run the Standalone Verifier Self-Test

Use the visible:

**Run Verifier Self-Test**

control.

The current recorded result is:

`14/14 PASS`

The console path is:

```javascript
await SVR_VERIFY_AUDIT.runAll()
```

---

# Run the Bridge Self-Test

From the repository root:

```bat
python bridge\Structural_Validity_Receipt_Bridge_v0_3_0.py --self-test
```

Expected:

```text
28/28 PASS
```

For machine-readable output:

```bat
python bridge\Structural_Validity_Receipt_Bridge_v0_3_0.py --self-test --json
```

---

# Generate an SVR Bundle with the Bridge

For a supported bridge input:

```bat
python bridge\Structural_Validity_Receipt_Bridge_v0_3_0.py --input source.json --bundle-out generated_bundle.json
```

Then verify the generated bundle independently:

```bat
python verify\Structural_Validity_Receipt_Verifier_v0_3_0.py --bundle generated_bundle.json
```

The bridge preserves:

`origin_class = NATIVE | DERIVED | WRAPPED`

`semantic_equivalence = NOT_ASSUMED`

`execution_authority = NONE`

---

# Verification Status Is Not Validity State

These are separate concepts.

A bundle may reconstruct as:

`verification_status = PASS`

while:

`validity_state = STALE`

This means the verifier successfully reconstructed a structurally valid STALE result.

Likewise, a hostile vector may produce:

`observed verification status = FAIL`

while the corpus vector itself records:

`status = PASS`

because rejection was the expected behavior.

---

# Main Verification Sequence

For a complete local verification pass:

## 1. Browser reference audit

Open the reference demo and run:

```javascript
await SVR_AUDIT.runAll()
```

Expected:

`156/156 PASS`

## 2. Python verifier self-test

Run:

```bat
python verify\Structural_Validity_Receipt_Verifier_v0_3_0.py --self-test
```

Expected:

`22/22 PASS`

## 3. Reference examples

Run:

```bat
python verify\Structural_Validity_Receipt_Verifier_v0_3_0.py --examples-dir examples
```

Expected:

all five reference examples verify successfully.

## 4. Python corpus

Run:

```bat
python verify\Structural_Validity_Receipt_Verifier_v0_3_0.py --corpus corpus
```

Expected:

`100/100 PASS`

## 5. Standalone verifier self-test

Open the standalone verifier and run its self-test.

Expected:

`14/14 PASS`

## 6. Standalone result-preserving example

Load:

`SVR_Example_02_Current_After_Relevant_Change_v0_3_0.json`

Expected:

`76/76 PASS`

`CURRENT`

`Structural Age 1`

## 7. Standalone corpus

Load the entire `corpus` folder.

Expected:

`100/100 PASS`

## 8. Bridge

Run:

```bat
python bridge\Structural_Validity_Receipt_Bridge_v0_3_0.py --self-test
```

Expected:

`28/28 PASS`

---

# Current Reference Verification Summary

| Surface | Result |
|---|---:|
| Browser reference audit | **156/156 PASS** |
| Browser regressions | **37/37 PASS** |
| Browser feature coverage | **27/27 PASS** |
| Python verifier self-test | **22/22 PASS** |
| Python corpus | **100/100 PASS** |
| Standalone verifier self-test | **14/14 PASS** |
| Standalone reference bundle | **76/76 PASS** |
| Standalone corpus | **100/100 PASS** |
| Bridge self-test | **28/28 PASS** |
| Bridge-generated bundle independent verification | **61/61 PASS** |
| Unexpected hostile acceptance | **0** |
| Third-party verification | **Not claimed** |
| Execution authority | **NONE** |

---

# Recommended Reading Order

For a complete review:

1. [README](README.md)
2. [Quickstart](Quickstart.md)
3. [Verification Guide](VERIFY.md)
4. [Core Architecture](docs/Structural_Validity_Receipt_Core_Architecture_v0_3_0.txt)
5. [Conformance Specification](docs/Structural_Validity_Receipt_Conformance_v0_3_0.txt)
6. [Audit and Verification Guide](docs/Structural_Validity_Receipt_Audit_and_Verification_Guide_v0_3_0.txt)
7. [FAQ](FAQ.md)

For implementation details, also inspect:

- [Validity Profile](profiles/SVR_Supplier_Selection_Validity_Profile_v0_3_0.json)
- [Validity Profile Manifest](profiles/SVR_Validity_Profile_Manifest_v0_3_0.json)
- [Schemas](schemas/)
- [Reference Examples](examples/)
- [Conformance Corpus](corpus/)
- [Verification Evidence](evidence/)

---

# What the Current Version Demonstrates

Within the declared v0.3.0 bounded profile:

- chronological age can advance without structural age;
- global structural progression can advance without claim-specific structural age;
- structural age can increase while validity remains CURRENT;
- relevant accepted change can make a result STALE;
- missing required dependency state produces INCOMPLETE;
- incompatible current evidence produces CONFLICT;
- duplicates do not create structural aging;
- independent verifiers reconstruct the declared result;
- hostile bundles are rejected;
- bridge adoption can preserve source origin without assuming semantic equivalence.

---

# What the Current Version Does Not Claim

The current implementation does not establish:

- universal validity semantics;
- universal freshness semantics;
- universal supplier-selection rules;
- factual truth of source data;
- source authenticity from structural reconstruction alone;
- legal validity;
- regulatory approval;
- safety certification;
- operational execution authority;
- universal interoperability;
- third-party certification;
- absence of all defects.

---

# Final Summary

To explore:

`demo/ -> observe structural age and validity`

To verify:

`verify/ -> reconstruct bundles and challenge the corpus`

To adopt from existing structured results:

`bridge/ -> produce a provenance-preserving SVR bundle`

The core principle is:

`Structural age tells how much relevant accepted change occurred.`

`Structural validity tells whether the established result survived that change.`

The adoption principle is:

`Adopt on one side. Verify on the other. Integrate only when useful.`

This is the Structural Validity Receipt v0.3.0 Quickstart.
