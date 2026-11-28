# MetaBank — Project control

Blockchain Banking MCP

Canonical repository: `SoheilNikzad/metabank`. Static hosting: GitHub Pages. Runtime: Omega. DNS: Cloudflare.

| ID | Task | Status |
|---|---|---|
| MB-01 | Domain purchase | Order and provider activation confirmed; registry verification pending |
| MB-02 | Cloudflare nameserver allocation | Complete |
| MB-03 | Independent GitHub repository | Complete |
| MB-04 | Transfer and publish V3 demo | Complete — published over HTTPS; customer, admin, simulated transfer and mobile navigation browser checks passed |
| MB-05 | Product landing page | Complete — approved responsive portal redesigned and verified on GitHub Pages |
| MB-06 | DNS propagation and Cloudflare activation | Pending domain registration visibility |
| MB-07 | GitHub Pages, custom domain, HTTPS | Pages HTTPS live; custom domain pending |
| MB-08 | ID service | Partial — published ID preview plus isolated OPEX Keycloak/PostgreSQL running; realm import, readiness and OIDC discovery verified; official Panel v2 login UI and CAPTCHA service live internally; authorized user login, real APP integration and cross-domain SSO pending |
| MB-09 | MCP deployment | Partial — new private read-only v0.2 implemented and tested against live Exchange/eRPC; v0.1 recovery, independent client acceptance and authenticated actions pending |
| MB-10 | API and eRPC integration | Partial — Ω·Π (Omega Pi) eRPC serves Tokenomist mainnet/testnet and read-only Polygon; all three verified from OPEX BC Gateway container; BSC, TRON and RAAKH Devnet subsequently added read-only; registry integration pending |
| MB-11 | Explorer | Planned |
| MB-12 | Integration and operational tests | Planned |
| MB-13 | Technical documentation | Planned |
| MB-14 | Pitch deck 0.9.5 | Planned |
| MB-15 | Crypto ID (CID) service | Planned; architecture entry added |
| MB-16 | Pin OPEX sources and prepare deployment | Complete — all three official revisions cloned and verified; sandbox Compose validated |
| MB-17 | Deploy OPEX core, web application and admin panel on Omega | Partial — 24 core-stage containers deployed, Wallet healthy after 15 official Flyway migrations; BC Gateway and PostgreSQL healthy after 6 official migrations; market read APIs HTTP 200; internal web/API gateway deployed and browser market read API HTTP 200; Config service built from official Premium source and connected (HTTP 200); market seed, browser acceptance, remaining services and end-to-end order tests pending; original seven-container smoke stack preserved |
| MB-18 | Integrate Exchange with ID, accounting and MetaBank services via official OPEX interfaces | Partial — OPEX BC Gateway can reach all three Ω·Π RPC endpoints; chain/scanner registration and identity/accounting integration pending; preserve upstream services, data ownership and upgrade compatibility |
| MB-19 | Sandbox trading tests and API/MCP integration | Partial — market read endpoints passed; unauthenticated order read rejected; synthetic account provisioning and trade settlement not completed |
| MB-20 | Recover P2P DEX source | Complete — original HTML and ABI imported byte-for-byte; preliminary frontend audit recorded; contract review remains MB-21 |
| MB-21 | Rebrand P2P DEX and test on sandbox | Partial — branded preview published and mobile-tested; wallet and order actions disabled pending contract/network verification |
| MB-22 | Four-market navigation | Complete — all four preview destinations verified on published mobile site; real trading remains pending |
| MB-23 | Separate MetaBank Admin preview | Complete — independent /admin/ route and sample ID flow verified; real authorization remains pending |
| MB-24 | Integrate OPEX admin navigation and functions | Partial — official Panel v2 built, deployed privately with its own database, Redis, API proxy and CAPTCHA; login page HTTP 200 and anonymous dashboard protected; authenticated admin session and write authorization pending |
| MB-25 | OTC CEX capability audit and upstream module contribution if needed | Partial — official OTC Compose, rate graph, OTC controller and wallet-based swap reserve/finalize identified; runtime validation pending |
| MB-26 | OTC DEX / Swap capability audit and upstream module contribution if needed | Partial — existing OPEX swap routes use authenticated internal wallets; decentralized on-chain settlement not verified |
| MB-27 | Integration Management | Partial — private live health collector and operational status report implemented; browser integration and continuous monitoring pending |
| MB-28 | Accounting, identity and permissions interoperability | Planned — use documented interfaces, no replacement of OPEX core |
| MB-29 | OPEX contribution and upstream upgrade workflow | Plan documented; no upstream submission or acceptance yet |

The CID service is distinct from `id.metabank.money`. No DNS or service activation for CID is claimed.

Browser verification: published revision `ac01a92f651678858f2f094578b1b1f76eb0d818`. A mobile market-width overflow was corrected and the published revision passed all five mobile navigation checks with zero runtime and HTTP errors. Demo functionality remains simulated.

Exchange endpoint: `exchange.metabank.money`. No real assets, payment integrations, production accounts or public admin exposure.

UI verification: published revision `93fc94276a0e41be5d23fc15c5766f9f2799e3c9`. Separate public portal, ID and APP; locally hosted Outfit and Vazirmatn. Chromium checks on the published site passed for the mobile portal and product grid, five mobile navigation tabs, business workspace and session reload, logout, desktop admin, simulated transfer, and Exchange/registration/recovery status pages. Some combined test runs timed out; targeted reruns passed. Real registration, recovery, SSO and custom-domain routing remain pending. V3 testing route retained. Exchange deployment unchanged.

## Approved architecture and current priorities

All four market modules are intended to be delivered under OPEX. Only existing OPEX functionality may be described as such today. RAAKH P2P DEX is a candidate contribution, not yet an accepted OPEX module. Preserve upstream core and official API, identity, accounting and wallet boundaries. Priorities: domain registration follow-up (MB-06/07); verify unified UI (MB-22/23/24); protected OPEX frontend access and complete deployment (MB-17); P2P DEX source audit (MB-20/21); capability gap analysis and contributions (MB-25/26/29); integration contract and tests (MB-18/19/27/28). Other existing tasks remain open.

Verification: published UI revision `2f5e1b3a009989ab2a1bc254f269024288ade006`: all four market destinations at 390 px, independent admin route and thirteen admin destinations at 1366 px passed with zero captured JS and HTTP errors. A combined local test timed out during navigation; isolated local and published tests passed. Existing OPEX source trees remain clean. DNS still NXDOMAIN and RDAP 404 at the last check. Historical V3 remains available at /demo/; the main market now presents module status rather than simulated orders.

Identity stage: OPEX Keycloak 26.1.5 realm import and internal OIDC discovery succeeded; readiness HTTP 200 with database UP. Separate private sandbox configuration, no published ports or real account integration. Original OPEX repos unchanged. P2P source retained as non-executable text pending contract checks.

Additional identity test: OPEX sandbox service account `opex-api-key` successfully obtained an access token (HTTP 200); issuer and authorized client claims matched. No token or secret was logged. This is not a user-login or signature verification test.

Core stage verification: API /actuator/health and /opex/v1/market/pair returned HTTP 200 (empty pair list); currency/basic-data returned HTTP 500 because wallet was not available. Wallet image contains official Flyway migrations, but the sandbox wallet schema remained empty and service restarted. Migration execution was not completed. Official upstream source trees unchanged. No order test, user-login integration, or external access claimed. P2P preview /p2p/ passed mobile link/navigation/fonts and disabled transaction checks with zero captured JS/HTTP errors. Existing Solidity source not present in the original site repository; no contract safety assertion. MCP V0.1 artifact not located in the searched repository/server/Library results. DNS still NXDOMAIN.

Wallet recovery: official Flyway 8.5.13 applied all 15 migrations matching the locked upstream source byte-for-byte; validation passed and Wallet readiness HTTP 200. All 22 core-stage containers running; API market pair/currency/basic-data and exchangeInfo HTTP 200, empty market. Web config HTTP 500; unauthenticated GET order HTTP 401. Account provisioning operation was blocked by execution tool; no account or order created. Legacy frontend initial requests require reverse proxy/config integration; protected external access remains pending. Upstream source trees unchanged. DNS NXDOMAIN.

Omega Pi RPC stage: Polygon PoS (137, POL) added to the original eRPC main project after isolated staging; existing Tokenomist chains unchanged. Main eRPC restarted, all three chain IDs and block heights verified; Polygon sendRawTransaction rejected by upstream allowlist. PublicNode worked; dRPC and three alternatives returned HTTP 403. BC Gateway and its database deployed in isolated core stage, 6 migrations and HTTP 200 health verified. All three RPC chain IDs returned from inside Gateway container; its actual chain registry remains empty. OPEX scanner integration and authorized network/asset provisioning are pending. Native symbols of Tokenomist not established by inspected genesis metadata. No real custody or transactions enabled. See exchange/rpc/README.md and networks.json.

2026-11-28 naming correction: active Compose project migrated from metabank-opex-core to metabank-exchange; 24/24 containers active, original 19 volumes and existing private network retained. Old containers stopped with restart disabled for rollback. Product and admin browser titles and manifest names verified as MetaBank Exchange and MetaBank Exchange Admin. Upstream OPEX remains the engine. Scanner stays within the Exchange engine; Omega Psi is a separate planned product. Full frontend functional integration remains pending.

Config compatibility check: official legacy Config and Redis Stack started in isolated probe; GET /web/v1 and health HTTP 200 after JVM compatibility flag. Legacy response schema differs from current core, so it was not connected. Official premium image retry timed out after 90 seconds. Probe stopped. Compatible Config and authorized market provisioning remain separate blockers. See exchange/config-stage/README.md.

2026-11-28: MetaBank Exchange Config official Premium source 2bb482b built successfully; dedicated Redis and Config running, Consul registered, core and web gateway config endpoints HTTP 200. See exchange/config-stage/BUILD.md.

2026-11-28: MB-18 — official Chain Scanner EVM source built; isolated scanner and database read probe on Omega healthy; real Tokenomist Testnet /block-number=847862 through Omega Pi. No deposit delivery enabled. Chain/asset registry, admin provisioning, signed webhook compatibility and receipt validation pending. See exchange/scanner-stage/README.md.

2026-11-28: MB-08/17/24 — official OPEX Panel v2 (7c3310c) built with MetaBank branding and deployed in private staging; eight database migrations passed. Six new containers active including official Premium CAPTCHA. Market/config GET 200, anonymous admin GET 401, mutation POST 403, unknown route 403, CAPTCHA generation 200, login 200 and unauthenticated dashboard redirect 302. Existing Auth Gateway CAPTCHA_ENABLED=false unchanged. Real admin authentication, enforcement of CAPTCHA and secure access remain pending. No financial writes or network registration. See exchange/panel-v2/README.md.

2026-11-28: MB-08/24 — server-side CAPTCHA enforcement enabled in existing Auth Gateway, recreated only that service. Health recovered; invalid CAPTCHA proof returned HTTP 400 InvalidCaptcha (10001). Authorized self-test admin account remains pending: execution tool rejected the account provisioning request before execution. No new account or role granted. Panel remains internal, financial writes blocked.

2026-11-28: public static visual preview of the actual Panel v2 login captured on Omega at desktop and mobile sizes, published at /admin/live-preview/; three HTTP 200 checks passed. No credential collection or operational access. Domain registration still unconfirmed: registry RDAP 404 and public DNS NXDOMAIN. Payment receipt explicitly excludes delivery confirmation. Registrar follow-up pending.

2026-11-28: MB-06 — owner submitted registrar ticket t079246 at 15:56 Iran time; registration still NXDOMAIN on subsequent check. MB-18/19/24 — live Tokenomist Testnet RPC and scanner preflight passed (chain 7686601, height 856062–856066); four Core market lists HTTP 200 empty; BC Gateway admin GET 401. Official chain registry requirements documented in exchange/rpc/TOKENOMIST-ONBOARDING.md. No mutations, administrator provisioning, or deposit processing performed.

2026-11-28: MB-18 — EVM scanner receipt-validation candidate compiled and packaged in private identity-runtime/scanner-receipt-stage. Pinned upstream clone remains unchanged. ChainServiceImpl checks transaction receipt before decoding, rejects reverted status, aborts block on missing receipt, RPC error, missing/unknown status or mismatched transaction/block hash. Six compiled JUnit assertion tests invoked by isolated Java runner passed (6/6); ordinary Surefire execution could not run offline because its JUnit platform provider was absent. All five Maven reactor modules packaged successfully. Jar SHA256 de32478852a80f26263695c451af3967dc634c554d83b3231ddb2f1741b27435. Candidate not deployed; existing scanner and auth service remain healthy. Still requires RPC integration tests, ERC20 event-log validation (successful transaction alone does not establish token transfer), finality, idempotency, signed webhook compatibility and authorized network/asset provisioning. No balance changes, account provisioning or public access changes.

2026-11-28: MB-18 — ERC20 event-validation candidate completed in private identity-runtime/scanner-event-stage. Existing receipt guard retained; direct transfer calldata is accepted only with one matching non-removed Transfer event from the expected contract, matching sender, recipient, amount, transaction and block hash; missing, ambiguous or nonstandard events rejected. Existing native path retained. This deliberately does not support transferFrom, internal transfers, fee-on-transfer, batch or other multi-log cases, and does not establish token authenticity beyond the configured token allowlist. Five Maven modules packaged; 18/18 compiled assertion tests passed by isolated Java runner (6 previous + 12 new). Jar SHA256 fe5db7d7cc585d7efa5f95070089976575739b5d0a5794d2f895bf5f0835be71. Not deployed. Upstream clone unchanged. Webhook audit: old Liaison sends PUT batch with optional bearer and swallows exceptions; scheduler deletes transfer rows after attempted delivery, even with no enabled destination. Current BC Gateway expects individual POST /scanner/webhook, X-Signature RSA SHA256 over mapper serialization. Design must ensure durable delivery, replay/idempotency and finality before credit; no signer or webhook activated, no funds moved.

2026-11-28: MB-09/19/27 — new private MCP stdio v0.2 on Omega at identity-runtime/mcp-readonly-v0.2 (not recovered v0.1). Six read-only tools; 10 JSON-RPC/live checks passed, including all six chain IDs/heights, eight health/registry checks and rejection of unknown chains and unavailable write tool. Actual exchange registry counts: chains 0, assets 0, pairs 0; connectivity OK, trading readiness false. Private health_report.py writes operational-status.json; client config example and README saved. No existing agent configuration changed, external client/SDK acceptance and authenticated actions pending. MB-18 — isolated Liaison queue-retention candidate compiled 3/3 Maven modules, jar SHA256 92190cc3b862585fb83587a2d086607ad5ae7b7c8c3915b3d8d3f6e324c8de3c; default delivery disabled, no auto-enabled legacy destination, queue retained with absent/multiple destinations or failed HTTP acknowledgment. No behavioral test or deployment of Liaison candidate; old PUT contract, RSA POST migration, downstream idempotency, confirmation policy remain open. MB-24 — actual private panel (internal port 8080) /auth/login HTTP 200; anonymous dashboard 302; no published port, authenticated admin or financial writes. Upstream clones unchanged; no commit/push performed.


## Version reconciliation — 2026-11-28

The development artifacts created after the previous main commit f6f8b6b are now versioned on GitHub in branch `develop/metabank-integration`, commit `53f4d126660ebd8b35f341e1e6910a3fbbb6c085`. The Git tree matches the tested local development commit exactly. See `exchange/mcp-readonly-v0.2/` and `exchange/scanner-stage/candidates/` on that branch. The scanner patches reconstruct the exact modified Kotlin files against the pinned MIT-licensed upstream; three candidate versions, runners, source hashes and JAR build provenance are recorded. The MCP live suite passed again from the staged repository checkout. Generated reports, private runtime data, credentials and upstream source trees are excluded.

Deployment status: no candidate has replaced the active scanner or other services; no real deposit, trade, administrator provisioning or public admin exposure. The source branch is not a production release. The main branch remains the public portal and canonical project-control record.

Development rule: for each work package, preserve changes in an appropriate GitHub branch, record its commit and verify the remote ref and local tree; distinguish build/test success from deployment/acceptance. Record the deployed revision and remaining blockers in this file. Never declare a work package versioned until the remote commit is confirmed. Do not commit credentials, private deployment configuration, raw operational reports or unauthorized upstream source.

Transport note: direct HTTPS push from Omega failed because noninteractive Git credentials were unavailable. The GitHub connector created the identical tree and commit; Omega fetched and aligned the development branch. This is not a change to the agreed GitHub source-of-truth workflow.
