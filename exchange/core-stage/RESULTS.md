# Core stage results — 2026-11-28

The isolated stage uses official prebuilt images and upstream service definitions. No source changes and no real providers or assets. Core project has 22 containers defined, including Keycloak and its database; 21 were running and wallet restarting at the final status snapshot. Seven earlier smoke containers remain separate. API, market, accountant, matching engine/gateway, auth gateway, eventlog and seven PostgreSQL containers reported healthy. Redis, Redis Stack, Kafka and Consul were running.

API health HTTP 200; /opex/v1/market/pair HTTP 200 with an empty list. /opex/v1/market/currency and /opex/v1/market/basic-data returned 500 due to unavailable wallet. Wallet restart failure: missing wallet_owner table. No schema tables exist in the wallet database; embedded Flyway 8.5.13 and 15 migration files were identified. Migration execution has not been completed. Do not improvise schema or replace the wallet service.

Existing frontend smoke checks: both HTTP 200; admin rendered login, customer frontend body remained empty in Chromium. No public admin, API or identity endpoint exposed. Browser access from phone is not ready. Existing VPN plus authenticated SSH forwarding is a possible private access route for debugging; no phone connection tested.

OTC: official OTC controller and rate graph; authenticated swap reserve/finalize delegates to WalletProxy using MAIN/EXCHANGE/CASHOUT wallets. This is evidence for centralized conversion; not evidence of decentralized settlement.

P2P: /p2p/ is a branded non-transactional preview. Existing HTML/ABI archived; no Solidity source found in the original site repository. Chain, bytecode, source and security review are prerequisites for enabling wallet actions.
