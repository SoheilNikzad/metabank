# P2P DEX — preliminary source review
The original RAAKH frontend and ABI are archived byte-for-byte from the source repository. HTML is stored as text intentionally so that the GitHub Pages site cannot execute the old transaction UI. No on-chain transaction was attempted.
- Existing flow: injected wallet, ERC-20 allowance and approval, create/accept/cancel order, enumerate active orders.
- The existing UI assumes 18 decimals for both assets despite ERC-20 decimals varying. Use actual token decimals before constructing amounts.
- The old UI hardcodes a contract address without validating the chain. Verify the intended chain ID, contract bytecode, verified Solidity source and ABI correspondence before enabling wallet interaction.
- Confirm contract-level ownership checks, cancellation, escrow, token transfer behavior and reentrancy protection from Solidity source and tests; ABI alone cannot establish them.
- Validate token addresses, amounts and wallet network, bound order retrieval and show cancellation only for eligible owners.
- Source repository has no detected license; verify rights and upstream contribution terms before proposing an OPEX module.
- Next: redesign with Outfit/Vazirmatn and MetaBank palette, sandbox contract tests and audited integration. Do not expose old live approvals or use real funds.
