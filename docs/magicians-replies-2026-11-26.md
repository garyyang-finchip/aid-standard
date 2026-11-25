# ERC-8434 — revision 2.11: numbered references restored (2026-11-26)

No forum post. ERC-8419 (Know-Your-Agent Framework), ERC-8338 (Token-Bound Executable Skills) and ERC-8414 (Token-Bound Task Tenders) are merged on ethereum/ERCs master, which removes the reason the filing copy differed from the source text.

## What changed

| Where | Change |
|---|---|
| `ercs-pr-package/ERCS/erc-8434.md` | Now a verbatim copy of `ERCS/erc-aid.md`: `requires: 155, 165, 712, 1271, 8004, 8419`; `description` names ERC-8419; the interim §5 "Assertion registries" (an abstract `IAIDAssertionRegistry` / `IAIDSchemeRegistry` minimum that stood in for ERC-8419) is gone and section numbers match the source; ERC-8419 is cited in the overview table, `aid:core/kya/v1`, the provenance table, the credit rule, access mode `ZK`, resolution step 10, Interoperability, Rationale and Test Cases; ERC-8338 / ERC-8414 in the Motivation, overview table and Interoperability. |
| `ERCS/erc-aid.md` §8 | Credit rule: a credit scheme is an ERC-8419 scheme whose descriptor lists `credit` among its `dimensions` (ERC-8419's open vocabulary), replacing a top-level `"kind": "credit"` member that ERC-8419 does not define; facet types still declare `"kind": "credit"` in their content schema. |
| `scripts/make-filing-variant.py` | Copies the source verbatim and checks the filing invariants (no `9999`; every ERC/EIP number linked at least once; every `requires` entry referenced; asset links under `../assets/eip-8434/`). |
| PR #2044 | Text commit on `add-erc-aid`; PR description replaced (`ercs-pr-package/PR-DESCRIPTION.md`: no `assets/erc-9999/`, 35 test cases, current Magicians slug, editors' note updated); `PR-COMMENT-r2.11.md` posted after CI, covering R3 / R2.9 / R2.10 / R2.11. |

## Checked against the merged texts

- ERC-8419 defines the `account` subject type as `abi.encode(uint256 chainId, address account)` (SHOULD), `attest` / `attestWithProof`, `resolve` / `check`, `claimDigest`, `expiresAt`, `schemeURI` / `schemeHash`, the Validation Registry bridge, and an open `dimensions` vocabulary; its scheme-descriptor schema allows additional members. Everything §11 of the AID text relies on is present under the same names.
- ERC-8338 and ERC-8414 are informative for AID; the role names used by `aid:skills/erc8338/v1` and `aid:tasks/erc8414/v1` are AID's own derivation vocabulary over those contracts' events and are unchanged.

## Decisions

| # | Decision |
|---|---|
| 1 | The filing copy returns to the source text rather than keeping the assertion-registry abstraction: the abstraction existed only to pass lint while ERC-8419 was unmerged, and the Magicians thread has always discussed the source text. |
| 2 | ERC-8419 enters `requires`; ERC-8338 and ERC-8414 stay informative and out of `requires`. |
| 3 | Credit-scheme identification moves to ERC-8419's `dimensions` so that AID imposes no descriptor member of its own on ERC-8419 schemes. |
| 4 | aid-standard#3 (predge-ai) is left as it is; no nudge. |
