"""Add the RAAKH development network as a read-only RPC route."""
import pathlib,sys,yaml
src,dst=map(pathlib.Path,sys.argv[1:3])
d=yaml.safe_load(src.read_text())
p=next(p for p in d['projects'] if p['id']=='main')
chain=919193
assert not any(n.get('evm',{}).get('chainId')==chain for n in p['networks'])
p['networks'].append({'architecture':'evm','evm':{'chainId':chain}})
p['upstreams'].append({'id':'raakh-devnet','type':'evm','endpoint':'http://172.26.42.10:8545','evm':{'chainId':chain},'ignoreMethods':['*'],'allowMethods':['eth_chainId','net_version','eth_blockNumber','eth_getBlockByNumber','eth_getBlockByHash','eth_getBalance','eth_getCode','eth_getTransactionCount','eth_getTransactionByHash','eth_getTransactionReceipt','eth_getLogs','eth_call']})
if '--stage' in sys.argv:
 d['server']['httpHostV4']='127.0.0.1';d['server']['httpPortV4']=14000;d['metrics']['enabled']=False
dst.write_text(yaml.safe_dump(d,sort_keys=False))
