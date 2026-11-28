"""Append BSC and TRON read-only JSON-RPC networks; preserve all existing routes."""
import pathlib,sys,yaml,copy
src,dst=map(pathlib.Path,sys.argv[1:3])
d=yaml.safe_load(src.read_text())
p=next(p for p in d['projects'] if p['id']=='main')
methods=['eth_chainId','net_version','eth_blockNumber','eth_getBlockByNumber','eth_getBlockByHash','eth_getBalance','eth_getCode','eth_getTransactionCount','eth_getTransactionByHash','eth_getTransactionReceipt','eth_getLogs','eth_call']
for chain,upstreams in [(56,[('bsc-publicnode','https://bsc-rpc.publicnode.com'),('bsc-official','https://bsc-dataseed.bnbchain.org')]),(728126428,[('tron-trongrid','https://api.trongrid.io/jsonrpc')])]:
    assert not any(n.get('evm',{}).get('chainId')==chain for n in p['networks'])
    p['networks'].append({'architecture':'evm','evm':{'chainId':chain}})
    for name,url in upstreams:
        p['upstreams'].append({'id':name,'type':'evm','endpoint':url,'evm':{'chainId':chain},'ignoreMethods':['*'],'allowMethods':methods})
if '--stage' in sys.argv:
    d['server']['httpHostV4']='127.0.0.1'
    d['server']['httpPortV4']=14000
    d['metrics']['enabled']=False
dst.write_text(yaml.safe_dump(d,sort_keys=False))
