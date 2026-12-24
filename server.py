#!/usr/bin/env python3
"""Digital Product Launch Auditor — MCP server (zero dependencies).

Transport: stdio JSON-RPC only (newline-delimited), for MCPize / Claude
Desktop / Cursor. stdout is reserved for protocol messages; never print
logs there. Any PORT environment variable set by the host is ignored on
purpose — switching to HTTP under a stdio host breaks the handshake.
"""
import json, os, sys

# `data.py` sits next to this file; make the import work no matter which
# working directory the host launches the server from.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import PLATFORMS, as_dict, CHECKED

ALL = [as_dict(t) for t in PLATFORMS]
BY_NAME = {p["name"].lower(): p for p in ALL}

def find(name):
    if not name: return None
    n = str(name).strip().lower()
    if n in BY_NAME: return BY_NAME[n]
    for p in ALL:
        if n in p["name"].lower() or p["name"].lower() in n: return p
    return None

def net(p, price, sales=1):
    gross = price * sales
    fees = gross * p["fee_pct"]/100 + p["fixed_fee_usd"]*sales
    return round(gross,2), round(fees,2), round(gross-fees,2)

# ---------- tools ----------
def recommend_marketplaces(a):
    cat = (a.get("product_type") or "").lower()
    ai = bool(a.get("ai_generated", True))
    method = (a.get("payout_method") or "").lower()
    korea = a.get("seller_country","KR").upper() in ("KR","KOREA","SOUTH KOREA")
    out, blocked = [], []
    for p in ALL:
        if cat and cat not in p["categories"] and not any(cat in c or c in cat for c in p["categories"]):
            continue
        if ai and p["ai_policy"] == "banned":
            blocked.append({"name":p["name"],"reason":"AI content banned/restricted: "+p["ai_note"]}); continue
        if method and not any(method in m.lower() for m in p["payout_methods"]):
            blocked.append({"name":p["name"],"reason":f"No {method} payout (has {', '.join(p['payout_methods'])})"}); continue
        if korea and not p["korea_seller_ok"]:
            blocked.append({"name":p["name"],"reason":"Korea sellers not supported"}); continue
        score = 100 - p["fee_pct"] - (10 if p["payout_min_usd"]>=50 else 0) - (15 if p["ai_policy"]=="restricted" else 0)
        out.append({**{k:p[k] for k in ("name","fee_pct","fixed_fee_usd","payout_min_usd","payout_methods","ai_policy","ai_note","notes","source")},"score":round(score,1)})
    out.sort(key=lambda x:-x["score"])
    return {"product_type":cat or "any","ai_generated":ai,"checked":CHECKED,
            "recommended":out[:10],"blocked":blocked,
            "warning":"Fees are planning estimates checked "+CHECKED+"; re-verify on the source page before listing."}

def net_payout_calculator(a):
    p = find(a.get("platform"))
    if not p: return {"error":"Unknown platform","known":[x["name"] for x in ALL]}
    price = float(a.get("price_usd", 9.99)); sales = int(a.get("sales",1))
    gross, fees, take = net(p, price, sales)
    per_sale = net(p, price, 1)[2]
    to_min = None
    if p["payout_min_usd"] and per_sale > 0:
        import math; to_min = max(0, math.ceil(p["payout_min_usd"]/per_sale) - sales)
    return {"platform":p["name"],"price_usd":price,"sales":sales,"gross_usd":gross,
            "platform_fees_usd":fees,"you_keep_usd":take,"you_keep_per_sale_usd":per_sale,
            "payout_min_usd":p["payout_min_usd"],"more_sales_to_first_payout":to_min,
            "payout_methods":p["payout_methods"],"checked":CHECKED,"fee_is_estimate":True,"source":p["source"]}

CHECKLISTS = {
 "default":["Original files only — no copied/IP/trademark material","Cover/thumbnail at marketplace size, readable at thumbnail scale","Title with buyer keywords first, no keyword stuffing","Description: what it is, file formats, sizes, license, what is NOT included","Price sanity check vs top sellers in the category","AI disclosure set exactly as the platform requires","Payout method connected and tax form done before first sale"],
 "sticker":["Transparent PNG, clean cut edges, no white halo","Consistent character/style across the set","Main image showing the full set","No text baked in unless the market expects it"],
 "3d":["Game-ready formats (FBX/GLB/OBJ) + textures included","Poly count, UV, rig/animation stated honestly","Renders from the actual files, not concept art","AI-generated flag set if required"],
 "template":["Editable source file + PDF preview","Fonts listed with download links / license","Works without paid add-ons, or say so upfront"],
 "ebook":["Cover at required size, table of contents","AI disclosure at publish step","Sample/preview pages enabled"],
}
def listing_checklist(a):
    p = find(a.get("platform"))
    if not p: return {"error":"Unknown platform","known":[x["name"] for x in ALL]}
    items = list(CHECKLISTS["default"])
    for c in p["categories"]:
        for k,v in CHECKLISTS.items():
            if k in c: items += [x for x in v if x not in items]
    return {"platform":p["name"],"ai_policy":p["ai_policy"],"ai_note":p["ai_note"],
            "fee_pct_estimate":p["fee_pct"],"payout_min_usd":p["payout_min_usd"],
            "payout_methods":p["payout_methods"],"platform_notes":p["notes"],
            "checklist":items,"checked":CHECKED,"source":p["source"]}

def ai_policy_lookup(a):
    name = a.get("platform")
    if name:
        p = find(name)
        if not p: return {"error":"Unknown platform","known":[x["name"] for x in ALL]}
        return {k:p[k] for k in ("name","ai_policy","ai_note","source","checked")}
    return {"checked":CHECKED,"policies":[{k:p[k] for k in ("name","ai_policy","ai_note")} for p in ALL]}

def compare_platforms(a):
    names = a.get("platforms") or []
    price = float(a.get("price_usd",9.99)); sales = int(a.get("sales",10))
    rows=[]
    for n in names:
        p=find(n)
        if not p: rows.append({"platform":n,"error":"unknown"}); continue
        g,f,t = net(p,price,sales)
        rows.append({"platform":p["name"],"fee_pct":p["fee_pct"],"you_keep_usd":t,
                     "payout_min_usd":p["payout_min_usd"],"payout_methods":p["payout_methods"],
                     "ai_policy":p["ai_policy"],"notes":p["notes"]})
    rows.sort(key=lambda r:-r.get("you_keep_usd",-1))
    return {"price_usd":price,"sales":sales,"ranked_by_you_keep":rows,"checked":CHECKED,
            "warning":"Lowest fee is not always best — traffic and buyer fit decide sales. See notes."}

TOOLS = {
 "recommend_marketplaces":(recommend_marketplaces,"Where can I sell this digital product? Filters 40 marketplaces by product type, AI use, payout method and seller country; returns ranked matches plus blocked platforms with reasons.",
   {"type":"object","properties":{"product_type":{"type":"string","description":"e.g. sticker, planner, 3d, template, ebook, beat, overlay, api, pod, game-asset"},"ai_generated":{"type":"boolean","default":True},"payout_method":{"type":"string","description":"e.g. PayPal, bank, Stripe"},"seller_country":{"type":"string","default":"KR"}}}),
 "net_payout_calculator":(net_payout_calculator,"After platform fees, what do I actually keep? And how many sales until the first payout minimum?",
   {"type":"object","properties":{"platform":{"type":"string"},"price_usd":{"type":"number"},"sales":{"type":"integer","default":1}},"required":["platform","price_usd"]}),
 "listing_checklist":(listing_checklist,"Pre-publish checklist for a platform: AI disclosure, payout, file/format and listing requirements that get listings rejected.",
   {"type":"object","properties":{"platform":{"type":"string"}},"required":["platform"]}),
 "ai_policy_lookup":(ai_policy_lookup,"Is AI-generated content allowed here, and how must it be disclosed? One platform or all 40.",
   {"type":"object","properties":{"platform":{"type":"string","description":"Omit for all platforms"}}}),
 "compare_platforms":(compare_platforms,"Compare platforms head-to-head at a price: who keeps most, payout minimums, AI policy, traffic notes.",
   {"type":"object","properties":{"platforms":{"type":"array","items":{"type":"string"}},"price_usd":{"type":"number"},"sales":{"type":"integer","default":10}},"required":["platforms"]}),
}

# ---------- MCP JSON-RPC ----------
def handle(req):
    method, rid, params = req.get("method"), req.get("id"), req.get("params") or {}
    if method == "initialize":
        return {"jsonrpc":"2.0","id":rid,"result":{"protocolVersion":params.get("protocolVersion","2024-11-05"),
          "capabilities":{"tools":{}},"serverInfo":{"name":"digital-product-launch-auditor","version":"1.0.0"}}}
    if method is None or str(method).startswith("notifications/"): return None
    if method == "ping": return {"jsonrpc":"2.0","id":rid,"result":{}}
    if method == "resources/list": return {"jsonrpc":"2.0","id":rid,"result":{"resources":[]}}
    if method == "resources/templates/list": return {"jsonrpc":"2.0","id":rid,"result":{"resourceTemplates":[]}}
    if method == "prompts/list": return {"jsonrpc":"2.0","id":rid,"result":{"prompts":[]}}
    if method == "tools/list":
        return {"jsonrpc":"2.0","id":rid,"result":{"tools":[
          {"name":n,"description":d,"inputSchema":s} for n,(_,d,s) in TOOLS.items()]}}
    if method == "tools/call":
        name = params.get("name"); args = params.get("arguments") or {}
        if name not in TOOLS:
            return {"jsonrpc":"2.0","id":rid,"error":{"code":-32602,"message":f"Unknown tool {name}"}}
        try: result = TOOLS[name][0](args)
        except Exception as e: result = {"error":str(e)}
        return {"jsonrpc":"2.0","id":rid,"result":{"content":[{"type":"text","text":json.dumps(result,ensure_ascii=False,indent=2)}],
                "isError": bool(isinstance(result,dict) and result.get("error"))}}
    return {"jsonrpc":"2.0","id":rid,"error":{"code":-32601,"message":f"Method not found {method}"}}

def stdio():
    """Serve MCP over stdin/stdout: one JSON-RPC message per line."""
    try:
        sys.stdin.reconfigure(encoding="utf-8", errors="replace")
        sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    except Exception:
        pass
    out = sys.stdout
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except Exception:
            resp = {"jsonrpc": "2.0", "id": None,
                    "error": {"code": -32700, "message": "Parse error"}}
            out.write(json.dumps(resp, ensure_ascii=False) + "\n")
            out.flush()
            continue
        # Batch payloads are not part of MCP stdio, but answer each entry
        # instead of dying if a client sends one.
        requests = req if isinstance(req, list) else [req]
        for item in requests:
            if not isinstance(item, dict):
                continue
            try:
                resp = handle(item)
            except Exception as e:  # keep the server alive on a bad call
                print(f"launch-auditor: {e}", file=sys.stderr, flush=True)
                resp = {"jsonrpc": "2.0", "id": item.get("id"),
                        "error": {"code": -32603, "message": str(e)}}
            if resp is not None:
                try:
                    out.write(json.dumps(resp, ensure_ascii=False) + "\n")
                    out.flush()
                except (BrokenPipeError, OSError):
                    return

def main():
    stdio()

if __name__ == "__main__":
    main()
