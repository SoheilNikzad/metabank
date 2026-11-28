#!/usr/bin/env python3
"""Private read-only MetaBank MCP, stdio JSON-RPC, no credentials or write tools."""
import json, sys, subprocess, urllib.request, datetime
from concurrent.futures import ThreadPoolExecutor

CORE_NETWORK="metabank-opex-core_default"
SERVICES={
 "exchange_api":"metabank-exchange-api-1",
 "bc_gateway":"metabank-exchange-bc-gateway-1",
 "scanner":"metabank-exchange-scanner-probe-scanner-1",
 "config":"metabank-exchange-config-config-1",
}
CHAINS={919193:"RAAKH Devnet",7686601:"Tokenomist Testnet",7686600:"Tokenomist Mainnet",728126428:"TRON",56:"BNB Smart Chain",137:"Polygon"}
HTTP=urllib.request.build_opener(urllib.request.ProxyHandler({}))
def fetch(url, payload=None):
 data=None if payload is None else json.dumps(payload).encode()
 req=urllib.request.Request(url,data=data,headers={"Content-Type":"application/json","Accept":"application/json"})
 with HTTP.open(req,timeout=5) as response:
  raw=response.read(2_000_001)
  if len(raw)>2_000_000: raise ValueError("response too large")
  return json.loads(raw)
def service_url(service,path):
 value=subprocess.check_output(["docker","inspect","--format","{{json .NetworkSettings.Networks}}",SERVICES[service]],text=True,timeout=5)
 ip=json.loads(value)[CORE_NETWORK]["IPAddress"]
 if not ip: raise ValueError("service has no internal IP")
 return "http://"+ip+":8080"+path
def market(path):
 value=fetch(service_url("exchange_api","/opex/v1/market/"+path))
 if not isinstance(value,list): raise ValueError("unexpected market response")
 return {"count":len(value),"items":value}
def rpc(chain,method):
 response=fetch("http://127.0.0.1:4000/main/evm/"+str(chain),{"jsonrpc":"2.0","id":1,"method":method,"params":[]})
 if "error" in response: raise ValueError("RPC rejected "+method)
 return int(response["result"],16)
def chain_status(chain):
 if type(chain) is not int or chain not in CHAINS: raise ValueError("unsupported chain ID")
 actual=rpc(chain,"eth_chainId")
 if actual!=chain: raise ValueError("chain ID mismatch")
 return {"name":CHAINS[chain],"chain_id":actual,"block_number":rpc(chain,"eth_blockNumber"),"scope":"read-only RPC; not exchange registration"}
def check(name,func):
 try: return {"component":name,"ok":True,"result":func()}
 except Exception as exc: return {"component":name,"ok":False,"error":type(exc).__name__+": "+str(exc)}
def health():
 jobs=[
  ("exchange_api",lambda:fetch(service_url("exchange_api","/actuator/health"))),
  ("bc_gateway",lambda:fetch(service_url("bc_gateway","/actuator/health"))),
  ("scanner_read_probe",lambda:{"block_number":fetch(service_url("scanner","/block-number"))}),
  ("config",lambda:{"title":fetch(service_url("exchange_api","/opex/v1/web/config"))["title"]}),
  ("rpc",lambda:fetch("http://127.0.0.1:4000/")),
  ("registered_chains",lambda:market("chain")),
  ("registered_assets",lambda:market("currency")),
  ("registered_pairs",lambda:market("pair")),
 ]
 with ThreadPoolExecutor(max_workers=8) as pool:
  rows=list(pool.map(lambda j:check(*j),jobs))
 for row in rows:
  r=row.get("result")
  if isinstance(r,dict) and "status" in r and r["status"]!="UP": row["ok"]=False
  if row["component"]=="rpc" and isinstance(r,dict):
   observed={int(x["id"].split(":")[-1]):x.get("state") for x in r.get("main",[])}
   row["ok"]=all(observed.get(c)=="OK" for c in CHAINS)
 return {"observed_at":datetime.datetime.now(datetime.timezone.utc).isoformat(),"checks":rows,"scope":"private read-only staging; empty registry is not trading readiness"}
def all_chains():
 with ThreadPoolExecutor(max_workers=6) as pool:
  return list(pool.map(lambda c:check(CHAINS[c],lambda:chain_status(c)),CHAINS))
EMPTY={"type":"object","properties":{},"additionalProperties":False}
TOOLS={
 "exchange_health":("Live Exchange, gateway, config, scanner and registry status",EMPTY,lambda a:health()),
 "list_assets":("List actual registered exchange assets",EMPTY,lambda a:market("currency")),
 "list_markets":("List actual trading pairs",EMPTY,lambda a:market("pair")),
 "list_registered_chains":("List exchange chain registry (not eRPC catalog)",EMPTY,lambda a:market("chain")),
 "rpc_networks":("Read actual chain ID and block height for six allowed networks",EMPTY,lambda a:all_chains()),
 "rpc_chain_status":("Read chain ID and height for one allowed network",{"type":"object","properties":{"chain_id":{"type":"integer","enum":list(CHAINS)}},"required":["chain_id"],"additionalProperties":False},lambda a:chain_status(a["chain_id"])),
}
def handle(req):
 if not isinstance(req,dict): return None
 method=req.get("method"); ident=req.get("id")
 if "id" not in req: return None
 def result(v): return {"jsonrpc":"2.0","id":ident,"result":v}
 def error(c,m): return {"jsonrpc":"2.0","id":ident,"error":{"code":c,"message":m}}
 if req.get("jsonrpc")!="2.0": return error(-32600,"Invalid request")
 p=req.get("params",{})
 if method=="initialize":
  version=p.get("protocolVersion")
  return result({"protocolVersion":"2025-03-26","capabilities":{"tools":{}},"serverInfo":{"name":"metabank-exchange-readonly","version":"0.2.0"}})
 if method=="ping": return result({})
 if method=="tools/list": return result({"tools":[{"name":n,"description":v[0],"inputSchema":v[1],"annotations":{"readOnlyHint":True,"destructiveHint":False,"idempotentHint":True,"openWorldHint":False}} for n,v in TOOLS.items()]})
 if method=="tools/call":
  n=p.get("name"); a=p.get("arguments",{})
  if n not in TOOLS: return error(-32602,"Unknown tool")
  try:
   if not isinstance(a,dict) or set(a)!=({"chain_id"} if n=="rpc_chain_status" else set()): raise ValueError("Invalid arguments")
   value=TOOLS[n][2](a)
   return result({"content":[{"type":"text","text":json.dumps(value,ensure_ascii=False)}],"isError":False})
  except Exception as exc:
   return result({"content":[{"type":"text","text":type(exc).__name__+": "+str(exc)}],"isError":True})
 return error(-32601,"Method not found")
def main():
 for line in sys.stdin:
  try:
   req=json.loads(line); response=handle(req)
  except Exception: response={"jsonrpc":"2.0","id":None,"error":{"code":-32700,"message":"Invalid input"}}
  if response is not None: print(json.dumps(response,ensure_ascii=False),flush=True)
if __name__=="__main__": main()
