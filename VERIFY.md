# Structural Validity Receipt — Verification

Structural Validity Receipt (SVR) provides multiple verification paths so that the bounded reference implementation, conformance corpus, bridge behavior, and published technical artifacts can be checked without relying on the producer interface as the sole verification path.

This guide assumes commands are run from the repository root.

## Verification Boundary

SVR separates validity resolution from execution authority.

`execution_authority = NONE`

Verification establishes whether the supplied SVR structures, identities, rules, and expected outcomes reconstruct consistently within the declared profiles and implementation boundary.

Verification does not establish the truth of the underlying real-world claim.

`integrity != underlying correctness`

Third-party verification status:

`NOT_CLAIMED`

## 1. Python Verifier Self-Test

Run:

```text
python verify\Structural_Validity_Receipt_Verifier_v0_3_0.py --self-test
```

On Linux or macOS:

```text
python3 verify/Structural_Validity_Receipt_Verifier_v0_3_0.py --self-test
```

Expected result:

```text
22/22 PASS
```

## 2. Conformance Corpus Verification

Run:

```text
python verify\Structural_Validity_Receipt_Verifier_v0_3_0.py --corpus corpus
```

On Linux or macOS:

```text
python3 verify/Structural_Validity_Receipt_Verifier_v0_3_0.py --corpus corpus
```

Expected summary:

```text
Corpus checks: 100/100 PASS
Conforming: 5/5 PASS
Hostile: 12/12 FAIL as expected
Unexpected acceptance: 0
```

The conforming corpus contains supported bundles expected to verify successfully.

The hostile corpus contains intentionally altered or contradictory bundles expected to fail verification.

A hostile bundle failing verification is the expected result.

## 3. Bridge Self-Test

Run:

```text
python bridge\Structural_Validity_Receipt_Bridge_v0_3_0.py --self-test
```

On Linux or macOS:

```text
python3 bridge/Structural_Validity_Receipt_Bridge_v0_3_0.py --self-test
```

Expected result:

```text
28/28 PASS
```

The bridge provides a bounded adoption path for wrapping supported existing JSON structures into SVR-compatible verification material.

## 4. Standalone Browser Verifier

Open:

```text
verify/Structural_Validity_Receipt_Standalone_Verifier_v0_3_0.html
```

The standalone verifier provides a local browser verification path without requiring a server.

The published verification surface reports:

```text
14/14 PASS
```

## 5. Reference Demo Audit

Open:

```text
demo/Structural_Validity_Receipt_Reference_Demo_v0_3_0.html
```

Run the built-in audit from the browser interface or developer console as documented by the reference demo.

The published audit surface reports:

```text
156/156 PASS
```

## 6. Reference Examples

The reference examples are located in:

```text
examples/
```

The current reference examples demonstrate these validity states:

```text
CURRENT
STALE
INCOMPLETE
CONFLICT
```

The current example set contains five reference cases, including baseline, relevant-change, invalidating-change, conflict, and incomplete scenarios.

## 7. Verification Profiles and Schemas

Machine-readable validity profiles are located in:

```text
profiles/
```

Machine-readable schemas are located in:

```text
schemas/
```

These artifacts define the supported structures and validation boundaries used by the current reference implementation.

The published schemas use local sibling references such as:

`"$ref": "SVR_Claim_Schema_v0_3_0.json"`

When validating with an external JSON Schema implementation, resolve these references against the local `schemas/` directory or preload the sibling schemas into the validator's local registry. Network retrieval is not required for the published local schema set.

## 8. SHA-256 Integrity Verification

The root `SHA256SUMS.txt` records exact-byte SHA-256 hashes for the frozen technical surface.

The checksum scope is folder-based and covers every file inside:

```text
bridge/
corpus/
demo/
evidence/
examples/
profiles/
schemas/
verify/
```

Root-level repository documents and the `docs/` folder are outside this checksum scope.

This boundary is intentional. The checksum set covers the executable, machine-readable, evidence, conformance, schema, and verification surfaces that form the frozen technical surface. Root-level navigation and explanatory material, together with the `docs/` folder, remain outside the exact-byte freeze so those materials can evolve independently without changing the recorded technical-artifact checksums. Their exclusion means their exact bytes are not covered by `SHA256SUMS.txt`.

To verify the recorded hashes on Windows PowerShell, run from the repository root:

```text
powershell -NoProfile -Command "$ok=$true; Get-Content .\SHA256SUMS.txt | ForEach-Object { $line=$_; if($line -match '^([0-9a-fA-F]{64})  (.+)$'){ $expected=$Matches[1].ToLower(); $rel=$Matches[2]; $path=$rel.Replace('/','\'); if(-not (Test-Path -LiteralPath $path)){ Write-Host ('MISSING  '+$rel); $ok=$false } else { $actual=(Get-FileHash -Algorithm SHA256 -LiteralPath $path).Hash.ToLower(); if($actual -ne $expected){ Write-Host ('MISMATCH  '+$rel); $ok=$false } } } else { Write-Host ('BAD LINE  '+$line); $ok=$false } }; if($ok){ Write-Host 'SHA256SUMS verification: PASS' } else { Write-Host 'SHA256SUMS verification: FAIL'; exit 1 }"
```

Expected final result:

```text
SHA256SUMS verification: PASS
```

On systems with `sha256sum`, the same checksum file can be checked with:

```text
sha256sum -c SHA256SUMS.txt
```

## 9. Verification Interpretation

A successful verification means that the tested artifact reconstructs consistently under the declared SVR rules, identities, profiles, and bounded implementation contract.

It does not mean that:

- the underlying real-world claim is automatically correct;
- the source evidence is authentic merely because its structure is internally consistent;
- SVR grants execution, approval, payment, legal, operational, or domain authority;
- every possible validity model or domain is supported.

SVR keeps these boundaries explicit.

`same claim + same baseline state + same validity profile + same declared relevant transition evidence -> same validity state`

Structural age is separately defined as:

`structural_age = count(accepted result-relevant transitions since baseline)`

A conflicting or otherwise non-accepted transition may affect validity without increasing structural age.

## 10. Recommended Verification Sequence

Run the verification paths in this order:

```text
1. Python verifier self-test
2. Conformance corpus verification
3. Bridge self-test
4. Standalone browser verifier
5. Reference demo audit
6. SHA256SUMS verification
```

The repository is considered internally consistent within the declared reference boundary when the applicable verification paths pass and the recorded technical-surface hashes match.
