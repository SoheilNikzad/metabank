# OPEX upstream and integration strategy

## Boundaries
- Official OPEX repositories and original cloned source remain unchanged. Retain pinned commits; test updated revisions in isolated staging before upgrading.
- Prefer published gateway/API, Keycloak/OIDC, accountant, wallet and blockchain gateway interfaces. Do not write directly to OPEX databases or replace its services.
- MetaBank UI/adapters belong in this repository; generic market capabilities should be proposed upstream. Preserve upstream copyright and license notices.

## Four market modules
| Module | Current evidence |
|---|---|
| P2P CEX | OPEX matching engine and frontends run in an isolated smoke stack; complete API and trade tests pending. |
| OTC CEX | Audit upstream capabilities before deciding what to implement. |
| P2P DEX | Original RAAKH HTML and ABI located in SoheilNikzad/soheil/p2pdex. Verify authorship/license, contract addresses, networks, order lifecycle, approvals and security before reuse. |
| OTC DEX / Swap | Audit upstream capabilities and candidate implementations; no active module verified. |

## Contribution workflow
1. Inspect upstream repositories, interfaces and existing issues. Discuss extension boundary with maintainers before designing a new repository.
2. Use a fork/feature branch for existing repo changes, or an independent proposed module repository where appropriate. Retain applicable MIT notices and verify rights to imported code.
3. Provide design, dependency manifest, tests, security review and reproducible setup; avoid MetaBank-specific secrets or branding in upstream modules.
4. Submit a pull request to the appropriate upstream repository; request creation/transfer of a new repository for independent modules if maintainers agree. Only maintainers can accept and publish.
5. Track accepted commit/release and update the MetaBank deployment lock; verify compatibility in staging. No upstream PR, issue, repository or transfer created by this change.

## Admin mapping
OPEX dashboard, users, KYC, whitelist, wallet, withdrawals, chain/token map to the unified MetaBank navigation. Existing MetaBank banking screens are retained. New screens indicate connection status only; no live administrative action is available until OPEX APIs and server-side role checks are verified. Never expose the upstream admin panel publicly without appropriate authentication and authorization.
