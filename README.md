# Receipt Intelligence API

> See a category on every line, then ask spending questions in plain language.

[![Automated tests](https://github.com/RoxanaTapia/receipt-intelligence-api/actions/workflows/tests.yml/badge.svg)](https://github.com/RoxanaTapia/receipt-intelligence-api/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/github/license/RoxanaTapia/receipt-intelligence-api)](LICENSE)
[![Live demo](https://img.shields.io/badge/demo-live-brightgreen)](https://receipt-intelligence.roxanatapia.dev/)

🟢 **Live demo:** [receipt-intelligence.roxanatapia.dev](https://receipt-intelligence.roxanatapia.dev/)
▶ **Watch the demo:** [YouTube](https://youtu.be/m2YzXVfSf6c)
📄 **The case:** [Where did August go?](https://roxanatapia.dev/cases/receipts/)

[![Watch the Receipt Intelligence demo](https://img.youtube.com/vi/m2YzXVfSf6c/maxresdefault.jpg)](https://youtu.be/m2YzXVfSf6c)

## The case

Corner Studio, a fictional studio, asks where the August snack money went. Receipts are read and categorized in [receipt-intelligence-n8n](https://github.com/RoxanaTapia/receipt-intelligence-n8n). If the receipts do not contain the spend, the answer says so.

This repo is the totals and answers step of Receipt Intelligence: it adds the totals in Python and answers spending questions in plain language. The [visitor demo](https://github.com/RoxanaTapia/receipt-intelligence-demo) is where you try the three parts together.

## What it does

- 📁 Adds totals from categorized receipts, then answers everyday spending questions
- 📊 Totals spend by category and by time, in Python
- 💬 Answers everyday questions, for example how much was spent on groceries last week
- 🧾 Says so when the receipts do not contain the spend

The model may help route the question and write the sentence. It does not invent the totals.

## How it works

```mermaid
flowchart LR
    A[Categorized receipts] --> B[Load and validate]
    B --> C[Python adds the totals]
    C --> D[A plain-language answer from those totals]
    C --> E[Or it says the receipts do not contain the spend]
```

The reading step writes the receipts. This API adds the totals and answers questions from them. It does not read the PDFs itself.

## For engineers

### Stack

Python 3.11, FastAPI, and Claude for question routing and narration.

### Quickstart

Clone this repo next to [`receipt-intelligence-n8n`](https://github.com/RoxanaTapia/receipt-intelligence-n8n), so categorized JSON is available under that repo's `data/receipts/` folder. This API reads that folder, or any path you set with `RECEIPT_DATA_PATH` (the default data path).

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload
```

In another terminal:

```bash
curl http://localhost:8000/health   # {"status":"ok"}
curl "http://localhost:8000/analytics/receipts"
# OpenAPI UI: http://localhost:8000/docs
```

More analytics examples: [docs/analytics.md](docs/analytics.md). Q&A setup and `POST /questions` examples: [docs/question-answering.md](docs/question-answering.md).

Docker image (default data path inside the container is `/data/receipts`):

```bash
docker build -t receipt-intelligence-api .
docker run --rm -p 8000:8000 \
  -e RECEIPT_DATA_PATH=/data/receipts \
  -v /absolute/path/to/receipts:/data/receipts \
  receipt-intelligence-api
```

The [demo Compose file](https://github.com/RoxanaTapia/receipt-intelligence-demo) builds this image and mounts the shared receipts volume.

### Automated tests

```bash
pytest
ruff check .
ruff format --check .
```

GitHub Actions runs the automated tests and Ruff on every pull request and every push to main ([`.github/workflows/tests.yml`](.github/workflows/tests.yml)). Commands: [AGENTS.md](AGENTS.md).

### Project structure

| Path | What it holds |
|------|----------------|
| [`app/`](app/) | FastAPI app: routes, aggregation, Q&A, and receipt loading |
| [`tests/`](tests/) | Automated tests and fixtures |
| [`docs/`](docs/) | Analytics, Q&A, and contributor notes |
| [`Dockerfile`](Dockerfile) | Production image (uvicorn on port 8000) |
| [`.env.example`](.env.example) | Local config template. Never commit a filled file |

Docs index:

| Doc | Contents |
|-----|----------|
| [docs/analytics.md](docs/analytics.md) | End-to-end analytics guide |
| [docs/analytics-schema.md](docs/analytics-schema.md) | Time ranges, filters, response shapes, dedup |
| [docs/question-answering.md](docs/question-answering.md) | Q&A pipeline, prompts, and curl examples |
| [docs/question-answering-test-matrix.md](docs/question-answering-test-matrix.md) | Sample questions and expected routing |
| [docs/contributing.md](docs/contributing.md) | Notes for people changing the API |

### Related repositories

| Repo | Role |
|------|------|
| [`receipt-intelligence-n8n`](https://github.com/RoxanaTapia/receipt-intelligence-n8n) | PDF ingest, categorization, `data/receipts/` output |
| [`receipt-intelligence-demo`](https://github.com/RoxanaTapia/receipt-intelligence-demo) | Visitor UI and Compose demo that builds this API |
| **This repo** | Totals, REST API, and spending answers |

### How I build

I build with AI coding agents. Every change goes through a pull request I review and merge, with automated tests you can see on every change.

---

[MIT License](LICENSE) · [Roxana Tapia](https://github.com/RoxanaTapia) · [roxanatapia.dev](https://roxanatapia.dev)
