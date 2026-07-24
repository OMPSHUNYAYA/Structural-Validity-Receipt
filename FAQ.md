# ⭐ FAQ — Structural Validity Receipt

## Structural Age and Deterministic Validity Resolution for Established Results

**Deterministic • Dependency-Scoped • Change-Aware • Verification-Oriented**

---

## SECTION A — Purpose & Positioning

### A1. What is Structural Validity Receipt?

Structural Validity Receipt (SVR) is a bounded structural architecture for determining whether an established result still survives the structural changes that actually matter to it.

Its central questions are:

`how much relevant accepted structure changed?`

and:

`does the established result still hold?`

The current conceptual model is:

`SVR = (C, D, B, T, P, V)`

where:

`C = established claim or result`

`D = declared result-affecting dependency closure`

`B = baseline dependency state`

`T = structural transition lineage`

`P = identified validity profile`

`V = schemas, rules, identities, receipts, witnesses, and verification material`

---

### A2. What is the central principle?

`Structural age tells how much relevant accepted change occurred.`

`Structural validity tells whether the established result survived that change.`

The adoption principle is:

`Adopt on one side. Verify on the other. Integrate only when useful.`

---

### A3. What problem does SVR address?

Many systems use elapsed time, global version movement, or repeated full re-interpretation to decide whether an old result is still usable.

Those signals may be useful, but they do not answer the same question.

SVR separates:

`time passing`

from:

`relevant structure changing`

and separates:

`relevant structure changing`

from:

`result invalidation`

---

### A4. Is SVR a replacement for timestamps?

No.

Chronological time remains useful for:

- expiry;
- deadlines;
- recertification;
- freshness windows;
- legal or policy requirements.

SVR addresses a different structural question:

`what result-relevant accepted structure changed, and did the established result survive it?`

---

### A5. Is SVR a logical clock?

No.

Logical clocks address event ordering and causality.

SVR uses structural progression concepts but focuses on:

- result-specific dependency closure;
- claim-specific structural age;
- result-survival re-evaluation.

---

### A6. Is SVR a cache invalidation system?

No.

Some dependency-aware cache ideas are related at a broad mechanism level, but SVR is not defined as a cache system.

Its bounded architecture combines:

`accepted structural progression`

`+ declared result-specific dependency closure`

`+ structural age`

`+ validity re-evaluation`

`+ explicit CONFLICT and INCOMPLETE states`

`+ receipts and witnesses`

`+ independent reconstruction`

---

### A7. Is SVR a universal truth oracle?

No.

A result can remain structurally CURRENT even when the underlying source data is false.

SVR preserves:

`structural validity != factual truth`

---

### A8. Is SVR a certification system?

No.

The current project preserves:

`third_party_verification = NOT_CLAIMED`

and:

`execution_authority = NONE`

---

### A9. What is the current reference result?

The current v0.3.0 reference result is:

`Supplier B is the lowest-cost eligible supplier.`

---

### A10. What is the current bounded architectural contribution?

The current differentiated combination is:

`accepted structural progression`

`+ result-specific declared dependency closure`

`+ claim-specific structural age`

`+ result-survival re-evaluation`

`+ explicit conflict and incomplete states`

`+ receipts and witnesses`

`+ portable independent verification`

No claim is made that every individual mechanism is new.

---

## SECTION B — Structural Age, Global STIME & Chronological Time

### B1. What is chronological age?

Chronological age is how much physical time has passed since the result was established.

---

### B2. What is global STIME in the current reference model?

Global STIME represents bounded accepted structural progression in the current reference implementation.

It is separate from elapsed time.

---

### B3. What is structural age?

Structural age is the count of accepted result-relevant transitions since the established baseline.

Conceptually:

`structural_age = count(accepted result-relevant transitions since baseline)`

---

### B4. Is structural age measured in seconds or days?

No.

Structural age is not a physical-time duration.

It is a result-specific structural progression count under the current bounded model.

---

### B5. Can global STIME increase while structural age remains 0?

Yes.

An accepted change outside the declared result-affecting dependency closure may advance global structural progression without aging the result.

---

### B6. Can chronological age increase while global STIME remains unchanged?

Yes.

Pure elapsed time does not create an accepted structural transition in the current reference model.

---

### B7. Can structural age be greater than 0 while validity remains CURRENT?

Yes.

This is one of the defining SVR behaviors.

A relevant accepted change may occur while the established result still satisfies its validity invariant.

---

### B8. Does structural age greater than 0 mean STALE?

No.

The architecture explicitly preserves:

`structural age > 0 != automatic STALE`

---

### B9. Can a result be chronologically old but structurally unchanged?

Yes.

For example:

`30 days old + zero relevant accepted change -> structural age 0`

The result may still be CURRENT under the structural validity profile.

---

### B10. Can a very recent result become STALE?

Yes.

One material accepted dependency change may invalidate the result immediately.

---

## SECTION C — Dependency Closure & Validity Profile

### C1. What is a result-affecting dependency closure?

It is the declared set of dependencies that can affect the bounded result.

The current reference profile declares exactly six dependencies:

`supplier_A.price`

`supplier_A.eligibility`

`supplier_B.price`

`supplier_B.eligibility`

`supplier_C.price`

`supplier_C.eligibility`

---

### C2. Why must the dependency closure be explicit?

Because structural age is claim-specific.

Without an explicit closure, the system cannot distinguish:

`global change`

from:

`result-relevant change`

---

### C3. Does every system-wide change age the result?

No.

Only accepted changes within the declared result-affecting dependency closure advance claim-specific structural age under the current profile.

---

### C4. What is the current validity invariant?

The current bounded invariant is:

`Supplier B remains CURRENT iff Supplier B is eligible and no other eligible supplier has a lower current price.`

---

### C5. What happens in a tie?

The current tie policy is:

`CURRENT_IF_NO_ELIGIBLE_SUPPLIER_HAS_STRICTLY_LOWER_PRICE`

Therefore another eligible supplier with the same price does not automatically make Supplier B STALE.

---

### C6. Are the validity rules identified?

Yes.

The current validity profile is published as identified structure.

This allows the verifier to bind a result to the exact declared question and rules used for evaluation.

---

### C7. Can two different validity profiles share one identity?

No.

A profile change changes the canonical profile subject and therefore changes its profile identity.

---

### C8. Can SVR silently add dependencies?

No.

A conforming implementation must not silently expand the declared dependency closure.

A different dependency requirement needs an explicitly revised profile.

---

### C9. Can SVR silently ignore a required dependency?

No.

If a required dependency is missing, the result becomes INCOMPLETE under the current profile.

---

### C10. Can another domain define a different dependency closure?

Yes.

The current supplier-selection profile is only one bounded reference profile.

Another domain would require its own declared and identified profile.

---

C11. Does SVR prove that the declared dependency closure is complete?

No.

The current v0.3.0 model treats the identified dependency closure as the bounded profile boundary for validity resolution.

SVR can verify that resolution is consistent with that declared closure, but it does not independently prove that every real-world dependency has been discovered.

Therefore:

declared dependency closure != demonstrated universal dependency completeness

Future work may explore bounded closure assurance, closure derivation, and missing-dependency challenge mechanisms.

---

## SECTION D — Validity States

### D1. What are the current result states?

The current bounded states are:

`CURRENT`

`STALE`

`INCOMPLETE`

`CONFLICT`

`UNSUPPORTED`

---

### D2. What does CURRENT mean?

CURRENT means:

The established result still satisfies the declared validity invariant against the current admissible dependency state.

It does not automatically mean:

- factually true;
- authentic;
- approved;
- legally valid;
- safe;
- executable.

---

### D3. What does STALE mean?

STALE means:

The established result no longer satisfies the declared validity invariant against the current admissible dependency state.

---

### D4. Is STALE based on elapsed time?

Not in the structural validity resolver.

A separate domain may impose chronological expiry rules, but SVR does not silently convert elapsed time into structural staleness.

---

### D5. What does INCOMPLETE mean?

At least one required current dependency is unavailable.

The system does not silently infer the missing value.

---

### D6. What does CONFLICT mean?

Incompatible current evidence prevents one admissible current dependency state from being forced.

The system does not silently choose one conflicting value.

---

### D7. What does UNSUPPORTED mean?

The requested evaluation is outside the supported bounded model.

Examples may include:

- unsupported claim;
- unsupported profile;
- unsupported transition class;
- unsupported schema version.

---

### D8. What is the current resolution precedence?

The current resolver applies:

`conflict -> CONFLICT`

`else missing required dependency -> INCOMPLETE`

`else invariant holds -> CURRENT`

`else -> STALE`

---

### D9. Can STALE later become CURRENT again?

Yes.

A later relevant accepted change may restore the validity invariant.

Structural age continues to increase.

---

### D10. Is verification PASS the same as validity CURRENT?

No.

A bundle with:

`validity_state = STALE`

may still have:

`verification_status = PASS`

because the verifier correctly reconstructed a valid STALE result.

---

## SECTION E — Transition Semantics

### E1. What transition classes are currently recognized?

The current bounded model includes:

`CHRONOLOGICAL_TIME_ONLY`

`OUTSIDE_DEPENDENCY_CLOSURE`

`DUPLICATE`

`RELEVANT_RESULT_PRESERVING_CHANGE`

`RELEVANT_RESULT_INVALIDATING_CHANGE`

`MISSING_REQUIRED_CURRENT_STATE`

`CONFLICTING_CHANGE`

`DUPLICATE_CONFLICT_EVIDENCE`

`BLOCKED_BY_CONFLICT`

---

### E2. What happens with a chronological-only transition?

Expected:

`Global STIME +0`

`Structural Age +0`

Chronological age may increase independently.

---

### E3. What happens with an unrelated accepted change?

Expected:

`Global STIME +1`

`Structural Age +0`

---

### E4. What happens with an exact duplicate?

Expected:

`Global STIME +0`

`Structural Age +0`

No new accepted structure is created.

---

### E5. What is a result-preserving relevant change?

It is an accepted dependency change that advances structural age but leaves the established result CURRENT after re-evaluation.

Reference example:

`Supplier B price 100 -> 90`

Result:

`Structural Age = 1`

`Validity = CURRENT`

---

### E6. What is a result-invalidating relevant change?

It is an accepted dependency change that advances structural age and causes the established result to fail its validity invariant.

Reference example:

`Supplier B price 100 -> 150`

Result:

`Structural Age = 1`

`Validity = STALE`

---

### E7. What happens when a required dependency becomes unavailable?

The current bounded transition can advance structural age and produce:

`INCOMPLETE`

---

### E8. Does conflict evidence advance structural age?

No.

The current reference model does not admit the conflicting evidence as one accepted current state.

Therefore:

`Global STIME +0`

`Structural Age +0`

for the conflicting evidence event.

---

### E9. Can accepted mutation continue while conflict remains unresolved?

Not in the current bounded reference flow.

Later mutation is blocked while unresolved conflict remains active.

---

### E10. Can duplicate replay make a result structurally older?

No.

Repeated duplicates do not advance structural age.

---

## SECTION F — Receipts, Witnesses & Identities

### F1. What is a Structural Validity Receipt?

It is a bounded record of the reconstructed validity result and the structural subjects used to identify what was evaluated.

---

### F2. What does the receipt contain?

The current receipt includes fields such as:

- claim;
- validity profile identity;
- baseline dependency identity;
- current dependency identity;
- structural age;
- validity state;
- witness;
- validity result identity;
- global STIME information;
- chronological age;
- accepted relevant transition count;
- duplicate count;
- unrelated-change count;
- conflict state where applicable;
- accepted change-set identity;
- receipt identity.

---

### F3. What is a witness?

A witness explains the bounded reason for the current validity result.

Examples include:

- why the result is still CURRENT;
- which supplier now makes the result STALE;
- which dependency is missing;
- which dependency carries conflicting evidence.

---

### F4. Why separate structural age from validity state in the receipt?

Because they answer different questions.

The receipt must be able to represent:

`structural_age = 1`

and:

`validity_state = CURRENT`

without contradiction.

---

### F5. What identities are separated?

The architecture distinguishes conceptually:

- claim identity;
- validity profile identity;
- baseline dependency state identity;
- current dependency state identity;
- accepted change-set identity;
- validity result identity;
- validity receipt identity;
- verification bundle identity;
- bridge source subject identity;
- bridge receipt identity;
- bridge result identity.

---

### F6. Why are these identities separate?

Because a change may legitimately affect one structural subject without affecting another.

For example, an unrelated accepted change may advance global structural progression while preserving:

- current dependency state identity;
- structural age;
- validity result identity.

---

### F7. Does chronological age necessarily change the validity result identity?

No.

Chronological context may change while the structurally reconstructed validity result remains the same.

---

### F8. Does a producer-generated CURRENT label become verification authority?

No.

The verifier reconstructs the result from the declared bundle structure.

---

## SECTION G — Verification

### G1. What verification paths are included?

The current repository includes:

- browser reference audit;
- independent Python verifier;
- standalone browser verifier;
- conformance corpus;
- bridge self-test;
- verification evidence records.

---

### G2. What is the current browser audit result?

`156/156 PASS`

The grouped results are:

`CORE 15/15 PASS`

`TIME_AND_RELEVANCE 20/20 PASS`

`VALIDITY_STATES 23/23 PASS`

`IDENTITY 34/34 PASS`

`REGRESSIONS 37/37 PASS`

`FEATURE_COVERAGE 27/27 PASS`

---

### G3. What is the current Python verifier self-test result?

`22/22 PASS`

---

### G4. What is the current Python corpus result?

`100/100 PASS`

with:

`5/5 conforming PASS`

`12/12 hostile FAIL as expected`

`unexpected acceptance = 0`

---

### G5. What is the current standalone verifier self-test result?

`14/14 PASS`

---

### G6. Has the defining CURRENT-after-relevant-change case been verified separately?

Yes.

The standalone browser verifier produced:

`76/76 PASS`

with:

`Validity = CURRENT`

`Structural Age = 1`

---

### G7. What is the current standalone browser corpus result?

`100/100 PASS`

with:

`5/5 conforming PASS`

`12/12 hostile FAIL as expected`

`unexpected acceptance = 0`

---

### G8. What does the verifier reconstruct?

The current verifier reconstructs and checks:

- supported claim;
- profile identity;
- baseline dependency state;
- transition progression;
- global STIME;
- structural age;
- current dependency state;
- conflict state;
- validity result;
- witness;
- accepted change-set identity;
- validity result identity;
- receipt identity;
- bundle identity.

---

### G9. What does a hostile vector PASS mean in the corpus?

It means the hostile vector failed verification as expected.

The relation is:

`expected FAIL + observed FAIL -> corpus vector PASS`

---

### G10. What is unexpected acceptance?

It means a hostile vector was accepted when it should have been rejected.

The expected value is:

`unexpected acceptance = 0`

---

### G11. Is the Python verifier third-party verification?

No.

It is a separate implementation path within the project.

The project preserves:

`third_party_verification = NOT_CLAIMED`

---

### G12. Does verification prove factual truth?

No.

Successful verification establishes bounded structural consistency under the declared profile.

It does not establish:

- factual truth;
- source authenticity;
- legal validity;
- regulatory approval;
- safety certification;
- execution authority.

---

## SECTION H — Conformance Corpus

### H1. How many corpus vectors are included?

The current corpus contains:

`5 conforming vectors`

`12 hostile vectors`

`17 total vectors`

---

### H2. What are the five conforming cases?

They cover:

- CURRENT at baseline;
- CURRENT after relevant result-preserving change;
- STALE after relevant invalidating change;
- CONFLICT;
- INCOMPLETE.

---

### H3. What do the hostile vectors test?

They currently test:

- claim tampering;
- profile-rule tampering;
- baseline-state tampering;
- current-state tampering;
- structural-age mismatch;
- validity-state mismatch;
- receipt identity tampering;
- bundle identity tampering;
- transition-classification contradiction;
- duplicate progression;
- conflict forced as accepted progression;
- incomplete structure forced to CURRENT.

---

### H4. Why does the standalone verifier load the entire corpus folder?

Because corpus verification uses:

- the manifest;
- all 17 vector files;
- the expected result metadata.

The current folder also contains a human-readable guide.

---

### H5. How many files are in the current corpus folder?

The current complete corpus folder contains 19 files.

---

### H6. What is the expected corpus result?

`100/100 PASS`

with:

`5/5 conforming PASS`

`12/12 hostile FAIL as expected`

`unexpected acceptance = 0`

---

## SECTION I — Bridge & One-Sided Adoption

### I1. Do all systems need native SVR support?

No.

The bridge supports bounded one-sided adoption.

---

### I2. What origin classes are preserved?

The current bridge supports:

`NATIVE`

`DERIVED`

`WRAPPED`

---

### I3. What does `semantic_equivalence = NOT_ASSUMED` mean?

It means successful bridge conversion does not automatically claim that the source system's semantics are identical to native SVR semantics.

---

### I4. Does the bridge grant execution authority?

No.

The current bridge preserves:

`execution_authority = NONE`

---

### I5. What does the bridge produce?

It produces:

- an SVR verification bundle;
- a bridge receipt;
- source subject identity;
- generated bundle identity;
- generated validity receipt identity;
- bridge receipt identity;
- bridge result identity.

---

### I6. Can a bridge-generated bundle be independently verified?

Yes.

That is the intended path:

`source input -> bridge -> SVR bundle -> independent verifier`

---

### I7. What is the current bridge self-test result?

`28/28 PASS`

---

### I8. Has a bridge-generated bundle passed the independent verifier?

Yes.

The implementation validation path produced:

`61/61 PASS`

for a generated bundle.

---

### I9. What inputs does the current bridge refuse?

The current bounded bridge rejects conditions including:

- unknown origin class;
- semantic equivalence escalation;
- unsupported claim;
- malformed baseline;
- contradictory transition semantics;
- duplicate transition identifiers;
- impossible progression fields;
- relevant dependency outside the declared closure;
- accepted mutation while unresolved conflict remains active.

---

### I10. Does bridge conversion prove the source data is true?

No.

Bridge conversion preserves structure and provenance boundaries.

It does not establish factual truth or authenticity.

---

## SECTION J — Repository & Practical Use

### J1. Where is the main browser reference?

[demo/Structural_Validity_Receipt_Reference_Demo_v0_3_0.html](demo/Structural_Validity_Receipt_Reference_Demo_v0_3_0.html)

---

### J2. Where is the standalone browser verifier?

[verify/Structural_Validity_Receipt_Standalone_Verifier_v0_3_0.html](verify/Structural_Validity_Receipt_Standalone_Verifier_v0_3_0.html)

---

### J3. Where is the Python verifier?

[verify/Structural_Validity_Receipt_Verifier_v0_3_0.py](verify/Structural_Validity_Receipt_Verifier_v0_3_0.py)

---

### J4. Where is the bridge?

[bridge/Structural_Validity_Receipt_Bridge_v0_3_0.py](bridge/Structural_Validity_Receipt_Bridge_v0_3_0.py)

---

### J5. Where is the current validity profile?

[profiles/SVR_Supplier_Selection_Validity_Profile_v0_3_0.json](profiles/SVR_Supplier_Selection_Validity_Profile_v0_3_0.json)

---

### J6. Where are the reference examples?

[examples/](examples/)

The folder contains five conforming reference bundles and their manifest.

---

### J7. Where is the conformance corpus?

[corpus/](corpus/)

It contains the conforming vectors, hostile vectors, manifest, and guide.

---

### J8. Where is the verification evidence?

[evidence/](evidence/)

The folder records current verification results and assurance boundaries.

---

### J9. Where are the schemas?

[schemas/](schemas/)

The folder contains the current claim, dependency-state, transition, profile, receipt, and verification-bundle schemas.

---

### J10. Where should I start reading?

Recommended order:

1. [README](README.md)
2. [Quickstart](Quickstart.md)
3. [Core Architecture](docs/Structural_Validity_Receipt_Core_Architecture_v0_3_0.txt)
4. [Conformance Specification](docs/Structural_Validity_Receipt_Conformance_v0_3_0.txt)
5. [Audit and Verification Guide](docs/Structural_Validity_Receipt_Audit_and_Verification_Guide_v0_3_0.txt)
6. [FAQ](FAQ.md)

---

## SECTION K — Boundaries & Future Work

### K1. Is SVR production-certified?

No.

Production qualification is not claimed by default.

Any operational deployment requires appropriate domain-specific review, security assessment, policy review, and integration testing.

---

### K2. Does SVR establish factual truth?

No.

A structurally CURRENT result can still be based on false source data.

---

### K3. Does SVR establish source authenticity?

No.

Structural reconstruction alone does not establish source authenticity.

---

### K4. Does SVR provide legal validity?

No.

Legal validity is outside the current bounded claim.

---

### K5. Does SVR provide safety certification?

No.

Safety certification is outside the current bounded claim.

---

### K6. Does SVR provide execution authority?

No.

The current reference model declares:

`execution_authority = NONE`

---

### K7. Is `UNSUPPORTED` fully exercised by the current examples?

No.

`UNSUPPORTED` is a declared boundary state, but the current five conforming examples focus on:

`CURRENT`

`STALE`

`CONFLICT`

`INCOMPLETE`

---

### K8. Can future profiles use different validity invariants?

Yes.

Each future profile should declare and identify its own:

- claim;
- dependency closure;
- invariant;
- transition rules;
- result states;
- witness behavior;
- authority boundary.

---

### K9. Can future work combine structural validity with chronological expiry?

Yes.

The architecture can support explicit composition where both rule systems are declared.

The important distinction should remain visible:

`chronological expiry != structural validity`

---

### K10. What future areas may be explored?

Possible future directions include:

- additional validity profiles;
- broader dependency models;
- richer transition classes;
- profile portability;
- additional bridge mappings;
- larger hostile corpora;
- additional independent implementations;
- selective dependency disclosure;
- explicit composition with chronological expiry rules.

---

### K11. What is the strongest current bounded claim?

Within the declared v0.3.0 reference model, SVR demonstrates that chronological age, global accepted structural progression, claim-specific structural age, and claim-specific structural validity can be represented and verified as distinct concepts.

The current implementation further demonstrates that:

- elapsed time can increase without structural aging;
- global structural progression can increase without claim-specific structural aging;
- structural age can increase while validity remains CURRENT;
- relevant accepted change can make a result STALE;
- conflicting evidence can produce CONFLICT without forced progression;
- missing required dependency state can produce INCOMPLETE;
- independent verifier paths can reject inconsistent bundles;
- hostile vectors can exercise the declared verification boundary;
- bridge adoption can preserve source origin without assuming semantic equivalence.

---

## ⭐ Final Summary

Structural Validity Receipt asks:

`how much relevant accepted structure changed?`

and:

`does the established result still survive it?`

Its core distinction is:

`chronological age != structural age`

Its relevance law is:

`global change != result-relevant change`

Its validity law is:

`relevant change != automatic invalidation`

Its conflict law is:

`conflicting evidence -> do not silently force one current state`

Its absence law is:

`missing required dependency -> INCOMPLETE`

Its verification principle is:

`producer assertion != verification authority`

Its authority boundary is:

`structural validity != execution authority`

Its adoption principle is:

`Adopt on one side. Verify on the other. Integrate only when useful.`

**This is Structural Validity Receipt.**
