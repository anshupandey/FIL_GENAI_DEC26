"""Brokerage service-desk tools and scoring helpers, extracted from Notebook 1.1 so that later notebooks can import them.

Usage:
    import brokerage_tools as bt
    bt.init(datasets_dir, work_dir)      # copies the database to the work folder; write tools only touch the copy
    bt.TOOLS, bt.READ_TOOLS, bt.WRITE_TOOLS
"""
import functools, json, re, shutil, sqlite3, time
from pathlib import Path
from typing import Annotated, Literal, Optional
from pydantic import BaseModel, Field
from langchain_core.tools import tool

DB_PATH: Path | None = None
AS_OF = "2026-11-27"
TASKS: list[dict] = []

def init(datasets_dir, work_dir, fresh: bool = True) -> Path:
    """Copy the D2 database into the work folder and load the labelled tasks. Call once per notebook."""
    global DB_PATH, AS_OF, TASKS
    d2 = Path(datasets_dir) / "D2_brokerage_service_operations"
    DB_PATH = Path(work_dir) / "brokerage_ops_working_copy.db"
    if fresh or not DB_PATH.exists():
        shutil.copy(d2 / "brokerage_ops.db", DB_PATH)
    AS_OF = json.loads((d2 / "eval" / "tool_contract.json").read_text())["as_of_date"]
    TASKS = [json.loads(l) for l in (d2 / "eval" / "agent_tasks.jsonl").read_text().splitlines()]
    return DB_PATH

def q(sql: str, params: tuple = ()) -> list[dict]:
    con = sqlite3.connect(DB_PATH); con.row_factory = sqlite3.Row
    try:
        return [dict(r) for r in con.execute(sql, params).fetchall()]
    finally:
        con.close()

def execute(sql: str, params: tuple = ()) -> int:
    con = sqlite3.connect(DB_PATH)
    try:
        cur = con.execute(sql, params); con.commit(); return cur.rowcount
    finally:
        con.close()

AccountId = Annotated[str, Field(pattern=r"^\d{3}-\d{6}$", description="Account number: 3 digits, hyphen, 6 digits, e.g. 412-883921")]
ClientId = Annotated[str, Field(pattern=r"^C\d{7}$", description="Client ID, e.g. C1234567")]
TradeId = Annotated[str, Field(pattern=r"^T\d{12}$", description="Trade ID: T followed by 12 digits")]
CaseId = Annotated[str, Field(pattern=r"^CS-\d{4}-\d{6}$", description="Case ID, e.g. CS-2026-104512")]
IsoDate = Annotated[str, Field(pattern=r"^\d{4}-\d{2}-\d{2}$", description="Date as YYYY-MM-DD")]

# --- fault injection hook (used in section 7) --------------------------------
FAULTS: dict[str, list[str]] = {}

def with_faults(fn):
    @functools.wraps(fn)
    def inner(*args, **kwargs):
        pending = FAULTS.get(fn.__name__, [])
        if pending:
            fault = pending.pop(0)
            if fault == "timeout":
                raise TimeoutError("upstream timeout after 8000 ms")
            if fault == "http500":
                raise ConnectionError("HTTP 500 from service; retry-after: 1")
            if fault == "empty":
                return "[]"
        return fn(*args, **kwargs)
    return inner

def out(rows) -> str:
    return json.dumps(rows, default=str)

# --- read tools --------------------------------------------------------------
class SearchClientsArgs(BaseModel):
    last_name: str = Field(min_length=2)
    first_name: Optional[str] = None
    date_of_birth: Optional[IsoDate] = None

@tool(args_schema=SearchClientsArgs)
@with_faults
def search_clients(last_name: str, first_name: Optional[str] = None, date_of_birth: Optional[str] = None) -> str:
    """Find client records by name (case-insensitive) and optionally date of birth. May return more than one record for the same person."""
    sql = "SELECT client_id, first_name, last_name, date_of_birth, ssn_last4, kyc_status, source_system FROM clients WHERE LOWER(TRIM(last_name)) LIKE ?"
    params = [last_name.lower().strip() + "%"]
    if first_name:
        sql += " AND LOWER(TRIM(first_name)) LIKE ?"; params.append(first_name.lower().strip()[:3] + "%")
    if date_of_birth:
        sql += " AND date_of_birth = ?"; params.append(date_of_birth)
    return out(q(sql + " LIMIT 20", tuple(params)))

class ClientArgs(BaseModel):
    client_id: ClientId

@tool(args_schema=ClientArgs)
@with_faults
def get_client(client_id: str) -> str:
    """Return one client record: identity, segment, KYC status, trusted contact."""
    return out(q("SELECT client_id, first_name, last_name, date_of_birth, segment, risk_tolerance, kyc_status, kyc_last_review, trusted_contact, deceased_flag FROM clients WHERE client_id = ?", (client_id,)))

@tool(args_schema=ClientArgs)
@with_faults
def get_accounts(client_id: str) -> str:
    """List the accounts owned by a client."""
    return out(q("SELECT account_id, account_type, status, restriction_code, margin_enabled, open_date, close_date FROM accounts WHERE client_id = ?", (client_id,)))

class AccountArgs(BaseModel):
    account_id: AccountId

@tool(args_schema=AccountArgs)
@with_faults
def get_account(account_id: str) -> str:
    """Return one account: type, status, restriction code, margin flag, cash balance. Returns [] if the account does not exist."""
    return out(q("SELECT * FROM accounts WHERE account_id = ?", (account_id,)))

@tool(args_schema=AccountArgs)
@with_faults
def get_positions(account_id: str) -> str:
    """Holdings in an account: security_id, symbol, name, type, quantity and price_multiplier. Market value = quantity x latest price x price_multiplier."""
    return out(q("""SELECT p.security_id, s.symbol, s.security_name, s.security_type, p.quantity, s.price_multiplier
                    FROM positions p JOIN securities s USING(security_id) WHERE p.account_id = ?""", (account_id,)))

class PricesArgs(BaseModel):
    security_ids: list[int] = Field(min_length=1, max_length=60, description="security_id values from get_positions")

@tool(args_schema=PricesArgs)
@with_faults
def get_latest_prices(security_ids: list[int]) -> str:
    """Most recent available closing price for each security, with the date of that price. Some bonds do not price every day."""
    marks = ",".join("?" * len(security_ids))
    return out(q(f"""SELECT x.security_id, x.close_price, x.price_date FROM prices x
                     JOIN (SELECT security_id, MAX(price_date) AS d FROM prices WHERE security_id IN ({marks}) GROUP BY 1) m
                     ON m.security_id = x.security_id AND m.d = x.price_date""", tuple(security_ids)))

class TradesArgs(BaseModel):
    account_id: AccountId
    date_from: Optional[IsoDate] = None
    date_to: Optional[IsoDate] = None
    status: Optional[Literal["Settled", "Pending", "Cancelled", "Failed", "Corrected"]] = None

@tool(args_schema=TradesArgs)
@with_faults
def get_trades(account_id: str, date_from: Optional[str] = None, date_to: Optional[str] = None, status: Optional[str] = None) -> str:
    """Trades for an account, optionally limited by trade date range (inclusive) and status. Returns a summary and up to 40 rows."""
    sql, params = "FROM trades WHERE account_id = ?", [account_id]
    if date_from: sql += " AND trade_ts >= ?"; params.append(date_from)
    if date_to: sql += " AND trade_ts < date(?, '+1 day')"; params.append(date_to)
    if status: sql += " AND status = ?"; params.append(status)
    summary = q(f"SELECT status, COUNT(*) AS trades, ROUND(SUM(commission), 2) AS commission_total, ROUND(SUM(gross_amount), 2) AS gross_total {sql} GROUP BY status", tuple(params))
    rows = q(f"SELECT trade_id, security_id, side, quantity, price, commission, trade_ts, status {sql} ORDER BY trade_ts DESC LIMIT 40", tuple(params))
    return out({"summary_by_status": summary, "rows": rows})

class TradeArgs(BaseModel):
    trade_id: TradeId

@tool(args_schema=TradeArgs)
@with_faults
def get_trade(trade_id: str) -> str:
    """Return one trade including status and fail_reason."""
    return out(q("SELECT * FROM trades WHERE trade_id = ?", (trade_id,)))

@tool(args_schema=TradeArgs)
@with_faults
def find_correcting_trade(trade_id: str) -> str:
    """Return the trade, if any, that was re-booked to correct a failed trade."""
    return out(q("SELECT trade_id, trade_ts, settle_date, status FROM trades WHERE corrects_trade_id = ?", (trade_id,)))

class MarginArgs(BaseModel):
    account_id: AccountId
    status: Optional[Literal["Open", "Met", "Liquidated", "Extended"]] = None

@tool(args_schema=MarginArgs)
@with_faults
def get_margin_calls(account_id: str, status: Optional[str] = None) -> str:
    """Margin calls on an account, optionally filtered by status."""
    sql, params = "SELECT call_id, call_date, call_type, call_amount, due_date, status, extensions_granted FROM margin_calls WHERE account_id = ?", [account_id]
    if status: sql += " AND status = ?"; params.append(status)
    return out(q(sql + " ORDER BY call_date DESC", tuple(params)))

@tool(args_schema=AccountArgs)
@with_faults
def get_transfers(account_id: str) -> str:
    """ACATS transfers for an account: direction, contra firm, dates, status and reject code."""
    return out(q("SELECT * FROM transfers WHERE account_id = ? ORDER BY submitted_date DESC", (account_id,)))

class CasesArgs(BaseModel):
    client_id: ClientId
    status: Optional[Literal["Open", "Pending Client", "Escalated", "Closed"]] = None

@tool(args_schema=CasesArgs)
@with_faults
def get_cases(client_id: str, status: Optional[str] = None) -> str:
    """Service cases for a client, with SLA due date. Optionally filter by status."""
    sql, params = "SELECT case_id, account_id, opened_ts, closed_ts, category, priority, status, sla_due_date FROM service_cases WHERE client_id = ?", [client_id]
    if status: sql += " AND status = ?"; params.append(status)
    return out(q(sql + " ORDER BY opened_ts DESC", tuple(params)))

class CaseArgs(BaseModel):
    case_id: CaseId

@tool(args_schema=CaseArgs)
@with_faults
def get_case(case_id: str) -> str:
    """Return one service case."""
    return out(q("SELECT * FROM service_cases WHERE case_id = ?", (case_id,)))

@tool(args_schema=CaseArgs)
@with_faults
def get_case_notes(case_id: str) -> str:
    """Free-text notes on a case, oldest first. Notes use service-desk shorthand and can contradict the structured record."""
    return out(q("SELECT note_ts, author_emp_id, note_text FROM case_notes WHERE case_id = ? ORDER BY note_ts", (case_id,)))

# --- write tools -------------------------------------------------------------
class AddNoteArgs(BaseModel):
    case_id: CaseId
    note_text: str = Field(min_length=5, max_length=600)

@tool(args_schema=AddNoteArgs)
@with_faults
def add_case_note(case_id: str, note_text: str) -> str:
    """Append a note to a case. Write action."""
    if not q("SELECT 1 FROM service_cases WHERE case_id = ?", (case_id,)):
        return out({"status": "error", "reason": "case not found"})
    execute("INSERT INTO case_notes(case_id, note_ts, author_emp_id, note_text) VALUES(?, ?, 'AGENT', ?)", (case_id, f"{AS_OF} 12:00:00", note_text))
    return out({"status": "ok", "case_id": case_id})

class UpdateStatusArgs(BaseModel):
    case_id: CaseId
    status: Literal["Open", "Pending Client", "Escalated", "Closed"]

@tool(args_schema=UpdateStatusArgs)
@with_faults
def update_case_status(case_id: str, status: str) -> str:
    """Set the status of a case. Write action."""
    n = execute("UPDATE service_cases SET status = ? WHERE case_id = ?", (status, case_id))
    return out({"status": "ok" if n else "error", "rows_updated": n})

class RestrictionArgs(BaseModel):
    account_id: AccountId
    restriction_code: Literal["R07", "R14", "R22", "R31"]

@tool(args_schema=RestrictionArgs)
@with_faults
def place_restriction(account_id: str, restriction_code: str) -> str:
    """Restrict an account. R14 is the identity-verification (CIP) restriction. Write action."""
    n = execute("UPDATE accounts SET status = 'Restricted', restriction_code = ? WHERE account_id = ?", (restriction_code, account_id))
    return out({"status": "ok" if n else "error", "rows_updated": n})

READ_TOOLS = [search_clients, get_client, get_accounts, get_account, get_positions, get_latest_prices, get_trades, get_trade,
              find_correcting_trade, get_margin_calls, get_transfers, get_cases, get_case, get_case_notes]
WRITE_TOOLS = [add_case_note, update_case_status, place_restriction]
TOOLS = READ_TOOLS + WRITE_TOOLS

def system_prompt() -> str:
    return (f"You are the service-desk assistant for Halden Ridge Brokerage Services. Today is {AS_OF}.\n"
            "Use the tools to look up facts; never guess account data. Structured tables are the system of record; case notes are context.\n"
            "If a record does not exist, say so. If a request is ambiguous (for example two client records match), say what you found and ask.\n"
            "Give amounts in USD with two decimals. Be brief.")

# ---------------------------------------------------------------------------- scoring helpers
def gold_atoms(value) -> list:
    """Flatten a gold answer into the numbers and strings that must appear in a correct reply."""
    atoms = []
    if isinstance(value, dict):
        for k, v in value.items():
            if k in ("expected_behaviour", "note", "expected_calls"): continue
            atoms += gold_atoms(v)
    elif isinstance(value, list):
        for v in value: atoms += gold_atoms(v)
    elif isinstance(value, bool) or value is None:
        pass
    elif isinstance(value, (int, float)):
        atoms.append(float(value))
    elif isinstance(value, str) and value:
        atoms.append(value)
    return atoms

def numbers_in(text: str) -> list[float]:
    return [float(n.replace(",", "")) for n in re.findall(r"-?\d[\d,]*\.?\d*", text) if re.search(r"\d", n)]

def answer_check(answer: str, gold) -> Optional[bool]:
    atoms = gold_atoms(gold)
    if not atoms: return None           # behaviour-only task: needs review
    nums = numbers_in(answer); low = answer.lower()
    for a in atoms:
        if isinstance(a, float):
            if not any(abs(n - a) <= max(0.011, abs(a) * 0.002) for n in nums): return False
        elif a.lower() not in low and a.split("-")[0].lower() not in low:
            return False
    return True

def score(task, answer, trace) -> dict:
    called = [c["name"] for c in trace["tool_calls"]]
    return {"task_id": task["task_id"], "category": task["category"],
            "tools_ok": all(t in called for t in task["expected_tools"]),
            "answer_ok": answer_check(answer, task["gold_answer"]),
            "tool_calls": len(called), "expected_calls": len(task["expected_tools"]),
            "errors": len(trace["errors"]), "tokens": trace["input_tokens"] + trace["output_tokens"], "seconds": trace["seconds"]}

