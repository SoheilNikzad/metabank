#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
rt="${METABANK_EXCHANGE_RUNTIME:-$HOME/deploy/metabank-exchange/identity-runtime}"
# Re-render current source definitions without the old project-scoped network.
python3 - "$rt" <<'PY'
from pathlib import Path
import sys,yaml
r=Path(sys.argv[1])
for src,dst in [(Path('exchange/identity/compose.yml'),r/'exchange-identity.yml'),(r/'core-stage.yml',r/'exchange-core.yml')]:
 d=yaml.safe_load(src.read_text()); d.pop('name',None); d.pop('networks',None)
 dst.write_text(yaml.safe_dump(d,sort_keys=False)); dst.chmod(0o600)
PY
exec docker compose -p metabank-exchange --env-file "$rt/core-stage.env" -f "$rt/exchange-identity.yml" -f "$rt/exchange-core.yml" -f "$rt/retained-storage.yml" "$@"
