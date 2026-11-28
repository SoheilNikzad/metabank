# Omega — OPEX smoke test

2026-11-28

Seven containers running in dedicated internal Docker network: three Kafka brokers, Redis, matching engine, web app and admin panel. Redis PING returned PONG, matching-engine Docker health reported healthy, and both Nginx frontends returned HTTP 200 at their internal container addresses. No host port was published in the internal network. Existing Omega containers remained running. No order, login, payment, or wallet integration has been tested. No connection to real assets. The full API, accounting, identity and other core services have not been deployed in this smoke test. The official images have no verified link to the pinned source revisions. The pinned source builds are still pending.

## Images actually downloaded

- kafka: `ghcr.io/opexdev/kafka@sha256:f44e3e9b6b1eed221dd9a2ed2363d652d71402a945a4051974aca97af9f0ada3`
- matching-engine: `ghcr.io/opexdev/matching-engine@sha256:876a9627210ea798be2a0f2b8e592fc17cd0f4125f2240de9cbd690c4d63ee65`
- web-app: `ghcr.io/opexdev/web-app@sha256:d48d2681f52334760f67b6508bc51bb931d11875740f25b118c5a4610b088d37`
- admin-panel: `ghcr.io/opexdev/admin-panel@sha256:5dd4e9efa56cac245075bb67d89f1bb0caa7ab1e1d87942d96ef162b2fe7c591`
- redis: `redis@sha256:7f7d30b7fdd09467bac58198a1f166dd69789d348d4fe859cccb20e0cf287fbe`
