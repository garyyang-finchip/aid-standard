# ERC-8434 — revision 2.12: first external review on PR #2044 (2026-11-29)

Review: PR #2044, 2026-11-27, by `rewuorb-mehcoj` (not an editor; `author_association: NONE`; "Written with LLM assistance"; state COMMENTED, verdict ❌). One blocking item, 18 questions, 9 editorial suggestions, all on `ERCS/erc-8434.md` at commit `f1a9816` (revision 2.11). Treated as a pre-review checklist: the blocking item is the same RFC 2119 scoping rule the editors applied to ERC-8338 / 8414 / 8419, and every question pointed at a real gap.

Posted in the thread: the acknowledgements note below (the paragraph that left the ERC text). Posted on the PR: 28 inline replies (`ercs-pr-package/PR-REPLIES-r2.12.md`) and the summary comment (`ercs-pr-package/PR-COMMENT-r2.12.md`).

## Acknowledgements (thread post)

> With revision 2.12 the acknowledgements paragraph moves out of the ERC text (a reviewer pointed out, fairly, that it records review history rather than rationale, and that handles in the text become mentions). It belongs here, where the review happened:
>
> Several rules in ERC-8434 came out of this thread. @babyblueviper1 contributed the `committedAt` question, the issuer-owned hash-chain shape of the commitment-log profile, the clock-precision point behind the anchor-tolerance table, the supersession-timing rule, and the reference `ots` verifier. @chugarchugarr contributed the authority-interval rule. @SergeevDmitry raised the lost-key recovery case that the takeover rule now covers. @predge-ai contributed the supersession and finality model and `finalizeBy`. @wjmelements prompted the mutual-link rule for `alsoKnownAs`. The first third-party commitment log recorded against the Sepolia reference deployment, by @babyblueviper1, surfaced the unstated content-hash algorithm that `digestAlg` now makes explicit. @priors-agents raised the registry's wallet-event dependence that §3 now states and the cumulative-tag point behind the scope of `aid:review/erc8004/v1`; the extension namespace followed from the first two third-party facet types.
>
> Revision 2.12 itself answers the first external review on the PR — a line-by-line pass of twenty-eight items by GitHub user rewuorb-mehcoj on 2026-11-27, which deserves its own mention here: RFC 2119 keywords confined to the Specification, one normative supersession rule, the commitment-log profile made normative with its entry and head encoding, skill and task roles reduced to the ones ERC-8338 / ERC-8414 events carry, the canonical registry per chain stated, `did:aid` defined in the text, and a `verify-vectors.js` that recomputes every test vector including the interface id. Every one of those came from that review.

## Decisions

| # | Item | Decision |
|---|---|---|
| 1 | Treat the non-editor review as binding? | As a checklist, yes: all 28 items addressed in one revision; replies say what changed, not whether the reviewer had standing. |
| 2 | Blocking: which Security statements are rules | Two moved into the Specification: no merging of successor / taken-over histories (§10 step 2) and discovery point-back (§11). The rest were advice and are lowercase. |
| 3 | Supersession | One rule, §10 step 7: same issuer, replacement in the Document **or** in the issuer's declared log. The §7 "only if in the log" wording was a drafting error relative to the resolver, which already accepted both. |
| 4 | Commitment-log profile | Normative for declarers and readers. Tag = `keccak256(abi.encode(string subject, string facetType, uint64 from, uint64 until))` (what the resolver computes); entry and head hashes use the declared `hash`; `committedAt.log = {uri, position}`. |
| 5 | Roles | Only event-backed roles remain: skills `creator` / `owner` / `updateAuthority`; tasks `creator` / `funder` / `fulfiller` / `judge` (= acceptance authority). `executor`, `genesisCreator`, `bidder` removed from text, schemas, vectors. |
| 6 | Registry discovery | No on-chain discovery; one canonical registry per chain recorded in the ERC (Reference Implementation); resolvers treat only that contract as AID state. No CREATE2 commitment. |
| 7 | `did:aid` | Defined in §1 as `did:aid:` + CAIP-10, one-to-one; DID Document and DID URL paths out of scope. The companion method spec (docs/did-aid-method.md) continues separately and is no longer a dependency. |
| 8 | ERC-8160 (PR #1536) | Rationale paragraph *Relationship to a primary-agent registry*, generic wording (unmerged proposal, no link). |
| 9 | `credit` | Exact string fixed by this ERC; MUST on credit-score schemes. |
| 10 | Test Cases | Describe only the assets; add `tools/verify-vectors.js` and `vectors/sepolia/` (recorded output, Documents, registration file). The behaviour suite stays in the source repository and is not described in the ERC. |
| 11 | Acknowledgements | Out of the ERC, into the thread (post above). `Naming` keeps only the design point. |
| 12 | Block tolerance | Per `proof.chainId`; unknown chain → `integrity-only` with reason; resolver table extensible via `ctx.blockTolerance`. |
| 13 | Edge cases | No `observedAt`/`validFrom` on `agentId`-keyed evidence → not attributable; `validFrom > now` → not yet valid; reverting `getAgentWallet` → not equal. |
| 14 | PR title | Bot keeps retitling to "Website: …"; no file outside `ERCS/` and `assets/erc-8434/` is in the PR (29 files checked). Set the title back once after the commit; do not fight the bot further. |
| 15 | aid-standard#3 (predge-ai) | Unchanged: left open, no nudge. |

## Posted after the walk-through (2026-11-29)

- #38 was first posted with this whole file by mistake and edited within minutes down to the quoted acknowledgements block above (version 2).
- #39, a reply to #36 (daxurufa, 2026-11-17), corrects #37 of 2026-11-19, which had answered from stale notes ("not in production yet", "Sepolia is the next deliverable"): the Sepolia deployment has been live since 2026-10-15. Text as posted (after one in-place edit of the `setDocumentURI` sentence, since the 0.19M figure is an in-place rewrite of a same-length `data:` Document, not an `https:` pointer):

> @daxurufa A correction to my reply above, which was written from stale notes: the reference deployment has been on Sepolia since 15 October — `AIDRegistry` at `0x01C05738eebD20DC80bBb9Fa1Ceb1165af8dA00F` (Sourcify exact match), bound to ERC-8004 agent 11039, with the resolver's recorded run now in the PR's assets under `vectors/sepolia/`. Not production, but a live chain with a full lifecycle (bind, loss of the predicate by transfer, takeover, retirement with a successor) and a third-party issuer writing facets against it.
>
> Measured gas, as Sepolia charged it in October (it was running the next-fork schedule, so local figures are several times lower): `heartbeat` 21–31k, `bind` 0.50–0.58M, `retire` 0.25M, `setFacet` 2.13M, `setDocumentURI` 3.9M for the first write of a 1.3 KB Document carried as a `data:` URI and 0.19M when the same-length Document is rewritten in place; the one 13 KB Document published fully on chain cost 42.8M. A short `https:` or `ipfs:` pointer is the cheap path and is what the text recommends. The design point stands: the registry stores pointers and digests, so a facet update is a slot write plus an event whatever the facet's size, and putting the content itself on chain is a choice, not a requirement.
>
> On ZK versus public: so far the facets anyone has written are `PUBLIC` or `ATTESTED` (identity, a commitment-log example, an oracle-outcome vector); the `ZK` mode is specified and schema-checked but has no live issuer yet.
