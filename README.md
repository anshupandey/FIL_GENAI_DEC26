# FIL_GENAI_DEC26
Code &amp; Dataset repo for FIL

## Environment setup

Every notebook in this repo runs in one Python 3.12 virtual environment named `genai-p3`. Do these steps once, before Day 1. For the full guide (package versions, Docker services, model deployments and network access), see [Env_setup/evironment_setup_guide.md](Env_setup/evironment_setup_guide.md).

### Prerequisites

- **Python 3.12.** Check with `py -3.12 --version` on Windows or `python3.12 --version` on macOS or Linux. If it isn't installed, download it from [python.org](https://www.python.org/downloads/).
- **Git** and **VS Code** with the Python and Jupyter extensions.

### 1. Clone the repo

```bash
git clone https://github.com/anshupandey/FIL_GENAI_DEC26.git
cd FIL_GENAI_DEC26
```

### 2. Create and activate the environment

Run these from the repo root folder.

**Windows (PowerShell)**

```powershell
py -3.12 -m venv genai-p3
.\genai-p3\Scripts\Activate.ps1
```

If PowerShell says that running scripts is disabled, run this once and then activate again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

**macOS or Linux**

```bash
python3.12 -m venv genai-p3
source genai-p3/bin/activate
```

Once the environment is active, your prompt starts with `(genai-p3)`. Git ignores the `genai-p3/` folder, so it is never committed.

### 3. Install the packages

Keep the environment active and run:

```bash
python -m pip install --upgrade pip
pip install -r Env_setup/requirements.txt
python -m spacy download en_core_web_lg
python -m ipykernel install --user --name genai-p3 --display-name "GenAI Program 3"
```

### 4. Create your `.env` file

Copy the template to the repo root and fill in the values your trainer gives you:

```powershell
# Windows
copy Env_setup\env.example .env
```

```bash
# macOS or Linux
cp Env_setup/env.example .env
```

`.env` holds your API key. Git ignores it, so it is never committed. Don't share it.

### 5. Pre-download models

Some libraries download a model the first time you use them. Download them now so they don't fail during the session:

```bash
python -c "from sentence_transformers import CrossEncoder; CrossEncoder('BAAI/bge-reranker-base')"
python -c "from flashrank import Ranker; Ranker()"
docling-tools models download
python -c "import tiktoken; tiktoken.get_encoding('o200k_base')"
```

### 6. Check your setup

```bash
python Env_setup/env_check.py
```

The script prints PASS, WARN or FAIL for each check. You must fix every FAIL before Day 1. A WARN affects only the module named on that line. Send a screenshot of the final summary line to your trainer.

### 7. Use the environment in VS Code

The repo's [.vscode/settings.json](.vscode/settings.json) makes `genai-p3` the default interpreter for this folder.

1. Open the repo folder in VS Code (**File → Open Folder**).
2. Reload the window: **Ctrl+Shift+P** (or **Cmd+Shift+P**) → **Developer: Reload Window**.
3. When you open a notebook, click **Select Kernel** in the top right and choose **genai-p3** (or **GenAI Program 3**).

New terminals in VS Code now activate the environment automatically.

> **OneDrive users:** if the repo is inside a OneDrive folder, OneDrive tries to sync the thousands of files in `genai-p3/`. That makes setup slow and can lock files. Clone the repo outside OneDrive, for example into `C:\genai-p3\`.
