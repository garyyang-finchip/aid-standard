Title: Add ERC-8434: Agent Identity (AID)

(The PR title is managed by eip-review-bot; the body below replaces the description of PR #2044 as of 2026-11-29.)

---

## Summary

Agent Identity (AID) is an address-anchored identity for live agents. Every address is a dormant AID; it becomes active when an [ERC-8004](https://eips.ethereum.org/EIPS/eip-8004) agent is bound one-to-one to the address, a liveness signal is inside a window, and the agent's own on-chain behaviour exists. The proposal adds a deliberately thin on-chain layer (binding, liveness, retirement, self-declared facet pointers) and composes existing standards for everything else: ERC-8004 for the registration file and raw feedback, [ERC-8419](https://eips.ethereum.org/EIPS/eip-8419) for attested and zero-knowledge-proved assertions, and, informatively, [ERC-8338](https://eips.ethereum.org/EIPS/eip-8338) and [ERC-8414](https://eips.ethereum.org/EIPS/eip-8414) for skill and task interaction records.

Key elements:

- CAIP-10 identifier `eip155:{chainId}:{address}`; DID form `did:aid:…` in a companion method spec
- Four-state machine `DORMANT → ACTIVE ⇄ STALE`, `→ RETIRED`, with a fully deterministic on-chain `state()` and one explicit off-chain refinement (registration file `active: false`)
- Strict one-to-one binding to `(identityRegistry, agentId)`, anchor-authorised directly or by EIP-712 `bindWithSig` (ERC-1271 for smart accounts); authority intervals reconstructed from the registry's own events, with takeover of stale bindings
- AID Document of provenance-tagged (`SELF | OBSERVED | ATTESTED | PROVED`), time-windowed facets with `PUBLIC | GATED | ZK` access, provable commitment time (`committedAt`), supersession and finality; financial-behaviour facets default to commitment + ZK predicates
- Normative resolution algorithm (eleven steps) with a reference resolver

## Assets

- `assets/erc-8434/contracts/` — `AIDRegistry.sol` reference implementation (no owner, no upgrade path, self-contained EIP-712 / ECDSA low-s / ERC-1271), interfaces, mocks
- `assets/erc-8434/schemas/` — JSON Schemas for the AID Document, facet envelope and core facet content documents
- `assets/erc-8434/vectors/` — test vectors (facetType keys, JCS digest, EIP-712 Bind digest, ERC-8419 `account` subjectKey, interfaceId `0x72750a54`), resolver fixtures, and the recorded resolver output of the Sepolia reference deployment (`vectors/sepolia/`)
- `assets/erc-8434/tools/` — reference resolver (`aid-resolve/`), JCS canonicaliser, and `verify-vectors.js`, which recomputes every value in the vectors file

Source repository with the behavioural test suite (39 cases) and the Sepolia reference deployment (`AIDRegistry` at `0x01C05738eebD20DC80bBb9Fa1Ceb1165af8dA00F`, verified on Sourcify, with a worked example reproducible offline): https://github.com/garyyang-finchip/aid-standard

## Discussion

Ethereum Magicians: https://ethereum-magicians.org/t/erc-8434-agent-identity-aid/29805 (six review rounds incorporated; see the revision comments below)

## Notes for editors

ERC-8419, ERC-8338 and ERC-8414 are now merged, so the text cites them by number: ERC-8419 is normative (`requires`) for attested and proved assertions; ERC-8338 and ERC-8414 are informative. Earlier revisions described them generically while their PRs were open.
