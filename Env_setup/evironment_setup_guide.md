# Program 3: Environment Setup Guide

Nov 30, 2026 · @Anshu Pandey

Setup for participant machines for Program 3: Generative AI Development. Complete every step and run the environment check at least one week before Day 1.

## 1. Machine requirements

| Item | Minimum | Recommended |
| --- | --- | --- |
| Operating system | Windows 11, macOS 14 or Ubuntu 22.04 | Same |
| CPU | 4 cores | 8 cores |
| Memory | 16 GB | 32 GB |
| Free disk space | 25 GB | 40 GB |
| GPU | Not needed | Not needed |
| Rights | Able to install software, or have IT install the items in section 2 | Local administrator |

Document parsing (Module 3) and the reranker (Module 1) run on CPU and are the heaviest steps. On a 16 GB machine they work but are slow; close other applications.

## 2. System software

Install these before creating the Python environment. All must be on the system PATH.

| Software | Version | Needed for | Notes |
| --- | --- | --- | --- |
| Python | 3.12.x (64-bit) | Everything | Not 3.13 or 3.14: several packages cap below 3.14 and the set was resolved on 3.12. |
| Git | Any recent | Getting the notebooks |  |
| Tesseract OCR | 5.x with English data | Module 3 and capstone (scanned documents) | On Windows, add the install folder to PATH. |
| Poppler | Any recent | Module 3 (PDF pages to images) | Provides `pdftoppm`. |
| Ghostscript | 10.x | Module 3 (table extraction with Camelot) |  |
| Neo4j | 5.x Community | Module 3 | Neo4j Desktop, or Docker. See section 5. |
| Docker Desktop | Optional | Neo4j and Phoenix as containers | Only if permitted on client machines. A no-Docker route is given for both. |
| Visual Studio Code | Optional | Editing and running notebooks | JupyterLab is installed with the Python packages either way. |

On Windows, enable long path support (Group Policy or registry `LongPathsEnabled`), because some package paths exceed 260 characters.

## 3. Python environment

Create one virtual environment for the whole programme. The three files referred to here (`requirements.txt`, `.env.example`, `env_check.py`) are supplied with this guide.

Windows (PowerShell):

```powershell
py -3.12 -m venv C:\genai-p3\.venv
C:\genai-p3\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m spacy download en_core_web_lg
python -m ipykernel install --user --name genai-p3 --display-name "GenAI Program 3"
```

macOS or Linux:

```bash
python3.12 -m venv ~/genai-p3/.venv
source ~/genai-p3/.venv/bin/activate
python -m pip install --upgrade pip
# Linux only: install the CPU build of PyTorch first to avoid a multi-gigabyte GPU download
pip install torch==2.15.0 --index-url https://download.pytorch.org/whl/cpu
pip install -r requirements.txt
python -m spacy download en_core_web_lg
python -m ipykernel install --user --name genai-p3 --display-name "GenAI Program 3"
```

The install downloads roughly 400 packages and takes 10 to 25 minutes. In every notebook, select the kernel "GenAI Program 3".

## 4. Packages

These are the direct dependencies in `requirements.txt`. The versions were resolved together on 30 November 2026.

| Purpose | Package | Version |
| --- | --- | --- |
| Core and Azure OpenAI | `python-dotenv` | 1.2.4 |
|  | `openai` | 2.54.0 |
|  | `pydantic` | 2.14.4 |
|  | `tiktoken` | 0.14.0 |
|  | `tenacity` | 9.2.1 |
|  | `httpx` | 0.29.0 |
| LangChain and LangGraph | `langchain` | 1.5.2 |
|  | `langchain-core` | 1.8.5 |
|  | `langchain-openai` | 1.8.5 |
|  | `langchain-community` | 0.4.2 |
|  | `langgraph` | 1.2.24 |
|  | `langgraph-checkpoint-sqlite` | 3.1.3 |
| Retrieval (Modules 1 and 2) | `langchain-qdrant` | 1.2.0 |
|  | `qdrant-client` | 1.15.1 |
|  | `rank-bm25` | 0.2.2 |
|  | `sentence-transformers` | 6.3.0 |
|  | `flashrank` | 0.2.10 |
|  | `rdflib` | 7.6.0 |
| Document loading and parsing (Modules 1 and 3) | `pypdf` | 6.21.4 |
|  | `pdfplumber` | 0.11.11 |
|  | `python-docx` | 1.2.0 |
|  | `beautifulsoup4` | 4.15.0 |
|  | `lxml` | 6.2.1 |
|  | `docling` | 2.154.0 |
|  | `unstructured[pdf,docx]` | 0.27.38 |
|  | `pytesseract` | 0.3.13 |
|  | `pdf2image` | 1.17.1 |
|  | `camelot-py` | 2.2.0 |
| Knowledge graph (Module 3) | `neo4j` | 6.4.1 |
|  | `langchain-neo4j` | 0.11.0 |
| Agents, webhooks and MCP (Modules 4 and 5) | `fastapi` | 0.165.0 |
|  | `uvicorn` | 0.55.0 |
|  | `fastmcp` | 4.2.6 |
|  | `mcp` | 2.3.0 |
|  | `langchain-mcp-adapters` | 0.3.1 |
|  | `guardrails-ai` | 0.11.0 |
| Evaluation and observability (Module 6) | `deepeval` | 4.3.6 |
|  | `ragas` | 0.4.4 |
|  | `arize-phoenix-otel` | 0.17.3 |
|  | `arize-phoenix-client` | 3.8.0 |
|  | `openinference-instrumentation-langchain` | 0.1.90 |
|  | `opentelemetry-sdk` | 1.45.2 |
|  | `opentelemetry-exporter-otlp` | 1.45.2 |
|  | `pytest` | 9.2.0 |
|  | `scikit-learn` | 1.9.1 |
| Security and privacy (Module 7) | `presidio-analyzer` | 2.2.366 |
|  | `presidio-anonymizer` | 2.2.366 |
|  | `spacy` | 3.8.18 |
| Module 8 and general | `python-frontmatter` | 1.3.0 |
|  | `pandas` | 3.1.1 |
|  | `numpy` | 2.4.6 |
|  | `matplotlib` | 3.11.2 |
| Notebook runtime | `jupyterlab` | 4.6.6 |
|  | `ipykernel` | 7.4.0 |
|  | `ipywidgets` | 8.1.9 |

### Pins that must not be changed

Several packages are deliberately held below their latest release so the set installs together.

| Package | Held at | Reason |
| --- | --- | --- |
| `openai` | 2.54.0 (latest is 3.x) | Guardrails AI requires the OpenAI SDK below 3. |
| `qdrant-client` | 1.15.1 (latest is 1.20) | The LangChain Qdrant integration requires the client below 1.16. |
| `numpy` | 2.4.6 (latest is 2.5) | Presidio requires numpy below 2.5. |
| `langchain-mcp-adapters` | 0.3.1 (latest is 0.3.2) | 0.3.2 requires the 1.x MCP SDK, which conflicts with the rest of the set. |
| `pypdf` | 6.21.4 (latest is 7.x) | Selected by the resolver for compatibility with the parsing libraries. |

### Verification status

The set was resolved with a pip dry run on Linux with Python 3.12. It has not been installed and exercised end to end, and it has not been resolved on Windows or macOS, where a few transitive packages can differ. Run a trial install on one representative client machine before sending the guide to all participants.

## 5. Local services

| Service | Used in | Runs as | Port |
| --- | --- | --- | --- |
| Qdrant (vector store) | Modules 1, 2, 3, capstone | Embedded in the notebook process; data in a local folder. Nothing to install or start. | None |
| Neo4j (graph database) | Module 3, capstone | Neo4j Desktop or a Docker container | 7474 (browser), 7687 (Bolt) |
| Phoenix (trace viewer) | Module 6, capstone | A local process in its own Python environment, or a Docker container | 6006 |

### Neo4j

Without Docker: install Neo4j Desktop, create a local database on version 5.x, set a password, install the APOC plugin from the database's Plugins tab, and start the database.

With Docker:

```bash
docker run -d --name neo4j-p3 -p 7474:7474 -p 7687:7687 \
  -e NEO4J_AUTH=neo4j/choose-a-password -e NEO4J_PLUGINS='["apoc"]' neo4j:5-community
```

Put the password in `.env` as `NEO4J_PASSWORD`.

### Phoenix

Phoenix is the place the agent's traces are sent to and viewed. When a notebook runs a LangGraph agent, every model call and tool call is recorded as a span; Phoenix stores those spans and shows each run as a tree with inputs, outputs, timings and token counts. Notebook 6.3 uses it to find where a failing run went wrong, and the capstone uses it for the hardening pass. Without it, traces have nowhere to go and that lab cannot be done as designed.

It is kept out of the main environment because the full Phoenix server package brings in a large set of dependencies that conflict with the pinned set. The notebooks only need the two small client packages already in `requirements.txt`.

Without Docker, give it a small environment of its own:

```bash
python -m venv phoenix-env
# Windows: phoenix-env\Scripts\activate     macOS or Linux: source phoenix-env/bin/activate
pip install arize-phoenix==22.1.0
phoenix serve
```

With Docker:

```bash
docker run -d --name phoenix-p3 -p 6006:6006 arizephoenix/phoenix:latest
```

Then open http://localhost:6006. Phoenix runs entirely on the participant's machine; no trace data leaves it.

If neither route is permitted on client machines, the alternative is one Phoenix instance on a shared host inside the client network, with `PHOENIX_COLLECTOR_ENDPOINT` pointing to it.

## 6. Azure OpenAI settings

The programme uses Azure OpenAI only. One Azure OpenAI (Foundry) resource with three deployments is enough.

| Setting in `.env` | Purpose | Suggested model | Deployment name used in this guide |
| --- | --- | --- | --- |
| `AZURE_OPENAI_CHAT_DEPLOYMENT` | Main chat model: agents, generation, vision on document pages, LLM-as-judge | `gpt-5.4` | `gpt-5.4` |
| `AZURE_OPENAI_CHAT_MINI_DEPLOYMENT` | Lower-cost model for routing, summarisation and bulk steps | `gpt-5-mini` | `gpt-5-mini` |
| `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` | Embeddings for retrieval | `text-embedding-3-large` | `text-embedding-3-large` |

Points to confirm with whoever owns the Azure subscription:

- **Model availability and retirement.** Microsoft's lifecycle page lists `gpt-5.4` as generally available until 5 March 2027 and `gpt-5-mini` until 6 February 2027, so both cover the January delivery. `gpt-4.1` and `gpt-4.1-mini` were retired on 14 October 2026 and must not be used. If the client's tenant has different models approved, only the three deployment names in `.env` change; no notebook code changes.
- **Deployment name versus model name.** The notebooks call the deployment name. If the client names its deployments differently (for example `chat-prod`), put those names in `.env`.
- **API style.** The notebooks use the Azure OpenAI v1 API: the base URL is the resource endpoint followed by `/openai/v1/`, and no dated `api-version` is needed. Leave `AZURE_OPENAI_API_VERSION` empty. Fill it only if the client's resource is restricted to a dated API version.
- **Model parameters.** The GPT-5 family are reasoning models. To my knowledge they do not accept a custom `temperature` and use `max_completion_tokens` in place of `max_tokens`; the notebooks will be written on that basis. Confirm on the first test call.
- **Vision.** Module 3 sends page images to the main chat deployment. Confirm that image input is enabled for it.
- **Quota.** For a cohort sharing one resource, a starting point is 300,000 tokens per minute on the main chat deployment, 500,000 on the mini deployment and 350,000 on embeddings. These are planning estimates, not measured figures; the first embedding of the D1 corpus by a whole cohort at once is the peak.
- **Content filter.** Module 7 and notebook 5.2 send prompt-injection and jailbreak test content on purpose. With default content filters and prompt shields, some of those calls will be blocked by Azure before the model sees them. That is expected and is discussed in the lab, but the subscription owner should know in advance so it is not treated as an incident.
- **Key handling.** The key lives only in `.env`, which must be excluded from Git. Decide whether participants share one key or each receive their own; individual keys make usage traceable.

## 7. The `.env` file

Copy `.env.example` to `.env` in the folder that holds the notebooks and fill in the blanks.

```ini
# Azure OpenAI
AZURE_OPENAI_ENDPOINT=https://YOUR-RESOURCE-NAME.openai.azure.com
AZURE_OPENAI_API_KEY=
AZURE_OPENAI_CHAT_DEPLOYMENT=gpt-5.4
AZURE_OPENAI_CHAT_MINI_DEPLOYMENT=gpt-5-mini
AZURE_OPENAI_EMBEDDING_DEPLOYMENT=text-embedding-3-large
AZURE_OPENAI_API_VERSION=

# Data and local stores
DATASETS_DIR=/datasets
WORK_DIR=./work
QDRANT_PATH=./work/qdrant
CHECKPOINT_DB=./work/checkpoints.sqlite

# Neo4j
NEO4J_URI=bolt://localhost:7687
NEO4J_USERNAME=neo4j
NEO4J_PASSWORD=
NEO4J_DATABASE=neo4j

# Phoenix
PHOENIX_COLLECTOR_ENDPOINT=http://localhost:6006
PHOENIX_PROJECT_NAME=program3-labs

# Model caches
HF_HOME=./work/hf_cache
TIKTOKEN_CACHE_DIR=./work/tiktoken_cache

# Telemetry and tracing opt-outs
LANGSMITH_TRACING=false
DEEPEVAL_TELEMETRY_OPT_OUT=YES
RAGAS_DO_NOT_TRACK=true
HF_HUB_DISABLE_TELEMETRY=1
DO_NOT_TRACK=true
SCARF_NO_ANALYTICS=true
TOKENIZERS_PARALLELISM=false
```

| Group | What to know |
| --- | --- |
| `DATASETS_DIR` | The folder that contains the eight dataset folders `D1_...` to `D8_...`. On Windows use a full path such as `C:\datasets`. The datasets are read-only inputs; notebooks write only under `WORK_DIR`. |
| Local stores | Qdrant collections and LangGraph checkpoints are created under `WORK_DIR`. Deleting that folder resets every lab. |
| Telemetry opt-outs | Several evaluation and parsing libraries send anonymous usage data by default. These variables switch that off. The variable names are the ones I know for each library; confirm them against the library versions in use if the client's security team asks for evidence. |
| Proxy and certificates | If the client network uses an inspecting proxy, also set `HTTPS_PROXY`, `NO_PROXY=localhost,127.0.0.1`, and `REQUESTS_CA_BUNDLE` and `SSL_CERT_FILE` to the corporate root certificate. `NO_PROXY` matters: without it, calls to Neo4j and Phoenix on localhost can be sent to the proxy and fail. |

## 8. Network access and offline preparation

Client machines usually sit behind a restrictive network. The setup needs outbound HTTPS to the following during installation; only the first row is needed during the labs once models are cached.

| Destination | Needed for | When |
| --- | --- | --- |
| The Azure OpenAI resource endpoint | All model calls | Setup and every lab |
| pypi.org, files.pythonhosted.org | Python packages | Setup |
| download.pytorch.org | CPU build of PyTorch (Linux) | Setup |
| huggingface.co and its download hosts | Reranker, FlashRank and Docling models | Setup, first use |
| github.com, objects.githubusercontent.com | spaCy language model | Setup |
| openaipublic.blob.core.windows.net | tiktoken encoding files | First use |
| Docker Hub | Neo4j and Phoenix images | Setup, only if Docker is used |

Several libraries download a model the first time they are used, which fails silently in a lab if the network blocks it. Download them during setup, with the environment active and `.env` in place:

```bash
# Reranker used in Module 1
python -c "from sentence_transformers import CrossEncoder; CrossEncoder('BAAI/bge-reranker-base')"
# FlashRank default model
python -c "from flashrank import Ranker; Ranker()"
# Docling layout and table models used in Module 3
docling-tools models download
# tiktoken encoding
python -c "import tiktoken; tiktoken.get_encoding('o200k_base')"
```

If Hugging Face is blocked on the client network, BDC should prepare the model cache once on an open machine and distribute the `hf_cache` and `tiktoken_cache` folders with the datasets. Participants then point `HF_HOME` and `TIKTOKEN_CACHE_DIR` at them and set `HF_HUB_OFFLINE=1`. If PyPI is blocked, the client's internal package mirror must carry the versions in `requirements.txt`; send the file to the client's IT team early.

## 9. Verify the environment

Run the check script from the folder that holds `.env`:

```bash
python env_check.py
```

It reports PASS, WARN or FAIL for each of these:

- Python version and required `.env` settings
- Import of every core package
- One chat call to each chat deployment and one embedding call
- Qdrant local mode, Neo4j connection, Phoenix reachable
- Tesseract, Poppler and Ghostscript on the PATH
- spaCy model, reranker model and tiktoken encoding available
- All eight dataset folders present under `DATASETS_DIR`

A FAIL blocks the programme and must be fixed. A WARN affects only the module named on that line. Ask each participant to send a screenshot of the final summary line before Day 1.

## 10. Not included in this environment

These belong to instructor demonstrations, not participant notebooks, and were left out to keep the participant install stable. They have tighter version pins and were not tested together with the core set.

| Tool | Module | Suggested handling |
| --- | --- | --- |
| CrewAI, Microsoft Agent Framework | 4 (framework comparison) | Instructor machine, separate environment |
| A2A SDK | 5 (agent-to-agent demo) | Instructor machine, separate environment |
| NeMo Guardrails | 5 (alternative to Guardrails AI) | Instructor machine, separate environment |
| Marker, PaddleOCR | 3 (parser alternatives) | Instructor machine; Docling and Unstructured cover the participant labs |
| promptfoo | 7 (red-team scan) | Needs Node.js; instructor machine |
| GitHub Copilot and Spec Kit | 8 | Needs a Copilot licence and repository access; out of notebook scope for now |

## 11. Open items

- Confirm whether Docker Desktop is allowed on participant machines; this decides the Neo4j and Phoenix route.
- Confirm whether PyPI and Hugging Face are reachable from the client network, or whether a mirror and a pre-built model cache are needed.
