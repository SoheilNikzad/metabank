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

Static site and demo: Cloudflare Pages (`metabank-money`) at https://metabank.money and https://www.metabank.money. The GitHub Pages preview remains available. Runtime deployment target: Omega. DNS: Cloudflare. Planned subdomain endpoints are not represented as operational.

The current demo uses simulated data and does not execute real financial transactions.

## Product interface
The public portal, ID and APP are separate paths in the current GitHub Pages preview: /, /id/, /app/. The original /demo/ remains the historical testing route. Outfit and Vazirmatn are locally hosted. The ID flow uses only known sample credentials and tab-scoped browser session storage; it is not secure authentication or cross-domain SSO. Actual identity, OIDC and separate subdomain routing are pending. The main custom domain and HTTPS are active.

## Exchange and administration
Four market modules: P2P CEX, OTC CEX, P2P DEX, OTC DEX (Swap). OPEX is the intended common upstream; missing capabilities are candidates for upstream contributions, not claimed as official modules. OPEX remains an independent service architecture. The /admin/ preview shares the ID sample flow and combines menu navigation; it is not real authentication or access to live OPEX data. See exchange/UPSTREAM.md.

## Production hosting

Published on 2026-12-01 using Cloudflare Pages Direct Upload, from source commit `38ea30de3218094a9365457b9ca191bb9eff9213` (39 static files).

- Pages project: `metabank-money`; fallback URL: https://metabank-money.pages.dev.
- Custom domains: `metabank.money` and `www.metabank.money`; both have active certificate validation.
- DNS: proxied CNAME records for `@` and `www`, targeting `metabank-money.pages.dev`.
- Public asset set: `index.html`, `ui/`, `id/`, `app/`, `admin/`, `demo/`, `p2p/`, `service/`; Markdown documents and exchange infrastructure files are excluded.
- Updates are deployed explicitly with Wrangler after preparing this public asset set; repository pushes do not automatically update Cloudflare Pages.
- Deployment command: `npx wrangler pages deploy <public-directory> --project-name metabank-money --branch main --commit-hash <source-commit>`.

Publishing the frontend does not activate the planned backend services or replace the sample sign-in with real authentication.
