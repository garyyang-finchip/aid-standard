Thank you for the detailed pass. Revision 2.12 (this commit) addresses it:

- **Blocking:** RFC 2119 keywords are out of Security Considerations. The rules that were only stated there now live in the Specification — no merging of a successor's or taken-over anchor's history (§10 step 2) and the discovery point-back check (§11) — and the security paragraphs explain them instead of restating them.
- **Questions:** answered inline, each with the change made. The substantive ones: one normative supersession rule (§10 step 7); `commitmentLog` defined in the Document and the commitment-log profile made normative with its entry and head encoding; §3 states the `MetadataSet` requirement on bound registries explicitly and §11 no longer claims reconstruction "from ERC-8004 alone"; the skill and task roles are reduced to those the ERC-8338 / ERC-8414 events carry; the ERC-8419 bridge sentence is qualified to the `erc8004` subject; the `credit` string is fixed by this ERC; registry discovery is stated as a canonical per-chain deployment recorded in the text; `did:aid` is defined here instead of deferred; the facet-type grammar is in the text; `requires` gains 55 and links 155; the `block` tolerance is per `proof.chainId` with an explicit `integrity-only` fallback; the three resolution edge cases are stated.
- **Relationship to the primary-agent-registry proposal (PR #1536)** is now a Rationale paragraph.
- **Assets:** `tools/verify-vectors.js` recomputes every value in `aid-vectors.json`, including the `IAIDRegistry` interface id from the interface source (`0x72750a54` reproduces); `vectors/sepolia/` holds the recorded resolver output for both Sepolia anchors with the Documents and registration file they were resolved from; Test Cases describes only what the assets contain. Role enums and the facet-type pattern in the schemas follow the text; vectors and fixtures regenerated.
- **Acknowledgements** moved from the proposal to the discussion thread.

CI is green on the head commit.

@jochem-brouwer this should be ready for an editor pass when you have a moment.
