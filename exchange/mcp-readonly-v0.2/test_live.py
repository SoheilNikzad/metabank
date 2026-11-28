import json,sys,subprocess
p=subprocess.Popen([sys.executable,"server.py"],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
i=0
def send(method,params=None):
 global i
 i+=1
 p.stdin.write(json.dumps({"jsonrpc":"2.0","id":i,"method":method,"params":params or {}})+"\n");p.stdin.flush()
 r=json.loads(p.stdout.readline());assert r["id"]==i;return r
def call(name,args={}):
 r=send("tools/call",{"name":name,"arguments":args})["result"]
 assert not r["isError"],r
 return json.loads(r["content"][0]["text"])
try:
 assert send("initialize",{"protocolVersion":"2025-03-26"})["result"]["serverInfo"]["version"]=="0.2.0"
 print("PASS initialize",flush=True)
 assert len(send("tools/list")["result"]["tools"])==6
 print("PASS list six read-only tools",flush=True)
 for name in ("list_assets","list_markets","list_registered_chains"):
  r=call(name);assert r["count"]==len(r["items"]);print("PASS",name,"count",r["count"],flush=True)
 r=call("exchange_health");assert all(x["ok"] for x in r["checks"]),r
 print("PASS health",len(r["checks"]),"checks",flush=True)
 with open("health-live.json","w") as f:json.dump(r,f,indent=2,ensure_ascii=False)
 r=call("rpc_networks");assert len(r)==6 and all(x["ok"] for x in r),r
 print("PASS 6 actual network IDs and block heights",flush=True)
 with open("networks-live.json","w") as f:json.dump(r,f,indent=2,ensure_ascii=False)
 assert call("rpc_chain_status",{"chain_id":7686601})["chain_id"]==7686601
 print("PASS Tokenomist testnet",flush=True)
 assert "error" in send("tools/call",{"name":"place_order","arguments":{}})
 print("PASS write tool unavailable",flush=True)
 assert send("tools/call",{"name":"rpc_chain_status","arguments":{"chain_id":999}})["result"]["isError"]
 print("PASS unknown chain rejected",flush=True)
finally:
 p.stdin.close();p.wait(timeout=5)
