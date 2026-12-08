"""Reference webhook processor (answer key). Verifies, de-duplicates and applies deliveries to account cash."""
import json, hmac, hashlib, sqlite3, datetime as dt, sys, collections

def load_config(path): return json.load(open(path))

def verify(d, cfg):
    h = d["headers"]; ts = int(h["X-HR-Timestamp"]); rcv = dt.datetime.fromisoformat(d["received_at"].replace("Z", "+00:00"))
    if abs(rcv.timestamp() - ts) > cfg["timestamp_tolerance_seconds"]: return "STALE_TIMESTAMP"
    for s in cfg["secrets"]:
        if "valid_until" in s and rcv >= dt.datetime.fromisoformat(s["valid_until"]): continue
        if "valid_from" in s and rcv < dt.datetime.fromisoformat(s["valid_from"]): continue
        exp = "v1=" + hmac.new(s["value"].encode(), f"{ts}.{d['body']}".encode(), hashlib.sha256).hexdigest()
        if hmac.compare_digest(exp, h["X-HR-Signature"]): return None
    return "BAD_SIGNATURE"

def normalise(body):
    b = json.loads(body)
    if b.get("schema") == "2.0":
        d = dict(b["data"]); 
        for k in ("amount", "fee"):
            if k in d: d[k] = round(float(d[k]), 2)
        return dict(event_id=b["event_id"], type=b["type"], occurred_at=b["occurred_at"], data=d)
    m = {"acct": "account_id", "req": "request_id", "amt": "amount", "bene": "beneficiary_id"}
    d = {m.get(k, k): v for k, v in b["payload"].items()}
    for k in ("amount", "fee"):
        if k in d: d[k] = round(d[k] / 100, 2)
    return dict(event_id=b["id"], type=b["event"], occurred_at=dt.datetime.fromtimestamp(b["ts"], dt.timezone.utc).isoformat(), data=d)

def process(events_path, db_path, cfg_path):
    cfg = load_config(cfg_path); cash = dict(sqlite3.connect(db_path).execute("SELECT account_id, available_cash FROM accounts"))
    seen = set(); stats = collections.Counter(); status = {}; good = []
    for line in open(events_path):
        d = json.loads(line); err = verify(d, cfg)
        if err: stats[err] += 1; continue
        try: e = normalise(d["body"])
        except Exception: stats["MALFORMED_BODY"] += 1; continue
        if e["event_id"] in seen: stats["DUPLICATE"] += 1; continue
        seen.add(e["event_id"]); good.append(e)
    for e in sorted(good, key=lambda e: dt.datetime.fromisoformat(e["occurred_at"].replace("Z", "+00:00"))):
        t, x = e["type"], e["data"]; a = x.get("account_id"); stats["APPLIED"] += 1
        if t == "withdrawal.requested":
            if x["intake_status"] == "ACCEPTED": cash[a] = round(cash[a] - x["amount"], 2); status[x["request_id"]] = "PENDING"
            else: status[x["request_id"]] = "REJECTED"
        elif t == "withdrawal.released": cash[a] = round(cash[a] - x["fee"], 2); status[x["request_id"]] = "RELEASED"
        elif t == "withdrawal.cancelled": cash[a] = round(cash[a] + x["amount"], 2); status[x["request_id"]] = "CANCELLED"
        elif t == "payment.returned": cash[a] = round(cash[a] + x["amount"], 2); status[x["request_id"]] = "RETURNED"
        elif t == "deposit.posted": cash[a] = round(cash[a] + x["amount"], 2)
        elif t == "hold.placed" and x.get("request_id"): status[x["request_id"]] = "HELD"
        elif t not in ("withdrawal.approved", "contact.changed", "hold.placed"): stats["APPLIED"] -= 1; stats["IGNORED_TYPE"] += 1
    return cash, status, stats

if __name__ == "__main__":
    cash, status, stats = process(*sys.argv[1:4]); print(dict(stats))
