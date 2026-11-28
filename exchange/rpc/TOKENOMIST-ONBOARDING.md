# Tokenomist Testnet onboarding — MB-18/19/24
Status: read-only preflight passed; provisioning not performed.

2026-11-28: Tokenomist Testnet chain ID 7686601 verified from eRPC, block 856062; latest block returned 856066 and isolated scanner /block-number returned 856066. The previously provided test address had zero native balance. The actual native symbol remains unconfirmed. No RAAKH dependency.

Official Core contracts (inspect pinned upstream before any write):
- BC Gateway GET /crypto-currency/chain returns registered chain list, currently [].
- BC Gateway GET /admin/chain requires authorization (anonymous 401).
- BC Gateway POST /admin/address/type defines address type name, regex and optional memo regex.
- BC Gateway POST /admin/chain accepts name, addressType, positive scheduleDelaySeconds and scheduleErrorDelaySeconds, optional transactionScannerUrl and addressScannerUrl. The registry stores scanner URLs, not an RPC URL or numeric EVM chain ID; RPC configuration belongs to scanner.
- Core GET /opex/v1/market/chain, /currency, /pair and /currency/gateway all returned HTTP 200 and empty arrays. No network, currency, gateway or pair exists.
- Core GatewayAdminController defines authorized POST /opex/v1/admin/{currencySymbol}/gateway; asset and gateway fields, native symbol/decimals and role permissions must be verified before provisioning.
- Official Panel v2 expects server-provided chain list, and private staging proxy intentionally denies financial writes. Scanner GET /transfers is NOT a read-only query: it triggers fetchTransfersAndSend. Do not invoke before delivery/security is validated.

Required sequence: authorized administrator session and access; confirmed native asset metadata and approved test wallet control; official address type and network registration; asset and gateway registration with deposit/withdraw disabled until tests pass; scanner receipt status, signed webhook compatibility, idempotency, and confirmations; controlled real testnet transfer; reconciliation; market creation only with verified assets. No direct DB edits, fake balances, real-money transactions or public admin endpoints.
