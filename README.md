# ⏳ **Structural Validity Receipt**

## **Structural Age and Deterministic Validity Resolution for Established Results**

### **Track relevant change. Re-evaluate the result. Preserve what still holds. Verify independently.**

![Structural Validity Receipt](https://img.shields.io/badge/Structural%20Validity%20Receipt-Result--Scoped%20Structural%20Validity-black)
![Version](https://img.shields.io/badge/Version-v0.3.0-blue)
![Browser Audit](https://img.shields.io/badge/Browser%20Audit-156%2F156%20PASS-green)
![Python Verifier](https://img.shields.io/badge/Python%20Self--Test-22%2F22%20PASS-green)
![Corpus](https://img.shields.io/badge/Corpus-100%2F100%20PASS-green)
![Hostile Vectors](https://img.shields.io/badge/Hostile%20Vectors-12%2F12%20Rejected-green)
![Standalone Verifier](https://img.shields.io/badge/Standalone%20Corpus-100%2F100%20PASS-green)
![Bridge](https://img.shields.io/badge/Bridge%20Self--Test-28%2F28%20PASS-green)
![Deterministic](https://img.shields.io/badge/Core%20Model-Deterministic-purple)
![Shunyaya](https://img.shields.io/badge/Part%20of-Shunyaya%20Framework-gold)

[![Structural Validity Receipt Verify](https://github.com/OMPSHUNYAYA/Structural-Validity-Receipt/actions/workflows/svr-verify.yml/badge.svg?branch=main)](https://github.com/OMPSHUNYAYA/Structural-Validity-Receipt/actions/workflows/svr-verify.yml)

🌐 **[Open Live Demo](https://ompshunyaya.github.io/Structural-Validity-Receipt/demo/Structural_Validity_Receipt_Reference_Demo_v0_3_0.html)**

---

### **A result should not become stale merely because time passed.**

Structural Validity Receipt (SVR) is a bounded structural architecture for determining whether an established result still survives the changes that actually matter to it.

It separates four questions that are often mixed together:

`how much chronological time passed?`

`how much accepted structure changed globally?`

`how much result-relevant accepted structure changed?`

`does the established result still hold?`

The central distinction is:

### **Structural age tells how much relevant accepted change occurred. Structural validity tells whether the established result survived that change.**

This allows a result to be:

`30 days old + zero relevant structural change -> potentially CURRENT`

and another result to be:

`5 seconds old + one material dependency change -> potentially STALE`

It also allows:

`structural age > 0 + validity = CURRENT`

because relevant change does not automatically mean invalidation.

The current v0.3.0 reference model combines:

`established result`

`+ declared result-affecting dependency closure`

`+ baseline dependency state`

`+ declared structural transition lineage, including accepted changes and conflict evidence`

`+ identified validity profile`

`+ structural age`

`+ deterministic result-survival re-evaluation`

`+ explicit conflict and incomplete states`

`+ receipts, witnesses, and independent verification`

Structural Validity Receipt is developed within the **Shunyaya Framework**.

Its practical adoption principle is:

### **Adopt on one side. Verify on the other. Integrate only when useful.**

---

# 🏗️ **Structural Validity Receipt Architecture at a Glance**

[![Structural Validity Receipt Architecture](docs/Structural-Validity-Receipt-Architecture-Diagram.png)](docs/Structural-Validity-Receipt-Architecture-Diagram.png)

A visual overview of the SVR model, from a claim and baseline state through declared dependency structure and relevant transition evidence to claim-specific structural age, validity re-resolution, bridge-based adoption, and separate verification paths.

---

# 🚀 **Try It in 60 Seconds**

1. Open the [Structural Validity Receipt Reference Demo](demo/Structural_Validity_Receipt_Reference_Demo_v0_3_0.html) in a current browser.
2. Observe the baseline result:

   `Supplier B is the lowest-cost eligible supplier.`

3. Apply an unrelated accepted change and observe:

   `Global STIME increases`

   while:

   `Structural Age remains 0`

4. Lower Supplier B's price from `100` to `90` and observe:

   `Structural Age becomes 1`

   while:

   `Validity remains CURRENT`

5. Reset the demonstration, raise Supplier B's price from `100` to `150`, and observe:

   `Structural Age becomes 1`

   and:

   `Validity becomes STALE`

6. Open the browser developer console and run:

```javascript
await SVR_AUDIT.runAll()
```

Expected current result:

```text
156/156 PASS
```

The current full audit includes:

`37/37 permanent regression checks`

and:

`27/27 feature coverage checks`

The browser audit is a reference implementation audit.

It is not third-party verification.

---

# 🌉 **Start Without Full Integration**

Structural Validity Receipt does not require every system that produced or consumed the original result to adopt SVR at the same time.

## **I received an SVR verification bundle**

Open the [Standalone Browser Verifier](verify/Structural_Validity_Receipt_Standalone_Verifier_v0_3_0.html).

Load the bundle and verify it locally.

`receive bundle -> load locally -> reconstruct -> PASS or FAIL`

No producer connection, shared database, or account is required for the demonstrated local verification path.

## **I already have an existing structured result**

Use the [SVR Bridge](bridge/Structural_Validity_Receipt_Bridge_v0_3_0.py).

The bridge preserves source origin as:

`NATIVE`

`DERIVED`

or:

`WRAPPED`

and explicitly keeps:

`semantic_equivalence = NOT_ASSUMED`

The bridge does not silently claim that an imported source is semantically identical to a native SVR structure.

## **I control the producing system**

SVR can be added as a sidecar around an existing result lifecycle:

`existing result system -> SVR sidecar -> validity bundle -> independent verifier`

The original application or workflow may remain unchanged.

---

# 🧠 **The Problem: Chronological Age Is Not Structural Age**

Many systems naturally ask:

`how old is this result?`

That can be useful.

But elapsed time alone does not tell us whether the structure that supported the result actually changed.

Consider an established supplier-selection result:

`Supplier B is the lowest-cost eligible supplier.`

After establishment:

- 30 days may pass with no relevant dependency change;
- thousands of unrelated records may change elsewhere;
- the same Supplier B price may be replayed as an exact duplicate;
- Supplier B's price may change while still remaining the lowest;
- another supplier may become cheaper;
- required eligibility information may disappear;
- incompatible current price evidence may appear.

These are structurally different situations.

SVR therefore separates:

`time passing != relevant structure changing`

`global change != result-relevant change`

`relevant change != automatic invalidation`

---

# 🧩 **The Core Structural Model**

The current conceptual object is:

`SVR = (C, D, B, T, P, V)`

where:

`C = established claim or result`

`D = declared result-affecting dependency closure`

`B = baseline dependency state`

`T = declared structural transition evidence since establishment`

`P = identified validity profile`

`V = schemas, rules, identities, receipts, witnesses, and verification material`

The bounded resolver separates:

`what declared relevant transition evidence applies?`

`how much accepted result-relevant change occurred?`

and:

`does the established result still satisfy its declared validity invariant?`

---

# 🎯 **The Current Reference Question**

The current v0.3.0 reference result is:

### **Supplier B is the lowest-cost eligible supplier.**

The declared dependency closure contains exactly:

`supplier_A.price`

`supplier_A.eligibility`

`supplier_B.price`

`supplier_B.eligibility`

`supplier_C.price`

`supplier_C.eligibility`

The baseline is:

| Supplier | Price | Eligible |
|---|---:|---|
| Supplier A | 120 | true |
| Supplier B | 100 | true |
| Supplier C | 130 | true |

The current validity invariant is:

`Supplier B remains CURRENT iff Supplier B is eligible and no other eligible supplier has a strictly lower current price.`

The reference tie policy preserves CURRENT when another eligible supplier has the same price but not a lower one.

---

# ⏱️ **Four Different Dimensions**

SVR keeps the following concepts separate.

## **Chronological Age**

How much physical time has passed since establishment.

## **Global STIME**

How much accepted structural progression occurred globally within the bounded reference context.

## **Structural Age**

How many accepted result-relevant structural transitions occurred since establishment.

## **Structural Validity**

Whether the established result still satisfies its declared validity invariant against the current admissible dependency state.

This allows:

`global STIME > baseline STIME`

while:

`structural age = 0`

and also:

`structural age > 0`

while:

`validity = CURRENT`

---

# 🔄 **Relevant Change Can Preserve the Result**

One of the defining SVR cases is:

`Supplier B price: 100 -> 90`

This is a relevant accepted dependency change.

Therefore:

`Global STIME +1`

`Structural Age +1`

But Supplier B remains the lowest-cost eligible supplier.

Therefore:

`Validity = CURRENT`

The architecture does not map every relevant change directly to STALE.

It re-evaluates the result.

The governing relation is:

`accepted relevant change -> structural age may increase`

but:

`structural age increase != automatic invalidation`

---

# 🛑 **Relevant Change Can Make the Result Stale**

Consider instead:

`Supplier B price: 100 -> 150`

Supplier A remains eligible at `120`.

The result-affecting structure changed.

Structural age increases.

The established result no longer satisfies the declared validity invariant.

Therefore:

`Validity = STALE`

SVR does not define staleness as:

`too many minutes passed`

It defines the bounded structural condition as:

`the established result no longer survives the current admissible dependency state`

---

# ⚠️ **Conflict and Incompleteness Stay Visible**

SVR does not silently force a convenient answer when the current dependency structure cannot support one.

The current result states are:

`CURRENT`

`STALE`

`INCOMPLETE`

`CONFLICT`

`UNSUPPORTED`

The current precedence is:

`unresolved conflict -> CONFLICT`

`else missing required dependency -> INCOMPLETE`

`else invariant holds -> CURRENT`

`else -> STALE`

For incompatible evidence:

`conflicting -> do not silently choose one`

For missing required structure:

`missing -> do not silently infer it`

---

# ♻️ **Duplicates Do Not Age the Result**

An exact duplicate is not new accepted structure.

Under the current reference model:

`duplicate -> no global STIME advance`

`duplicate -> no structural age advance`

`duplicate -> no current dependency mutation`

Repeated replay of the same accepted value therefore cannot make the result structurally older.

---

# 🌍 **Unrelated Change Is Not Result Aging**

A structurally accepted change outside the declared result-affecting dependency closure may advance global structural progression.

It does not advance the claim-specific structural age.

For example:

`employee.phone changes`

may produce:

`Global STIME +1`

while:

`Structural Age +0`

because the employee phone field is outside the supplier-selection dependency closure.

The architecture therefore preserves:

`world changed`

without assuming:

`this result aged`

---

# 🧾 **A Validity Receipt Records the Bounded Result**

The current receipt carries the bounded result together with the structure needed to identify what was evaluated.

The current receipt records fields including:

- claim;
- validity profile;
- baseline dependency state identity;
- current dependency state identity;
- structural age;
- validity state;
- witness;
- validity result identity;
- global STIME progression;
- chronological age;
- accepted result-relevant transition count;
- unrelated accepted change count;
- duplicate count;
- conflict state where applicable;
- accepted change-set identity;
- receipt identity.

The receipt does not become verification authority merely because it says PASS or CURRENT.

Independent verification reconstructs the result.

---

# 🔍 **Independent Reconstruction Instead of Producer Assertion**

The [Independent Python Verifier](verify/Structural_Validity_Receipt_Verifier_v0_3_0.py) and the [Standalone Browser Verifier](verify/Structural_Validity_Receipt_Standalone_Verifier_v0_3_0.html) reconstruct the bounded result rather than trusting a producer assertion.

The verification path checks:

- supported claim;
- governing validity profile;
- baseline structure;
- transition semantics;
- global structural progression;
- structural age;
- reconstructed current dependency state;
- conflict state;
- validity result;
- witness;
- receipt consistency;
- bundle consistency.

The governing principle is:

`producer assertion != verification authority`

---

# 📦 **Reference Examples**

The current reference example set contains five conforming verification bundles.

| Example | Expected validity | Structural age |
|---|---|---:|
| [CURRENT at baseline](examples/SVR_Example_01_Current_Baseline_v0_3_0.json) | `CURRENT` | 0 |
| [CURRENT after relevant change](examples/SVR_Example_02_Current_After_Relevant_Change_v0_3_0.json) | `CURRENT` | 1 |
| [STALE after invalidating change](examples/SVR_Example_03_Stale_After_Invalidating_Change_v0_3_0.json) | `STALE` | 1 |
| [CONFLICT](examples/SVR_Example_04_Conflict_v0_3_0.json) | `CONFLICT` | 0 |
| [INCOMPLETE](examples/SVR_Example_05_Incomplete_v0_3_0.json) | `INCOMPLETE` | 1 |

The second case demonstrates the defining relation:

`relevant accepted change occurred`

while:

`the established result remained CURRENT`

---

# 🧪 **Conformance and Hostile Verification**

The current conformance corpus contains:

`5 conforming vectors`

`12 hostile vectors`

`17 total vectors`

The expected verifier boundary is:

`conforming -> PASS`

`hostile -> FAIL`

`unexpected hostile acceptance -> 0`

The current hostile vectors exercise:

- claim tampering;
- validity-profile tampering;
- baseline-state tampering;
- current-state tampering;
- structural-age mismatch;
- validity-state mismatch;
- receipt identity tampering;
- bundle identity tampering;
- transition-classification contradiction;
- duplicate-driven progression;
- conflict forced as accepted progression;
- incomplete structure forced to CURRENT.

Both the Python verifier and standalone browser verifier have demonstrated:

`100/100 PASS`

with:

`5/5 conforming PASS`

`12/12 hostile FAIL as expected`

`unexpected acceptance = 0`

---

# 🌉 **Bridge from Existing Systems**

The current [SVR Bridge](bridge/Structural_Validity_Receipt_Bridge_v0_3_0.py) supports bounded one-sided adoption.

It preserves:

`origin_class = NATIVE | DERIVED | WRAPPED`

and:

`semantic_equivalence = NOT_ASSUMED`

The bridge produces:

- an SVR verification bundle;
- a bridge receipt;
- source provenance identity;
- generated validity result material;
- independently verifiable output.

The bridge does not silently grant:

- factual truth;
- approval;
- legal validity;
- safety certification;
- execution authority.

The current bridge self-test reports:

`28/28 PASS`

A bridge-generated bundle has also passed the independent Python verification path in implementation validation.

---

# ⚖️ **Structural Validity Is Not Universal Authority**

SVR separates:

`structural validity`

from:

`factual truth`

`authenticity`

`approval`

`legal validity`

`safety certification`

`execution authority`

The current reference model declares:

`execution_authority = NONE`

A CURRENT result means only:

> The established result still satisfies the declared validity invariant against the current admissible dependency state under the identified profile and bounded context.

It does not mean the source data is necessarily true, authentic, approved, legally effective, or safe to execute.

---

# 🕰️ **Chronological Rules Can Still Exist**

SVR does not claim that elapsed time is irrelevant.

A domain may independently require:

- expiry windows;
- legal deadlines;
- recertification intervals;
- maximum age policies;
- safety refresh periods.

Those are legitimate rules when explicitly declared.

The architectural distinction is:

`chronological expiry rule`

and:

`structural validity rule`

should not be silently treated as the same question.

---

# 📊 **Where SVR Fits Among Existing Mechanism Classes**

Clocks, logical ordering systems, event logs, resource versions, caches, authorization systems, provenance mechanisms, and dynamic decision systems already solve important problems.

SVR does not claim to invent those mechanisms.

Its bounded differentiation lies in the combination:

`accepted structural progression`

`+ result-specific declared dependency closure`

`+ claim-specific structural age`

`+ result-survival re-evaluation`

`+ explicit conflict and incomplete states`

`+ receipts and witnesses`

`+ portable independent verification`

The following table describes architectural emphasis rather than universal behavior of every implementation in each category.

| Property | Chronological age | Global version or event progression | Dependency-aware invalidation | Structural Validity Receipt |
|---|---|---|---|---|
| Measures elapsed physical time | Yes | No | Not necessarily | Separately represented |
| Tracks global accepted change | No | Often | Sometimes | Yes |
| Tracks result-specific relevant change | No | Not inherently | Often partially | Yes |
| Relevant change can preserve CURRENT | Not applicable | Not a core question | Varies | Explicitly yes |
| Explicit structural age | No | Global progression only | Varies | Yes |
| Explicit `CONFLICT` | Not core | Not core | Varies | Yes |
| Explicit `INCOMPLETE` | Not core | Not core | Varies | Yes |
| Result-survival re-evaluation | No | Not inherently | Often domain-specific | Core behavior |
| Portable bounded receipt | No | Not inherently | Varies | Yes |
| Independent reconstruction path | No | Varies | Varies | Demonstrated |

The central distinction is:

`chronological system asks: how much time passed?`

`global progression system asks: how much accepted structure advanced?`

`SVR asks: how much result-relevant accepted structure changed, and does the established result still survive it?`

---

# ✅ **Current Reference Status: SVR v0.3.0**

| Check | Result |
|---|---:|
| Browser reference audit | **156/156 PASS** |
| Browser permanent regressions | **37/37 PASS** |
| Browser feature coverage | **27/27 PASS** |
| Python verifier self-test | **22/22 PASS** |
| Python corpus verification | **100/100 PASS** |
| Python conforming vectors | **5/5 PASS** |
| Python hostile vectors | **12/12 FAIL as expected** |
| Python unexpected acceptance | **0** |
| Standalone verifier self-test | **14/14 PASS** |
| Standalone reference bundle | **76/76 PASS** |
| Standalone corpus verification | **100/100 PASS** |
| Standalone unexpected acceptance | **0** |
| Bridge self-test | **28/28 PASS** |
| Bridge-generated bundle independent verification | **61/61 PASS** |
| Third-party verification | **Not claimed** |
| Execution authority | **NONE** |

The current evidence establishes bounded reproducible behavior under the declared v0.3.0 reference model.

It does not establish universal validity semantics or third-party certification.

---

# 🧪 **Browser Full-Audit Groups**

| Group | Result |
|---|---:|
| Core | **15/15 PASS** |
| Time and Relevance | **20/20 PASS** |
| Validity States | **23/23 PASS** |
| Identity | **34/34 PASS** |
| Regressions | **37/37 PASS** |
| Feature Coverage | **27/27 PASS** |

The browser result is a reference implementation audit.

The independent verifier paths provide separate reconstruction surfaces.

None is presented as third-party certification.

---

# 🧪 **Verify It Yourself**

## **Browser Reference Audit**

Open the [Reference Demo](demo/Structural_Validity_Receipt_Reference_Demo_v0_3_0.html) and run:

```javascript
await SVR_AUDIT.runAll()
```

Expected current result:

`156/156 PASS`

Inspect the active state with:

```javascript
SVR_AUDIT.inspect()
```

Read the latest full audit with:

```javascript
SVR_AUDIT.last()
```

## **Independent Python Verifier**

Run:

```bat
python verify\Structural_Validity_Receipt_Verifier_v0_3_0.py --self-test
```

Expected:

`22/22 PASS`

Verify the defining result-preserving example:

```bat
python verify\Structural_Validity_Receipt_Verifier_v0_3_0.py --bundle examples\SVR_Example_02_Current_After_Relevant_Change_v0_3_0.json
```

Verify all reference examples:

```bat
python verify\Structural_Validity_Receipt_Verifier_v0_3_0.py --examples-dir examples
```

Verify the complete conformance corpus:

```bat
python verify\Structural_Validity_Receipt_Verifier_v0_3_0.py --corpus corpus
```

Expected principal result:

```text
Corpus checks: 100/100 PASS
Conforming: 5/5 PASS
Hostile: 12/12 FAIL as expected
Unexpected acceptance: 0
```

## **Standalone Browser Verification**

Open the [Standalone Browser Verifier](verify/Structural_Validity_Receipt_Standalone_Verifier_v0_3_0.html).

Load a supported verification bundle.

For the defining result-preserving example, the current recorded result is:

`76/76 PASS`

with:

`Validity State = CURRENT`

`Structural Age = 1`

To verify the complete corpus:

1. Select **Choose Corpus Folder**.
2. Load the entire `corpus` folder.
3. Select **Verify Loaded Corpus**.

Expected:

`100/100 PASS`

`5/5 conforming PASS`

`12/12 hostile FAIL as expected`

`unexpected acceptance = 0`

## **Bridge Self-Test**

Run:

```bat
python bridge\Structural_Validity_Receipt_Bridge_v0_3_0.py --self-test
```

Expected:

`28/28 PASS`

To generate a verification bundle from a supported bridge input:

```bat
python bridge\Structural_Validity_Receipt_Bridge_v0_3_0.py --input source.json --bundle-out generated_bundle.json
```

Then independently verify it:

```bat
python verify\Structural_Validity_Receipt_Verifier_v0_3_0.py --bundle generated_bundle.json
```

---

# 🧯 **Permanent Regression Discipline**

The current browser reference implementation carries:

`37 permanent regression checks`

The governing development law is:

`bug found -> fix implemented -> permanent regression test added -> full audit must pass`

The current regression boundary includes protection for:

- chronological time separation;
- unrelated-change isolation;
- duplicate immunity;
- relevant result-preserving change;
- relevant result-invalidating change;
- conflict handling;
- incomplete-state handling;
- structural age progression;
- deterministic identities;
- receipt consistency;
- state reset behavior;
- visible feature coverage.

The objective is:

`discover each deterministic bug once`

---

# 🏗️ **Position in the Shunyaya Ecosystem**

Structural Validity Receipt is developed within the **Shunyaya Framework**.

Its structural relation is:

`claim + baseline state + validity profile + declared relevant transition evidence -> validity re-resolution -> receipt -> separate verification`

Its ecosystem-level dependency row is:

| Domain | Dependency reduced from sole authority | Structural basis |
|---|---|---|
| Result validity over change | Elapsed time, global version movement, or repeated full re-interpretation as the sole basis for deciding whether an established result still holds | Declared result-affecting dependencies + baseline state + validity profile + declared relevant transition evidence + claim-specific structural age + deterministic validity re-resolution |

The project-level dependency statement is:

> **Structural Validity Receipt explores whether elapsed time and global change can cease to remain the sole authority over whether an established result is still current, by resolving validity from its declared dependency structure, baseline state, validity profile, and relevant transition evidence.**

Chronological systems may remain.

Event systems may remain.

Existing applications may remain.

The authority model changes.

---

# 📚 **Documentation and Key Files**

- [Quickstart](Quickstart.md)
- [FAQ](FAQ.md)
- [VERIFY](VERIFY.md)
- [Architecture Diagram](docs/Structural-Validity-Receipt-Architecture-Diagram.png)
- [Core Architecture](docs/Structural_Validity_Receipt_Core_Architecture_v0_3_0.txt)
- [Conformance Specification](docs/Structural_Validity_Receipt_Conformance_v0_3_0.txt)
- [Audit and Verification Guide](docs/Structural_Validity_Receipt_Audit_and_Verification_Guide_v0_3_0.txt)
- [Verification Evidence Summary](evidence/SVR_Verification_Summary_v0_3_0.txt)
- [Reference Demo](demo/Structural_Validity_Receipt_Reference_Demo_v0_3_0.html)
- [Independent Python Verifier](verify/Structural_Validity_Receipt_Verifier_v0_3_0.py)
- [Standalone Browser Verifier](verify/Structural_Validity_Receipt_Standalone_Verifier_v0_3_0.html)
- [Bridge](bridge/Structural_Validity_Receipt_Bridge_v0_3_0.py)
- [Supplier Selection Validity Profile](profiles/SVR_Supplier_Selection_Validity_Profile_v0_3_0.json)
- [Validity Profile Manifest](profiles/SVR_Validity_Profile_Manifest_v0_3_0.json)

---

# 📚 **Technical Specifications**

## **Validity Profile**

[SVR Supplier Selection Validity Profile](profiles/SVR_Supplier_Selection_Validity_Profile_v0_3_0.json)

Defines the current bounded:

- established result;
- required dependency closure;
- validity invariant;
- tie policy;
- transition treatment;
- result states;
- witnesses;
- authority boundary;
- limitations.

## **Validity Profile Manifest**

[SVR Validity Profile Manifest](profiles/SVR_Validity_Profile_Manifest_v0_3_0.json)

Publishes the current identified validity-profile set for the bounded reference implementation.

## **Core Architecture**

[Structural Validity Receipt Core Architecture v0.3.0](docs/Structural_Validity_Receipt_Core_Architecture_v0_3_0.txt)

Defines:

- chronological time versus structural progression;
- global STIME versus claim-specific structural age;
- result-affecting dependency closure;
- transition classes;
- validity resolution;
- receipts and witnesses;
- identity separation;
- verification bundles;
- conformance corpus;
- bridge-based adoption;
- authority boundaries.

## **Conformance Specification**

[Structural Validity Receipt Conformance v0.3.0](docs/Structural_Validity_Receipt_Conformance_v0_3_0.txt)

Defines:

- required states;
- transition semantics;
- structural-age rules;
- reconstruction requirements;
- verifier behavior;
- corpus expectations;
- bridge conformance;
- claim boundaries.

## **Audit and Verification Guide**

[Structural Validity Receipt Audit and Verification Guide v0.3.0](docs/Structural_Validity_Receipt_Audit_and_Verification_Guide_v0_3_0.txt)

Defines the current commands and expected outcomes for:

- browser audit;
- Python verification;
- reference examples;
- corpus verification;
- standalone browser verification;
- bridge verification.

## **Schemas**

The current machine-readable schema files are:

- [Claim Schema](schemas/SVR_Claim_Schema_v0_3_0.json)
- [Dependency State Schema](schemas/SVR_Dependency_State_Schema_v0_3_0.json)
- [Transition Schema](schemas/SVR_Transition_Schema_v0_3_0.json)
- [Validity Profile Schema](schemas/SVR_Validity_Profile_Schema_v0_3_0.json)
- [Validity Profile Manifest Schema](schemas/SVR_Validity_Profile_Manifest_Schema_v0_3_0.json)
- [Validity Receipt Schema](schemas/SVR_Validity_Receipt_Schema_v0_3_0.json)
- [Verification Bundle Schema](schemas/SVR_Verification_Bundle_Schema_v0_3_0.json)

---

# 🔬 **Future Direction**

The current v0.3.0 implementation is intentionally bounded.

Future development may explore:

- additional validity profiles;
- broader dependency models;
- richer transition classes;
- profile portability;
- bridge mappings for additional source structures;
- larger conformance and hostile corpora;
- additional independent implementations;
- selective dependency disclosure;
- composition with explicit chronological expiry rules;
- closure assurance and bounded missing-dependency challenge mechanisms.

Any expansion should preserve the central law:

`structural age != structural validity`

and:

`relevant change != automatic invalidation`

---

# ⚖️ **Claim Boundary**

Structural Validity Receipt v0.3.0 is a bounded reference architecture and implementation.

The current project demonstrates:

- separate chronological age;
- separate global accepted structural progression;
- result-specific declared dependency closure;
- claim-specific structural age;
- deterministic result-survival re-evaluation;
- `CURRENT` after relevant accepted change;
- `STALE` after result-invalidating accepted change;
- explicit `CONFLICT`;
- explicit `INCOMPLETE`;
- `UNSUPPORTED` as a declared boundary state;
- duplicate immunity;
- unrelated-change isolation;
- deterministic receipt construction;
- independently reconstructable verification bundles;
- five conforming reference examples;
- a 17-vector conformance corpus;
- hostile-vector rejection;
- separate Python verification;
- separate standalone browser verification;
- one-sided bridge adoption;
- `NATIVE`, `DERIVED`, and `WRAPPED` source-origin preservation;
- `semantic_equivalence = NOT_ASSUMED`;
- explicit `execution_authority = NONE`.

The project does not currently claim:

- universal validity semantics;
- universal freshness semantics;
- universal supplier-selection semantics;
- factual truth of source data;
- source authenticity from structural reconstruction alone;
- legal validity;
- regulatory approval;
- safety certification;
- operational execution authority;
- universal interoperability;
- third-party certification;
- that the current corpus proves absence of all defects;
- that every future domain can use the current supplier-selection profile unchanged.

SVR resolves validity relative to the declared dependency closure. It does not independently prove that the declared closure contains every real-world dependency of the result. An omitted dependency may therefore remain outside the current validity-resolution boundary.

The current trust principle is:

`do not claim more than the reconstructed bounded structure can support`

---

# 🧪 **How to Challenge Structural Validity Receipt**

Useful falsification targets include:

- elapsed time changing structural age without a structural transition;
- unrelated accepted change increasing claim-specific structural age;
- exact duplicate replay advancing global STIME;
- exact duplicate replay increasing structural age;
- every relevant change being forced to STALE;
- a result-preserving relevant change failing to remain CURRENT;
- a result-invalidating change remaining CURRENT;
- conflicting evidence being silently collapsed into one current value;
- missing required dependency state resolving as though it were present;
- current dependency state disagreeing with transition reconstruction while verification still passes;
- structural age disagreeing with accepted relevant transition count while verification still passes;
- a tampered claim, profile, receipt, or bundle being accepted;
- a hostile corpus vector being unexpectedly accepted;
- a WRAPPED or DERIVED source being silently represented as NATIVE;
- bridge output claiming semantic equivalence that was not established;
- successful verification being represented as factual truth or execution authority.

A reproducible counterexample is more useful than a broad claim.

---

# 🧩 **Current Development Discipline**

The project follows:

`bug found -> fix implemented -> permanent regression test added -> full audit must pass`

Validity semantics, profile identity, result identity, receipt identity, verification behavior, corpus expectations, and repository file integrity are treated as separate concerns.

The intended assurance relation is:

`implemented behavior + declared profile boundary + reproducible verification evidence -> bounded demonstrated claim`

not:

`one successful demonstration -> universal proof`

Exact-byte integrity for the frozen technical surface is represented through the root `SHA256SUMS.txt`. Its folder-based scope is defined in `VERIFY.md`.

---

# 📜 **License**

See: [LICENSE](LICENSE)

The Structural Validity Receipt reference implementation and associated verification artifacts are free to use, copy, modify, test, study, and redistribute without a license fee, subject to the license terms stated in the repository.

Documentation, architecture materials, specifications, diagrams, and explanatory content are subject to the separate terms stated in the LICENSE.

This repository does not claim recognition as a formal technical standard, security certification, production qualification, or third-party verification.

---

# **Final Principle**

### **Structural age tells how much relevant accepted change occurred. Structural validity tells whether the established result survived that change.**

For adoption:

### **Adopt on one side. Verify on the other. Integrate only when useful.**
