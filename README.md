# Fraud First Aid

A web app that helps people in Pakistan in the first minutes and weeks after
money is stolen from their bank account.

> This is a learning project. It gives general information, not legal advice,
> and it never promises that money will be returned. All people and cases in it
> are made up.

## Progress

| Stage | What it adds | Status |
|---|---|---|
| 1 | Project structure, health check, first call to Qwen | Done |
| 2 | Official rules in ChromaDB, with search | Planned |
| 3 | LangGraph agent and its tools | Planned |
| 4 | Screens connected to the agent | Planned |
| 5 | Approval, complaint letter and case page | Planned |
| 6 | 20 test cases and a score table | Planned |
| 7 | Docker Compose and architecture diagram | Planned |

## How it fits together

```mermaid
flowchart LR
    Browser --> Next["Next.js server"]
    Next --> API["FastAPI (Python)"]
    API --> Ollama["Ollama (Qwen, on this PC)"]
```

The browser only talks to Next.js. The AI model runs on your own computer, so
what a victim types is not sent to an outside AI company.

| Folder | What is in it |
|---|---|
| `ai/` | Python service: settings, model connection, health check |
| `web/` | Next.js website and its server routes |
| `docs/` | [Requirements](docs/requirements.md), [design](docs/design.md) and [design review](docs/design-review.md) |

## Run it (Windows PowerShell)

You need Node.js 26, Python 3.13 and [Ollama](https://ollama.com) 0.31.2 or newer.

**1. Download the model**

```powershell
ollama pull qwen3.5:9b
```

If your graphics card has less than 8 GB, try `qwen3.5:4b`.

**2. Start the AI service**

```powershell
cd ai
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
copy .env.example .env
.venv\Scripts\python -m uvicorn app.main:app --port 8000 --no-access-log
```

To use another model, change `CHAT_MODEL` in `ai/.env` and restart.

**3. Start the website** in a second terminal

```powershell
cd web
npm.cmd install
copy .env.example .env.local
npm.cmd run dev
```

The commands say `npm.cmd` because Windows PowerShell blocks plain `npm` by
default. On other systems, use `npm`.

- http://localhost:3000 shows the emergency steps. They work without any AI.
- http://localhost:3000/status shows whether the AI service and model are ready.

## Checks

From the `ai` folder:

```powershell
.venv\Scripts\python -m pytest
.venv\Scripts\python -m app.try_qwen
```

`pytest` runs without Ollama. `try_qwen` calls the real model in English and
Urdu, then checks JSON output and tool choice.

From the `web` folder:

```powershell
npm.cmd run build
```

## Measured results (Stage 1)

`try_qwen` with `qwen3.5:9b` on a laptop with an RTX 5060 (8 GB) and 15 GB RAM:

| Check | Result |
|---|---|
| Where the model runs | 87% graphics card, 13% processor |
| First answer, including loading the model | 10.9 s |
| Later short answers | 0.7 to 1.3 s |
| JSON output and tool choice | Both work |

**Known problem:** Urdu needs care. Asked in Urdu what a bank complaint number
is, `qwen3.5:9b` described a phone number for making complaints, and
`qwen3.5:4b` described a number that comes with the account or card. Both read
well but miss the meaning: a reference number for tracking a complaint. Urdu
answers will be tested separately.
