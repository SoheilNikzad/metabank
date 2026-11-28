"""Add a read-only Polygon upstream to an existing eRPC configuration."""
import pathlib, sys, yaml, copy
src=pathlib.Path(sys.argv[1]); dst=pathlib.Path(sys.argv[2])
config=yaml.safe_load(src.read_text())
project=next(p for p in config['projects'] if p['id']=='main')
assert not any(n.get('evm',{}).get('chainId')==137 for n in project['networks']), 'Polygon already configured; inspect instead of duplicating'
project['networks'].append({'architecture':'evm','evm':{'chainId':137}})
project['upstreams'].append({'id':'polygon-publicnode','type':'evm','endpoint':'https://polygon-bor-rpc.publicnode.com','evm':{'chainId':137},'ignoreMethods':['*'],'allowMethods':['eth_chainId','net_version','eth_blockNumber','eth_syncing','eth_getBlockByNumber','eth_getBlockByHash','eth_getBalance','eth_getCode','eth_getStorageAt','eth_getTransactionCount','eth_getTransactionByHash','eth_getTransactionReceipt','eth_getLogs','eth_call','eth_estimateGas','eth_gasPrice','eth_feeHistory','eth_maxPriorityFeePerGas','web3_clientVersion']})
if '--stage' in sys.argv:
    config['server']['httpHostV4']='127.0.0.1'
    config['server']['httpPortV4']=14000
    config['metrics']['enabled']=False
dst.write_text(yaml.safe_dump(config,sort_keys=False))
