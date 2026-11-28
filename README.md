# MetaBank

Blockchain Banking MCP

Canonical source repository: SoheilNikzad/metabank.

The V3 demo was imported from SoheilNikzad/soheil at commit 3774034fa72572c11675fa8ce814fbff5ba3a0eb. The initial import preserves its tree; the subsequent deployment change adapts the PWA scope to its new relative location.

## Architecture
- metabank.money — product website
- app.metabank.money — banking interface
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
