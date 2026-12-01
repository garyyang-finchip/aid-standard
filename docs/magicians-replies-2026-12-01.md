# ERC-8434 — commitment-log head vectors (aid-standard#5), 2026-12-01

Thread: https://ethereum-magicians.org/t/erc-8434-agent-identity-aid/29805 — post 40 (babyblueviper1: the example log's heads follow a one-step rule, R2.12's profile chains in two steps, nothing checks heads), post 41 (reply: recomputed independently, please open the PR), post 42 (PR opened).

## Review of aid-standard#5 (head f53d782)

- Six files: `assets/erc-aid/vectors/aid-vectors.json` and its package copy, `tools/verify-vectors.js` and its package copy, `scripts/vectors.js`, `examples/sepolia-commitment-log/README.md`. Resolver, fixtures and replay untouched.
- `node scripts/compile.js && node scripts/vectors.js` reproduces the committed `aid-vectors.json` byte for byte; the two package copies equal the source copies, which is also what `scripts/make-filing-variant.py` mirrors.
- `verify-vectors.js`: ALL PASS in the source and the package layout. Changing one hex digit of a sha256 head, of an anchored head, or of the tag each produces a FAIL.
- Values equal the independent recomputation of `erc8434-2.12-heads.json` done for post 41.
- `npm test` 39/39; both Sepolia replays still match; `ots-check` ALL PASS.
- Merged as a squash with the commit message replaced by the one below; the PR's own commit trailers are not kept.

Squash commit title: `Commitment-log head vectors (R2.12 profile), keccak256 and sha256 (#5)`

Squash commit body:

```
aid-vectors.json gains a commitmentLog section: the tag inputs, the two
entries of the third-party issuer log in examples/sepolia-commitment-log,
the profile entryHash and head for each entry under keccak256 and sha256,
and the heads anchored when the log was recorded under its earlier
one-step rule. scripts/vectors.js generates the section; verify-vectors.js
recomputes the tag, every entryHash and head, and the anchored heads. The
example README sets the anchored heads beside the profile heads.
```

## Reply under post 42 (after the vectors are on PR #2044)

> Thank you, merged. The head vectors for both digests are now in `aid-vectors.json` and checked by `verify-vectors.js`, the README sets the anchored heads beside the 2.12 values with a note that the log predates the normative profile, and the same vectors are in the assets of PR #2044 as of its latest commit, with one sentence in Test Cases saying so.

## Decisions

| # | Decision |
|---|---|
| 1 | Merge aid-standard#5 as a squash with the message above. |
| 2 | The vectors reach PR #2044 now (three files, no comment) rather than waiting for the editors, so the post-42 reply is true when posted. |
| 3 | The `log` member of the vectors keeps its link to the contributor's published log; every input is inline, so the vectors do not depend on it. |
| 4 | A resolver that reads heads against an anchored value stays a separate item. |
| 5 | aid-standard#3 (predge-ai) stays as decided on 2026-11-20: left open, no nudge. |
