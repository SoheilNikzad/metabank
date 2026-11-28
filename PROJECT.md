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
| MB-08 | ID service | Partial — separate ID and APP preview published; sample login, logout and tab session verified; real authentication and cross-domain SSO pending |
| MB-09 | MCP deployment | Pending recovery and validation of V0.1 |
| MB-10 | API and eRPC integration | Planned |
| MB-11 | Explorer | Planned |
| MB-12 | Integration and operational tests | Planned |
| MB-13 | Technical documentation | Planned |
| MB-14 | Pitch deck 0.9.5 | Planned |
| MB-15 | Crypto ID (CID) service | Planned; architecture entry added |
| MB-16 | Pin OPEX sources and prepare deployment | Complete — all three official revisions cloned and verified; sandbox Compose validated |
| MB-17 | Deploy OPEX core, web application and admin panel on Omega | Partial — seven isolated containers running; matching engine healthy, both frontend HTTP checks passed; full core and pinned-source builds pending |
| MB-18 | Integrate Exchange with ID, accounting and MetaBank services | Planned |
| MB-19 | Sandbox trading tests and API/MCP integration | Planned |

The CID service is distinct from `id.metabank.money`. No DNS or service activation for CID is claimed.

Browser verification: published revision `ac01a92f651678858f2f094578b1b1f76eb0d818`. A mobile market-width overflow was corrected and the published revision passed all five mobile navigation checks with zero runtime and HTTP errors. Demo functionality remains simulated.

Exchange endpoint: `exchange.metabank.money`. No real assets, payment integrations, production accounts or public admin exposure.

UI verification: published revision `93fc94276a0e41be5d23fc15c5766f9f2799e3c9`. Separate public portal, ID and APP; locally hosted Outfit and Vazirmatn. Chromium checks on the published site passed for the mobile portal and product grid, five mobile navigation tabs, business workspace and session reload, logout, desktop admin, simulated transfer, and Exchange/registration/recovery status pages. Some combined test runs timed out; targeted reruns passed. Real registration, recovery, SSO and custom-domain routing remain pending. V3 testing route retained. Exchange deployment unchanged.
