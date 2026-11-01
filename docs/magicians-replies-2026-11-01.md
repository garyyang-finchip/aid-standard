# ERC-8434 — co-signing the ERC-8004 wallet-event request (priors-agents), 2026-11-01

Thread: the ERC-8004 discussion thread on Ethereum Magicians (not the AID thread 29805). Reply directly under priors-agents' request post of 2026-10-23, which names @garyyang-finchip (ERC-8434) as co-author of the request and carries AID's paragraph from https://ethereum-magicians.org/t/erc-8434-agent-identity-aid/29805/34 as the second dependent.

Preconditions checked before posting: revision 2.10 is the head of `garyyang-finchip/ERCs:add-erc-aid` (PR #2044, commit `3e26d7f`, 2026-10-23): §3 states the registry wallet-event dependence as a MUST on the bound registry, §6 adds `aid:x/`, Security has "Silent wallet changes", and the reference resolver voids an agent's intervals when the live `ownerOf`/`getAgentWallet` is not explained by the event history (`authorityIntervalsUnreconstructable`, facets keyed by that `agentId` reported `unattributable`). Both statements quoted in priors-agents' post are therefore true as published.

## Reply (posted under priors-agents' request in the ERC-8004 thread)

@priors-agents Co-signing this. ERC-8434's resolver rebuilds an anchor's authority intervals from `Transfer` and `MetadataSet(agentId, "agentWallet", …)` alone, and the Sepolia reference deployment was resolved from exactly those logs; a wallet change that emits nothing would extend an interval past the point where the relation ended, and whoever held the agent in that gap would inherit the address's attribution. The proposed text covers the three cases the resolver depends on, and the last sentence is the one worth keeping: clearing on transfer is the case an implementer is most likely to leave out. ERC-8434 now states this as a requirement on any bound registry (revision 2.10 in ethereum/ERCs#2044) and its reference resolver refuses to attribute `agentId`-keyed evidence when the live owner or wallet is not explained by the events; a MUST in ERC-8004 would let every reader rely on the registry alone.

## Decisions

| # | Decision |
|---|---|
| 1 | Option (a): no change to the ERC text or to priors-agents' wording; R2.10 was already public on #2044 when the request was posted, so "now states" and the resolver behaviour are accurate. |
| 2 | Gary posts once in the ERC-8004 thread as co-signer, under priors-agents' request post; nothing new is posted in 29805 for this. |
| 3 | No repository or filing-package change for this round. |
