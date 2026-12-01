# add-erc-aid — branch & PR checklist

Same procedure as `add-erc-kya` (PR #2012). The fork's `master` is reserved for PR #1879 (ERC-8338): never commit there.

## 0. Preconditions

- [ ] `ERCS/erc-8434.md` in this package is a verbatim copy of `ERCS/erc-aid.md` (`requires: 155, 165, 712, 1271, 8004, 8419`), produced and checked by `scripts/make-filing-variant.py`; re-run it after any edit to `ERCS/erc-aid.md`. (Until 2026-11-26 it was a rewritten, self-contained variant because ERC-8419 / ERC-8338 / ERC-8414 were not yet on ethereum/ERCs master; see §13.)
- [ ] Post the Magicians thread first and put its URL into `discussions-to` before uploading — eipw rejects a placeholder URL (`preamble-discussions-to`). Thread title: `ERC-9999: Agent Identity (AID)` (renamed after a number is assigned). The thread MAY link the KYA Framework thread and the aid-standard repo freely; Magicians has no lint.
- [ ] After #2012 (and #1879 / #2005) merge: open a follow-up PR that restores the numbered references and adds `requires: 8419` (the source text `ERCS/erc-aid.md` already has them).

## 1. Branch (GitHub web UI, in the fork garyyang-finchip/ERCs)

- [ ] Sync the fork's view of upstream: on the fork page choose "Sync fork" only if it targets a branch other than `master` — otherwise skip; the branch below is cut from **upstream** directly.
- [ ] Create branch `add-erc-aid` from `ethereum/ERCs:master` (branch selector → type `add-erc-aid` → "Create branch from ethereum:master"). Verify the new branch shows "This branch is 0 commits ahead of ethereum:master" before uploading anything.

## 2. Upload (exact paths)

```
ERCS/erc-8434.md
assets/erc-8434/contracts/AIDRegistry.sol
assets/erc-8434/contracts/interfaces/IAIDRegistry.sol
assets/erc-8434/contracts/interfaces/IERC8004Identity.sol
assets/erc-8434/contracts/mocks/MockIdentityRegistry8004.sol
assets/erc-8434/schemas/aid-document.schema.json
assets/erc-8434/schemas/facet.schema.json
assets/erc-8434/schemas/facets/behavior-v1.schema.json
assets/erc-8434/schemas/facets/finance-observed-v1.schema.json
assets/erc-8434/schemas/facets/review-erc8004-v1.schema.json
assets/erc-8434/schemas/facets/skills-erc8338-v1.schema.json
assets/erc-8434/schemas/facets/tasks-erc8414-v1.schema.json
assets/erc-8434/tools/jcs.js
assets/erc-8434/tools/aid-resolve/resolve.js
assets/erc-8434/vectors/aid-vectors.json
assets/erc-8434/vectors/aid-document.sample.json
assets/erc-8434/vectors/fixtures/active.json
assets/erc-8434/vectors/fixtures/active-flag-false.json
assets/erc-8434/vectors/fixtures/retired.json
assets/erc-8434/vectors/fixtures/bad-digest.json
```

Commit message: `Add ERC: Agent Identity (AID)`.

## 3. Open the PR

- [ ] base: `ethereum/ERCs` `master` ← head: `garyyang-finchip/ERCs` `add-erc-aid`
- [ ] Title: `Add ERC: Agent Identity (AID)`
- [ ] Body: PR-DESCRIPTION.md
- [ ] Asset links inside the ERC text MUST use `../assets/eip-8434/...` even though the directory is `assets/erc-8434/`: the ERCs site build renames `assets/erc-*` → `assets/eip-*` (see `.github/workflows/ci.yml`, "Merge Repos"). Links with `erc-` 404 in HTMLProofer (PR #2044 run 2, and the ERC-8414 incident).
- [x] Number assigned: **ERC-8434** (2026-10-01). Package regenerated with `eip: 8434`, `ERCS/erc-8434.md`, `assets/erc-8434/`, links `../assets/eip-8434/`, `discussions-to` = renamed thread.

## 4. After a number is assigned (do this on branch `add-erc-aid`, PR #2044)

- [ ] Upload the new `assets/erc-8434/` folder (drag the folder onto "Upload files" so the structure is kept).
- [ ] Delete the old `assets/erc-9999/` directory (open it → `…` → Delete directory).
- [ ] Open `ERCS/erc-9999.md` → edit → change the filename field to `erc-8434.md` and replace the content with `ERCS/erc-8434.md` from this package → commit `Rename to ERC-8434`.
- [ ] Verify on the branch: `ERCS/erc-8434.md` exists, `ERCS/erc-9999.md` and `assets/erc-9999/` are gone, CI green.
- [ ] Rename the Magicians thread to `ERC-NNNN: Agent Identity (AID)`.
- [ ] Update `aid-standard` README and memo with the number.

## 5. Content revision R2.4 (after the first review round)

- [ ] On branch `add-erc-aid`: replace `ERCS/erc-8434.md`; replace `assets/erc-8434/contracts/AIDRegistry.sol`, `assets/erc-8434/contracts/mocks/MockIdentityRegistry8004.sol`, `assets/erc-8434/schemas/facet.schema.json`, `assets/erc-8434/tools/aid-resolve/resolve.js`, `assets/erc-8434/vectors/aid-vectors.json`, `assets/erc-8434/vectors/aid-document.sample.json`, all four files under `assets/erc-8434/vectors/fixtures/`; add `assets/erc-8434/vectors/fixtures/interval-gap.json` and `timing.json`. One commit: `ERC-8434: authority intervals, stale-binding takeover, committedAt/subjectWindow (review round 1)`.
- [ ] Leave a PR comment summarising the changes and linking the two Magicians replies.

## 6. Content revision R2.5 (review round 2)

- [ ] On branch `add-erc-aid`: replace `ERCS/erc-8434.md`, `assets/erc-8434/schemas/facet.schema.json`, `assets/erc-8434/schemas/aid-document.schema.json`, `assets/erc-8434/tools/aid-resolve/resolve.js`, `assets/erc-8434/vectors/aid-vectors.json`, `assets/erc-8434/vectors/aid-document.sample.json`, all fixtures; add `assets/erc-8434/vectors/fixtures/log-exclusivity.json`. Commit: `ERC-8434: issuer-declared commitment log profile, exclusivity check, no-merge rule (review round 2)`.
- [ ] Do NOT upload PR-COMMENT-*.md files; they are comment text only.

## 7. Content revision R2.6 (review round 3: anchor clock tolerance)

- [ ] On branch `add-erc-aid`: replace `ERCS/erc-8434.md`, `assets/erc-8434/tools/aid-resolve/resolve.js`, `assets/erc-8434/vectors/fixtures/timing.json` (and any other regenerated fixtures the delta lists). Commit: `ERC-8434: anchor clock tolerance for pre-outcome timing (review round 3)`. Paste PR-COMMENT-r2.6.md as a comment; do not upload it.
- [ ] aid-standard: merge PR #1 first (after the two requested changes), then overlay this revision; `package.json` already carries the `ots-check` script.

## 8. Content revision R2.7 (review round 4: supersession and finality)

- [ ] On branch `add-erc-aid`: replace `ERCS/erc-8434.md`, `assets/erc-8434/schemas/facet.schema.json`, `assets/erc-8434/tools/aid-resolve/resolve.js`; add `assets/erc-8434/vectors/fixtures/supersession-chain.json`, `supersession-hidden.json`, `supersession-cross-issuer.json`. Commit: `ERC-8434: supersession and finality on the facet envelope (review round 4)`. Paste PR-COMMENT-r2.7.md as a comment; do not upload it.
- [ ] aid-standard: overlay the same plus `scripts/fixtures.js`, `test/run.js`, docs. The merged OTS verifier files are untouched.

## 9. Content revision R2.8 (review round 5: supersession timing, finalizeBy, mutual alsoKnownAs, acknowledgements)

- [ ] aid-standard first: squash-merge PR #2 (`babyblueviper1:supersession-timing`, code only) with the message `Report when a supersession was proven; flag a pre-outcome claim reversed after the outcome (contributed by @babyblueviper1)`, then overlay the R2.8 delta on the post-merge `main` (the delta already contains the PR #2 versions of `resolve.js`, `scripts/fixtures.js`, `test/run.js` and `supersession-timing.json`, so overlaying after the merge is a no-op for those parts and a change for the rest).
- [ ] On branch `add-erc-aid` (PR #2044): replace `ERCS/erc-8434.md`, `assets/erc-8434/schemas/facet.schema.json`, `assets/erc-8434/tools/aid-resolve/resolve.js`; add `assets/erc-8434/vectors/fixtures/supersession-timing.json`, `finalization.json`, `also-known-as.json`. No OTS verifier, no `ots-*` fixtures, no `OTS-README.md`. Commit: `ERC-8434: supersession timing, finalizeBy, mutual alsoKnownAs, acknowledgements (review round 5)`. Paste PR-COMMENT-r2.8.md as a comment; do not upload it. Do not click "Update branch".
- [ ] After CI is green: post the round-5 summary reply on the Magicians thread (docs/magicians-replies-2026-10-09.md).

## 10. R3: Sepolia reference deployment (2026-10-15)

- [ ] On branch `add-erc-aid` (PR #2044): replace `ERCS/erc-8434.md` only (one informative sentence in Reference Implementation). Commit: `ERC-8434: Sepolia reference deployment (informative)`. Paste PR-COMMENT-r3.md as a comment; do not upload it. Do not click "Update branch".
- [ ] aid-standard: overlay the R3 delta (deployments/, docs/sepolia-worked-example.md, scripts/sepolia-replay.js, README, ERCS/erc-aid.md, ercs-pr-package/ERCS/erc-8434.md, docs/magicians-replies-2026-10-16.md, this checklist, PR-COMMENT-r3.md). `node scripts/sepolia-replay.js` must print "matches" for A and B.
- [ ] After CI is green: post the thread-level reply from docs/magicians-replies-2026-10-16.md.

## 11. R2.9: `digestAlg` (2026-10-19)

- [ ] On branch `add-erc-aid` (PR #2044): replace `ERCS/erc-8434.md`, `assets/erc-8434/schemas/facet.schema.json`, `assets/erc-8434/tools/aid-resolve/resolve.js`. Commit: `ERC-8434: digestAlg on the facet envelope (content hash made explicit)`. Paste PR-COMMENT-r2.9.md as a comment; do not upload it. Do not click "Update branch".
- [ ] aid-standard: overlay the R2.9 delta (ERC source + filing variant, schema, resolver, test, deployments record and `aid-document-B.json`/`.v2.json`, docs/sepolia-worked-example.md, docs/magicians-replies-2026-10-19.md, this checklist, PR-COMMENT-r2.9.md).
- [ ] Post the reply to #27 from docs/magicians-replies-2026-10-19.md after the PR commit is green.

## 12. R2.10: registry wallet-event requirement, extension namespace, review-facet scope (2026-10-23)

- [ ] On branch `add-erc-aid` (PR #2044): replace `ERCS/erc-8434.md`, `assets/erc-8434/tools/aid-resolve/resolve.js`, `assets/erc-8434/contracts/mocks/MockIdentityRegistry8004.sol`. Commit: `ERC-8434: registry wallet-event requirement, aid:x extension namespace, review-facet scope (review round 6)`. Paste PR-COMMENT-r2.10.md as a comment; do not upload it. Do not click "Update branch". If eip-review-bot renames the PR to "Website: …" again, look for a file outside `ERCS/erc-8434.md` and `assets/erc-8434/` on the branch.
- [ ] aid-standard: overlay the R2.10 delta (ERC source + filing variant, resolver, mock, test, README, this checklist, PR-COMMENT-r2.10.md, docs/magicians-replies-2026-10-23.md). Note: the delta was built on `main` after aid-standard#4; `scripts/ots-timing-check.js` and `examples/` are those of #4 and are not in the delta.
- [ ] Thread: post the reply to #33 from docs/magicians-replies-2026-10-23.md (the AID paragraph for the ERC-8004 request).

## 13. R2.11: numbered references to ERC-8419 / ERC-8338 / ERC-8414 (2026-11-26)

ERC-8419 (KYA Framework, #2012), ERC-8338 (Token-Bound Executable Skills, #1879) and ERC-8414 (Token-Bound Task Tenders, #2005) are merged on ethereum/ERCs master, so the filing copy no longer needs the assertion-registry abstraction: it is now the source text verbatim (`requires` gains `8419`; `description` names ERC-8419; §5 "Assertion registries" is gone and the section numbers match the source again; `aid:core/kya/v1`, provenance rows, the credit rule, §10 step 10 and §11 cite ERC-8419 directly; the skill / task paragraph cites ERC-8338 / ERC-8414). One wording change in the source itself: the credit rule (§8) identifies a credit scheme by `credit` in the ERC-8419 descriptor's `dimensions` (ERC-8419's open vocabulary) instead of a top-level `"kind"` member that ERC-8419 does not define.

- [ ] On branch `add-erc-aid` (PR #2044): replace `ERCS/erc-8434.md` only (no asset changes). Commit: `ERC-8434: cite ERC-8419, ERC-8338 and ERC-8414 by number now that they are merged`. Wait for CI (EIP Walidator checks the new `requires` entry and the three links).
- [ ] Edit the PR description (Conversation tab → `…` on the first post → Edit; no commit): replace the whole body with `PR-DESCRIPTION.md` from this package. It removes the `assets/erc-9999/` paths, the 22-case count and the "not yet merged" note, and fixes the Magicians URL slug.
- [ ] After CI is green: paste `PR-COMMENT-r2.11.md` as a comment (it also summarises R3, R2.9 and R2.10, which never got a PR comment). Do not upload the file. Do not click "Update branch".
- [ ] aid-standard: overlay the R2.11 delta (ERC source + filing copy, `scripts/make-filing-variant.py`, README, this checklist, PR-DESCRIPTION.md, PR-COMMENT-r2.11.md, docs/magicians-replies-2026-11-26.md).

## 14. R2.12: first external review on #2044 (rewuorb-mehcoj, 2026-11-27) — 1 blocking + 18 questions + 9 edits (2026-11-29)

Text: Security Considerations lowercased, the binding rules moved into §10 step 2 (no history merge) and §11 (discovery point-back); `services[]` entry in ERC-8004's `name`/`endpoint` shape; one normative supersession rule (§10 step 7); `commitmentLog` defined in §5 and the commitment-log profile normative with tag / entry / head encoding; §3 states the `MetadataSet` requirement on bound registries; roles reduced to event-backed ones (`updateAuthority` replaces `executor`/`genesisCreator`; `bidder` removed); ERC-8419 bridge qualified; `credit` string fixed; canonical registry per chain stated in §4; `did:aid` defined in §1; facet-type grammar in §6; `requires: 55, 155, …`; Test Cases describes the assets only; block tolerance per `proof.chainId`; three resolution edge cases; Rationale paragraph on primary-agent registries; acknowledgements moved to the thread; description is a sentence; abbreviations expanded.
Assets: schemas (role enums, `facetType` pattern `v(0|[1-9][0-9]*)`), vectors and fixtures regenerated, resolver (per-chain block tolerance via `ctx.blockTolerance`, agentId-keyed facets without a time are unattributable, supersession timing uses the replacement's chain), new `tools/verify-vectors.js`, new `vectors/sepolia/` (recorded run). Tests 35 → 39. `scripts/make-filing-variant.py` now also mirrors the assets into the package (minus OTS verifier/fixtures).

- [ ] On branch `add-erc-aid` (PR #2044): upload the whole `ercs-pr-package/ERCS/` and `ercs-pr-package/assets/erc-8434/` trees from the delta (new files: `tools/verify-vectors.js`, `vectors/sepolia/*`; changed: `ERCS/erc-8434.md`, both role schemas, `facet.schema.json`, `aid-document.sample.json`, `aid-vectors.json`, four fixtures, `tools/aid-resolve/resolve.js`). Commit: `ERC-8434: address first external review (revision 2.12)`. Do not click "Update branch".
- [ ] Wait for CI (EIP Walidator checks `requires: 55` and the new asset links).
- [ ] Edit the PR description (first post → `…` → Edit): replace with `PR-DESCRIPTION.md` (test count 39, assets list).
- [ ] Files changed tab: reply to each of the 28 review threads with the matching entry of `PR-REPLIES-r2.12.md`, then "Resolve conversation" on each.
- [ ] Conversation tab, bottom, "Add a comment": paste `PR-COMMENT-r2.12.md` (it ends with the @jochem-brouwer request). Do not upload the file.
- [ ] If the bot has retitled the PR "Website: …" again, set the title back to `Add ERC: Agent Identity (AID)` once, after the commit.
- [ ] Magicians thread 29805: post the acknowledgements note from `docs/magicians-replies-2026-11-29.md` (the paragraph removed from the ERC), as a new reply.
- [ ] aid-standard: overlay the R2.12 delta.

## 15. R2.12a: commitment-log head vectors (aid-standard#5, 2026-12-01)

babyblueviper1 found that the heads of the Sepolia example log (recorded 2026-10-14, one-step rule) differ from the two-step rule R2.12 made normative, and that no vector covered heads. aid-standard#5 adds a `commitmentLog` section to `aid-vectors.json` (tag inputs, two entries, `entryHash` and `head` under keccak256 and sha256, the anchored heads under the earlier rule), generated by `scripts/vectors.js` and recomputed by `verify-vectors.js`; the example README sets the anchored heads beside the profile heads. Reviewed: vectors reproduce byte for byte, ALL PASS in both layouts, tamper of any head, tag or anchored head fails, 39 tests pass, replays match.

- [ ] aid-standard#5: Squash and merge with the commit message replaced as given in docs/magicians-replies-2026-12-01.md (the PR's commit message carries trailers that are not kept on `main`).
- [ ] aid-standard: overlay the R2.12a delta (ERC source + filing copy with one Test Cases sentence, README contributor line, this checklist, docs/magicians-replies-2026-12-01.md).
- [ ] On branch `add-erc-aid` (PR #2044): replace `ERCS/erc-8434.md`, `assets/erc-8434/vectors/aid-vectors.json`, `assets/erc-8434/tools/verify-vectors.js`. Commit: `ERC-8434: commitment-log head vectors`. No PR comment. Do not click "Update branch".
- [ ] After CI is green: reply under post 42 in the thread.

