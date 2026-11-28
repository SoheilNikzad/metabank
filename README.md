# MetaBank

Blockchain Banking MCP

Canonical source repository: SoheilNikzad/metabank.

The V3 demo was imported from SoheilNikzad/soheil at commit 3774034fa72572c11675fa8ce814fbff5ba3a0eb. The initial import preserves its tree; the subsequent deployment change adapts the PWA scope to its new relative location.

## Architecture
- metabank.money — product website
- app.metabank.money — banking interface
- admin.metabank.money — unified administration (preview only)
- exchange.metabank.money — MetaBank Exchange, powered by OPEX (planned sandbox)
- id.metabank.money — identity
- cid.metabank.money — Crypto ID (planned; separate from ID; integration to be defined)
- demo.metabank.money — simulated demo
- mcp.metabank.money — MCP server
- api.metabank.money — API
- explorer.metabank.money — blockchain explorer
- docs.metabank.money — documentation

Static site and demo: GitHub Pages. Runtime deployment target: Omega. DNS: Cloudflare. Planned endpoints are not represented as operational.

The current demo uses simulated data and does not execute real financial transactions.

## Product interface
The public portal, ID and APP are separate paths in the current GitHub Pages preview: /, /id/, /app/. The original /demo/ remains the historical testing route. Outfit and Vazirmatn are locally hosted. The ID flow uses only known sample credentials and tab-scoped browser session storage; it is not secure authentication or cross-domain SSO. Actual identity, OIDC, DNS and custom-domain routing are pending.

## Exchange and administration
Four market modules: P2P CEX, OTC CEX, P2P DEX, OTC DEX (Swap). OPEX is the intended common upstream; missing capabilities are candidates for upstream contributions, not claimed as official modules. OPEX remains an independent service architecture. The /admin/ preview shares the ID sample flow and combines menu navigation; it is not real authentication or access to live OPEX data. See exchange/UPSTREAM.md.
