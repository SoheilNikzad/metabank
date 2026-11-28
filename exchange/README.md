# MetaBank Exchange

Blockchain Banking MCP

The source lock identifies the exact OPEX default-branch revisions. Omega is the deployment target; the MetaBank repository is the reference for deployment configuration and integration.

## Sandbox constraints

Use a dedicated Compose project, dedicated data volumes, and loopback-only published ports. Do not reuse existing accounts, secrets, wallets, or payment-provider settings. No public administrative endpoint or live financial operations. Read the pinned upstream build instructions before startup. Prebuilt images require provenance verification before they can be described as builds of the pinned source commits.

## Acceptance

Core health, web application, admin panel, test order matching, shared ID integration and API/MCP tests are separate milestones. DNS and TLS are prerequisites for public routing, not for isolated testing.
