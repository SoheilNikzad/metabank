import json, os, sys
from pathlib import Path
from server import health, all_chains
r=health(); r['networks']=all_chains()
r['connectivity_ok']=all(x['ok'] for x in r['checks']+r['networks'])
counts={x['component']:x.get('result',{}).get('count') for x in r['checks'] if x['component'].startswith('registered_')}
r['registry_counts']=counts
r['trading_ready']=False
r['trading_readiness_reason']='Authorized end-to-end account, asset, settlement and order acceptance tests not completed.'
p=Path(__file__).parent/'operational-status.json'; tmp=p.with_suffix('.tmp'); tmp.write_text(json.dumps(r,ensure_ascii=False,indent=2)); os.chmod(tmp,0o600); tmp.replace(p)
print(json.dumps({'connectivity_ok':r['connectivity_ok'],'registry_counts':counts,'trading_ready':False,'report':str(p)},ensure_ascii=False))
sys.exit(0 if r['connectivity_ok'] else 1)
