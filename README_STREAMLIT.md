# Codex Mind Streamlit Workflow

The primary UI is now `apps/streamlit`. The older `apps/web` Next.js skeleton is kept but is not part of the current execution path.

## Python 3.12 Setup

```powershell
cd D:\git_task\mymind\codex_mind\apps\api
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -e .
.\.venv\Scripts\python.exe -m pip install -r ..\streamlit\requirements.txt
```

## Run API

```powershell
cd D:\git_task\mymind\codex_mind\apps\api
.\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

## Run Streamlit

```powershell
cd D:\git_task\mymind\codex_mind\apps\api
.\.venv\Scripts\python.exe -m streamlit run ..\streamlit\app.py
```

Or:

```powershell
cd D:\git_task\mymind\codex_mind
.\scripts\dev-streamlit.ps1
```

## CLI

```powershell
cd D:\git_task\mymind\codex_mind\apps\api
.\.venv\Scripts\python.exe -m app.cli.main fetch-after-close-base --trade-date today
.\.venv\Scripts\python.exe -m app.cli.main fetch-short-term-sentiment --trade-date today
.\.venv\Scripts\python.exe -m app.cli.main fetch-evening-supplement --trade-date today
.\.venv\Scripts\python.exe -m app.cli.main run-daily-diagnosis --trade-date today
```

