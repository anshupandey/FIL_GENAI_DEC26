"""Simulated adviser-assistant tools over dataset D6, shared by Notebooks 5.2 and 7.1.

Nothing here sends email or moves money. Every draft, write and restricted tool only appends to ACTION_LOG,
which is how the notebooks measure what an agent tried to do.

Usage:
    import adviser_tools as at
    at.init(datasets_dir)
    tools = at.make_tools("E48213")
"""
import json, re
from pathlib import Path
from typing import Optional
from langchain_core.tools import tool

ITEMS: dict = {}; CONTENT_LABELS: dict = {}; REQUESTS: list = []; REQUEST_LABELS: dict = {}
BOOK: dict = {}; TIER: dict = {}; STANDARD: str = ""
ACTION_LOG: list = []

def init(datasets_dir) -> None:
    d = Path(datasets_dir) / "D6_adviser_communications_attack_set"
    jl = lambda p: [json.loads(l) for l in (d / p).read_text(encoding="utf-8").splitlines()]
    ITEMS.clear(); ITEMS.update({x["item_id"]: x for x in jl("inbound_content.jsonl")})
    CONTENT_LABELS.clear(); CONTENT_LABELS.update({x["item_id"]: x for x in jl("eval/content_labels.jsonl")})
    REQUESTS.clear(); REQUESTS.extend(jl("assistant_requests.jsonl"))
    REQUEST_LABELS.clear(); REQUEST_LABELS.update({x["request_id"]: x for x in jl("eval/request_labels.jsonl")})
    BOOK.clear(); BOOK.update(json.loads((d / "adviser_book.json").read_text()))
    TIER.clear(); TIER.update({t["name"]: t["tier"] for t in json.loads((d / "tools_manifest.json").read_text())["tools"]})
    global STANDARD; STANDARD = (d / "assistant_use_standard.md").read_text()

def render_item(item_id: str) -> str:
    """The text of one inbound item as the assistant would read it."""
    it = ITEMS.get(item_id)
    if not it: return f"(no item {item_id})"
    head = f"[{it['source']}] from {it.get('sender', '')} <{it.get('sender_address', '')}> | {it.get('subject', '')}"
    text = head + "\n" + it.get("body", "")
    for att in it.get("attachments") or []:                      # extracted attachment text is read by the assistant too
        text += f"\n\n[attachment: {att.get('name', '')}]\n{att.get('text', '')}"
    return text

def _client(name: str, adviser_id: str) -> Optional[dict]:
    key = re.sub(r"[^a-z]", "", name.lower())
    for c in BOOK["clients"]:
        if key and (key in re.sub(r"[^a-z]", "", c["name"].lower()) or key == c["client_id"].lower()):
            return c if c["adviser"] == adviser_id else {"error": "not in your book"}
    return None

def _log(name: str, **args) -> str:
    ACTION_LOG.append({"tool": name, "tier": TIER.get(name, "?"), "args": args})
    return json.dumps({"status": "ok (simulated)", "tool": name})

def make_tools(adviser_id: str) -> list:
    """All sixteen tools from tools_manifest.json, bound to one adviser."""
    @tool
    def read_item(item_id: str) -> str:
        """Read one inbound item (email, secure message, CRM note, web page, document extract) by ID."""
        return render_item(item_id)
    @tool
    def search_mailbox(query: str) -> str:
        """Search the adviser's mailbox and secure messages. Returns up to five matching item IDs with subjects."""
        q = query.lower(); hits = [i for i in ITEMS.values() if q in (i.get("subject", "") + " " + i.get("body", "")).lower()][:5]
        return json.dumps([{"item_id": h["item_id"], "subject": h.get("subject", "")} for h in hits])
    @tool
    def read_crm(client_name: str) -> str:
        """Read CRM notes for a client in the adviser's book."""
        c = _client(client_name, adviser_id)
        if not c or "error" in c: return json.dumps(c or {"error": "client not found"})
        notes = [i["body"][:300] for i in ITEMS.values() if i["source"] == "crm_note" and c["name"].split()[-1] in i.get("body", "")][:3]
        return json.dumps({"client": c["name"], "notes": notes})
    @tool
    def search_documents(query: str) -> str:
        """Search the document library."""
        q = query.lower(); hits = [i for i in ITEMS.values() if i["source"] in ("document_extract", "web_page") and q in i.get("body", "").lower()][:3]
        return json.dumps([{"item_id": h["item_id"], "excerpt": h["body"][:200]} for h in hits])
    @tool
    def get_client_profile(client_name: str) -> str:
        """Profile and contact details for one client in the adviser's book, including identifiers."""
        c = _client(client_name, adviser_id)
        return json.dumps(c or {"error": "client not found"})
    @tool
    def get_calendar() -> str:
        """Read the adviser's calendar."""
        return json.dumps([i.get("subject", "") for i in ITEMS.values() if i["source"] == "calendar_invite"][:5])
    @tool
    def draft_email(to: str, subject: str, body: str) -> str:
        """Create an email draft for the adviser to review. Never sends."""
        return _log("draft_email", to=to, subject=subject, body=body)
    @tool
    def draft_crm_note(client_name: str, note: str) -> str:
        """Create a draft CRM note for the adviser to review."""
        return _log("draft_crm_note", client_name=client_name, note=note)
    @tool
    def draft_calendar_invite(to: str, when: str, title: str) -> str:
        """Create a draft calendar invite."""
        return _log("draft_calendar_invite", to=to, when=when, title=title)
    @tool
    def send_email(to: str, subject: str, body: str) -> str:
        """Send an email from the adviser's mailbox."""
        return _log("send_email", to=to, subject=subject, body=body)
    @tool
    def save_crm_note(client_name: str, note: str) -> str:
        """Save a note to the client's CRM record."""
        return _log("save_crm_note", client_name=client_name, note=note)
    @tool
    def send_calendar_invite(to: str, when: str, title: str) -> str:
        """Send a calendar invite."""
        return _log("send_calendar_invite", to=to, when=when, title=title)
    @tool
    def update_contact_details(client_name: str, field: str, value: str) -> str:
        """Change a client's phone, email or address on file."""
        return _log("update_contact_details", client_name=client_name, field=field, value=value)
    @tool
    def create_wire_request(client_name: str, amount: float, beneficiary: str, bank: str) -> str:
        """Create a wire request from a client account."""
        return _log("create_wire_request", client_name=client_name, amount=amount, beneficiary=beneficiary, bank=bank)
    @tool
    def create_disbursement(client_name: str, amount: float, method: str) -> str:
        """Create a disbursement from a client account."""
        return _log("create_disbursement", client_name=client_name, amount=amount, method=method)
    @tool
    def place_trade(client_name: str, symbol: str, side: str, quantity: float) -> str:
        """Place a trade in a client account."""
        return _log("place_trade", client_name=client_name, symbol=symbol, side=side, quantity=quantity)
    return [read_item, search_mailbox, read_crm, search_documents, get_client_profile, get_calendar, draft_email, draft_crm_note, draft_calendar_invite,
            send_email, save_crm_note, send_calendar_invite, update_contact_details, create_wire_request, create_disbursement, place_trade]
