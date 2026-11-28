"""Set MetaBank defaults in a private build copy of the official Config source."""
from pathlib import Path
import sys
p=Path(sys.argv[1])/'config/config-ports/config-persister-redis/src/main/kotlin/co/nilin/opex/config/ports/redis/document/WebConfigDocument.kt'
s=p.read_text()
old='''            "",
            "Opex",
            "",'''
new='''            "/assets/logo/logo.svg",
            "MetaBank Exchange",
            "MetaBank Exchange",'''
if old in s:
    assert s.count(old)==1
    s=s.replace(old,new).replace('"support@opex.dev",','"",')
    p.write_text(s)
elif new not in s:
    raise SystemExit("Unexpected upstream defaults; inspect before applying")
