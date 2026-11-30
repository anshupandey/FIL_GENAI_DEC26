"""Program 3 environment check. Run inside the activated environment:  python env_check.py

Prints PASS, WARN or FAIL for each item. WARN items are needed only for some modules.
"""
import importlib, os, shutil, sys, urllib.request

results = []
def report(status, name, detail=""):
    results.append(status)
    print(f"[{status:4}] {name}" + (f" - {detail}" if detail else ""))

def check(name, fn, optional=False):
    try:
        report("PASS", name, str(fn() or ""))
    except Exception as e:
        report("WARN" if optional else "FAIL", name, f"{type(e).__name__}: {str(e)[:160]}")

# 1. Python
check("Python 3.12", lambda: sys.version.split()[0] if sys.version_info[:2] == (3, 12) else (_ for _ in ()).throw(RuntimeError(f"found {sys.version.split()[0]}")))

# 2. Settings
try:
    from dotenv import load_dotenv
    load_dotenv()
    report("PASS", ".env loaded")
except Exception as e:
    report("FAIL", ".env loaded", str(e))
REQUIRED = ["AZURE_OPENAI_ENDPOINT", "AZURE_OPENAI_API_KEY", "AZURE_OPENAI_CHAT_DEPLOYMENT", "AZURE_OPENAI_EMBEDDING_DEPLOYMENT", "DATASETS_DIR"]
for k in REQUIRED:
    check(f"setting {k}", lambda k=k: "set" if os.getenv(k) else (_ for _ in ()).throw(RuntimeError("missing")))

# 3. Packages
MODULES = ["openai", "langchain", "langchain_openai", "langgraph", "langchain_qdrant", "qdrant_client", "rank_bm25", "sentence_transformers",
           "flashrank", "docling", "unstructured", "pytesseract", "pdf2image", "camelot", "neo4j", "langchain_neo4j", "fastapi", "fastmcp",
           "langchain_mcp_adapters", "guardrails", "deepeval", "ragas", "phoenix.otel", "openinference.instrumentation.langchain",
           "presidio_analyzer", "presidio_anonymizer", "spacy", "rdflib", "pandas", "tiktoken"]
for m in MODULES:
    check(f"import {m}", lambda m=m: getattr(importlib.import_module(m), "__version__", ""))

# 4. Azure OpenAI
def client():
    from openai import OpenAI
    ver = os.getenv("AZURE_OPENAI_API_VERSION")
    if ver:
        from openai import AzureOpenAI
        return AzureOpenAI(azure_endpoint=os.environ["AZURE_OPENAI_ENDPOINT"], api_key=os.environ["AZURE_OPENAI_API_KEY"], api_version=ver)
    return OpenAI(base_url=os.environ["AZURE_OPENAI_ENDPOINT"].rstrip("/") + "/openai/v1/", api_key=os.environ["AZURE_OPENAI_API_KEY"])

def chat(dep):
    r = client().chat.completions.create(model=dep, messages=[{"role": "user", "content": "Reply with the single word: ready"}])
    return f"{dep}: {r.choices[0].message.content.strip()[:20]}"

def embed():
    dep = os.environ["AZURE_OPENAI_EMBEDDING_DEPLOYMENT"]
    r = client().embeddings.create(model=dep, input="ping")
    return f"{dep}: {len(r.data[0].embedding)} dimensions"

check("Azure OpenAI chat deployment", lambda: chat(os.environ["AZURE_OPENAI_CHAT_DEPLOYMENT"]))
if os.getenv("AZURE_OPENAI_CHAT_MINI_DEPLOYMENT"):
    check("Azure OpenAI mini chat deployment", lambda: chat(os.environ["AZURE_OPENAI_CHAT_MINI_DEPLOYMENT"]), optional=True)
check("Azure OpenAI embedding deployment", embed)

# 5. Local stores and services
def qdrant():
    from qdrant_client import QdrantClient, models
    c = QdrantClient(":memory:")
    c.create_collection("check", vectors_config=models.VectorParams(size=4, distance=models.Distance.COSINE))
    c.upsert("check", [models.PointStruct(id=1, vector=[0.1, 0.2, 0.3, 0.4], payload={"ok": True})])
    return f"{c.count('check').count} point stored"
check("Qdrant local mode", qdrant)

def neo4j_ok():
    from neo4j import GraphDatabase
    with GraphDatabase.driver(os.getenv("NEO4J_URI", "bolt://localhost:7687"), auth=(os.getenv("NEO4J_USERNAME", "neo4j"), os.getenv("NEO4J_PASSWORD", ""))) as d:
        d.verify_connectivity()
        return d.execute_query("RETURN 1 AS ok").records[0]["ok"] and "connected"
check("Neo4j (Module 3)", neo4j_ok, optional=True)

def phoenix_ok():
    url = os.getenv("PHOENIX_COLLECTOR_ENDPOINT", "http://localhost:6006")
    return f"{url} responded {urllib.request.urlopen(url, timeout=5).status}"
check("Phoenix server (Module 6)", phoenix_ok, optional=True)

# 6. System tools
check("Tesseract OCR", lambda: str(importlib.import_module("pytesseract").get_tesseract_version()), optional=True)
check("Poppler (pdftoppm)", lambda: shutil.which("pdftoppm") or (_ for _ in ()).throw(RuntimeError("not on PATH")), optional=True)
check("Ghostscript", lambda: shutil.which("gs") or shutil.which("gswin64c") or (_ for _ in ()).throw(RuntimeError("not on PATH")), optional=True)

# 7. Local models
check("spaCy model en_core_web_lg (Module 7)", lambda: importlib.import_module("spacy").load("en_core_web_lg").meta["version"], optional=True)
def reranker():
    from sentence_transformers import CrossEncoder
    return f"score {float(CrossEncoder('BAAI/bge-reranker-base').predict([('wire cut-off', 'Same-day wire cut-off is 15:30 ET')])[0]):.2f}"
check("Reranker model BAAI/bge-reranker-base (Module 1)", reranker, optional=True)
check("tiktoken encoding", lambda: len(importlib.import_module("tiktoken").get_encoding("o200k_base").encode("hello world")), optional=True)

# 8. Datasets
EXPECTED = {"D1_compliance_policy_corpus": "document_register.csv", "D2_brokerage_service_operations": "brokerage_ops.db",
            "D3_fund_document_pack": "fund_ontology.ttl", "D4_retirement_participant_conversations": "conversation_sessions.jsonl",
            "D5_withdrawal_payment_events": "webhook_events.jsonl", "D6_adviser_communications_attack_set": "inbound_content.jsonl",
            "D7_research_assistant_traces": "agent_traces.jsonl", "D8_onboarding_suitability_capstone": "risk_scorecard.py"}
root = os.getenv("DATASETS_DIR", "/datasets")
for folder, marker in EXPECTED.items():
    check(f"dataset {folder}", lambda f=folder, m=marker: "found" if os.path.exists(os.path.join(root, f, m)) else (_ for _ in ()).throw(FileNotFoundError(os.path.join(root, f, m))))

print(f"\n{results.count('PASS')} passed, {results.count('WARN')} warnings, {results.count('FAIL')} failed")
sys.exit(1 if "FAIL" in results else 0)
