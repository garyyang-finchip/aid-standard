Inline replies for the review of 2026-11-27 on PR #2044 (rewuorb-mehcoj). One reply per review thread, posted in the *Files changed* tab under the corresponding comment, then "Resolve conversation". Line numbers refer to the reviewed file at commit `f1a9816`. Post after the revision-2.12 commit is on the branch and CI is green.

---

**L385 (blocking — RFC 2119 in Security Considerations)**

Done in 2.12. Security Considerations now uses lowercase throughout. The three statements that were rules are in the Specification: no merging of a successor's or taken-over anchor's history (§10 step 2), the discovery point-back check (§11, *Discovery layers*), and the Sybil weighting was already a SHOULD in §11; the security paragraphs now explain those rules rather than restate them.

**L96 (`services[]` entry shape)**

Agreed and changed: `{"name": "DID", "endpoint": "did:aid:eip155:{chainId}:{anchor}"}`, the ERC-8004 entry shape, here and in §11.

**L293 (which supersession rule is normative)**

One rule now, stated in §10 step 7 and pointed to from §5 and §7: a facet is superseded when a later facet of the same issuer names its digest in `supersedes`, whether that later facet is presented in the Document or appears only as a later entry under the same tag in the issuer's declared log. The §7 bullet no longer says "only if it appears in the log"; it says a log-only replacement counts too, which was the intent. The reference resolver already behaved this way.

**L239 (`commitmentLog` missing from the member list)**

Added to the optional top-level members in §5 with its members defined in the text (`uri`, `hash`, `witnesses[]{kind, endpoint}`, `declaredAt`, optional `headSigner`, `anchorKinds`), matching the schema.

**L289 (profile labelled informative but containing a MUST; entry encoding)**

The profile is now normative for issuers that declare a log and for resolvers that read one (an issuer with no log simply gets no `pre-outcome` readings). The encoding is specified: `tag = keccak256(abi.encode(string subject, string facetType, uint64 from, uint64 until))`, `entryHash = H(tag ‖ content ‖ supersedes)` with 32-byte fields and zero for an absent `supersedes`, `head_n = H(head_{n-1} ‖ entryHash_n)`, `head_0` zero, `H` the declared `commitmentLog.hash`; `committedAt.log` is `{uri, position}`.

**L333 ("from ERC-8004 alone"; §3 states no requirement)**

Both fixed. §3 now states the requirement outright — a registry that agents are bound to through this ERC MUST emit `MetadataSet` on every `agentWallet` change, including the clearing on transfer — and says that the AID registry cannot check it at `bind`, which is why the resolver's live-relation check exists. §11 says "from the bound registry's events alone, provided it emits `MetadataSet` on every wallet change", and that ERC-8004's text guarantees the event only at registration.

**L337 (roles not backed by the cited events)**

Correct on all three. Roles are now the ones the events carry: skills `creator` (mint `Transfer`), `owner` (`Transfer`), `updateAuthority` (`SkillUpdateAuthorityChanged`); tasks `creator`, `funder` (`TenderFunded`), `fulfiller` (`FulfillmentSubmitted` / `FulfillmentAccepted` / `PayoutCredited`), `judge` (`AcceptanceAuthorityChanged`). `executor`, `genesisCreator` and `bidder` are removed from the text, the two content schemas and the vectors, and the Motivation sentence names the events instead of claiming that every event carries an address.

**L335 (bridge resolves the `erc8004` subject)**

Qualified: the bridge mirrors `erc8004`-subject assertions, not the `account` subject AID uses; an issuer that wants a conclusion visible to ERC-8004-only readers attests it additionally under the bound agent's `erc8004` subject inside an authority interval, and that assertion is then attributed like other `agentId`-keyed evidence (§10 step 8).

**L301 (`credit` not a registered ERC-8419 value)**

This ERC fixes the exact string `credit` and makes it a MUST on schemes whose assertions are credit scores; ERC-8419's vocabulary is open, so no registration is needed for the rule to apply, and a scheme that evades it by another spelling is non-conforming here rather than undetectable.

**L188 (how a resolver finds the registry)**

§4 now says it: there is one canonical registry per chain, its address is an input to resolution taken from the canonical deployments recorded in this ERC (Reference Implementation; Sepolia today), a resolver treats only that contract's records as AID state, and deterministic deployment is recommended for future chains so the table reduces to one entry. "MUST be deployed once per chain" is gone.

**L58 (`did:aid` deferred to an unidentified document)**

The dependency is removed: §1 defines the DID form as `did:aid:` followed by the CAIP-10 string, one-to-one with it, and says resolving the DID means resolving the CAIP-10 form by §10. DID Documents and DID URL paths are out of scope.

**L16 (relationship to PR 1536 / ERC-8160)**

A Rationale paragraph, *Relationship to a primary-agent registry*, now states the difference: an address-to-agent mapping answers which agent an address claims to represent; AID binds only while the ERC-8004 owner/wallet relation holds, degrades and can be taken over when it stops, reconstructs authority intervals from the registry's events, and carries the windowed profile. The two can coexist, with the mapping as a discovery hint. Not cited by number since that proposal is not yet merged.

**L249 (open namespaces vs. "their own namespace"; character set)**

Resolved in favour of the two open namespaces; the sentence at line 262 now says so. The grammar is in the text: segments of `a-z`, `0-9`, `-` only, lowercase, non-empty; `v<N>` decimal without leading zeros; byte-for-byte comparison. The schema pattern was tightened to match (`v(0|[1-9][0-9]*)`).

**L11 (`requires`: 155 unreferenced, 55 missing)**

EIP-155 is now linked where `chainId` is introduced (§1) and ERC-55 is added to `requires`.

**L375 (test suite and Sepolia run not in the assets)**

The section now describes only what the assets contain: the vectors with a `verify-vectors.js` that recomputes every value (including the interface id from the interface source, so the `0x72750a54` you could not reproduce can now be checked with one command), the resolver fixtures with their `expect` blocks, and a new `vectors/sepolia/` directory holding the recorded resolver output for both Sepolia anchors with the Documents and registration file they were resolved from. The contract behaviour suite is not in the assets and is no longer described here.

**L285 (block tolerance on other chains)**

The text now says the `block` tolerance is the deviation permitted by the consensus or sequencing rules of `proof.chainId` (12 s on Ethereum and its testnets), and that a resolver that does not know the rule for a chain MUST report `integrity-only` with that reason rather than assume one. The reference resolver carries a per-chain table that the caller can extend.

**L326 (missing `observedAt`/`validFrom`; future `validFrom`; reverting `getAgentWallet`)**

All three stated: `agentId`-keyed evidence with neither member is not attributable (step 8); a facet with `validFrom > now` is *not yet valid*, neither current nor history (step 10); a reverting `getAgentWallet` counts as not equal in `state()` (§2), which is what the reference implementation does.

**L367 (acknowledgements and naming paragraph)**

Moved: the acknowledgements are now a post in the discussion thread, and the *Naming* paragraph keeps only the design point (the discovery layer that shares the acronym). The handles are out of the proposal text.

**L4 (description as a sentence)** — Applied.

**L18 (KYA)** — Applied.

**L36 (DNS, DID)** — Applied.

**L46 (URI)** — Applied.

**L48 (ZK)** — Defined at first use in the overview table.

**L55 (CAIP-10)** — Defined at first use in §1.

**L56 (EOA)** — Applied.

**L192 (JCS)** — Applied.

**L379 (ECDSA, RPC)** — Applied.
