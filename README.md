# Receipt Intelligence API

Ask a spending question and get an answer from the receipt totals.

[Receipt Intelligence](https://github.com/RoxanaTapia/receipt-intelligence-demo) · [Live demo](https://receipt-intelligence.roxanatapia.dev/) · [Watch the demo](https://youtu.be/m2YzXVfSf6c) · [Where did August go?](https://roxanatapia.dev/cases/receipts/)

<img src="docs/screenshots/readme-case.png" alt="Sample receipts on the demo, and a question about where the August money went" width="560">

```mermaid
flowchart LR
  classDef data fill:#e7f6ee,stroke:#2f6f4e,color:#163024
  classDef code fill:#eef3fb,stroke:#3d5278,color:#1b2433
  classDef ai fill:#fde8f0,stroke:#9d174d,color:#3a1024
  classDef done fill:#fbf6ee,stroke:#8a6840,color:#2c2418

  subgraph from ["Where the receipts come from"]
    direction LR
    Slip["🧾 Receipt"]:::data --> Ready["📖 Categorized, line by line"]:::data
  end

  subgraph middle ["This API: plain code and hosted AI"]
    direction LR
    Totals["🧮 Python adds the totals"]:::code --> Write["✍️ Hosted AI writes the answer"]:::ai
  end

  subgraph checked ["How every answer is checked"]
    Done["✅ From those totals, or not in the receipts"]:::done
  end

  from --> middle --> checked
```

- A receipt is read, and each line gets a category, before it reaches this API.
- Python adds the totals. Hosted AI only reads the question and writes the sentence from those totals.
- The sentence stays with those totals. If the receipts do not contain the spend, the answer says so.

## 🧩 The problem

Corner Studio, a fictional studio, asks where the August snack money went.

This API adds the totals and answers in plain language. If the receipts do not contain the spend, it says so.

## 🗂️ Repo structure

```text
app/
├── receipts/
│   ├── load.py            Read categorized receipt JSON
│   └── coverage.py        Which files loaded, and the date span
├── spending/
│   ├── totals.py          Add the totals
│   ├── summary.py         Facts from those totals
│   └── insights.py        Budget and diet checks, in plain code
├── questions/
│   ├── models.py          Question request, facts, and response shapes
│   ├── route.py           Read the question into a lookup
│   ├── facts.py           Totals the routed question needs
│   ├── prompts.py         What hosted AI is asked to do
│   ├── answer.py          The answer, from those facts
│   └── client.py          The hosted AI call
├── routers/
│   ├── analytics.py       Spending, summary, insights, coverage
│   └── questions.py       POST /questions
└── main.py                The app, and GET /health
tests/
├── receipts/              Tests for receipt loading
├── spending/              Tests for totals, summary, and insights
├── questions/             Tests for routing, prompts, and answers
├── routers/               Tests for health and analytics routes
└── fixtures/              Receipt fixtures
docs/                      Analytics, questions, and contributor notes
Dockerfile                 Image the demo Compose file builds
.env.example               Receipt folder and the key
```

Under the hood: hosted AI is called only from `POST /questions`, once to read the question and once to write the sentence. The totals, the summary, and the budget and diet checks are plain code. This API does not read the PDFs.

## 🛠️ How I work

Each change is its own issue and pull request that I review and merge, with automated tests on every change.

### 🌱 My principles

- Plain code where it's enough, AI only where it adds value.
- Every answer is traceable to the receipts, or it says it doesn't know.
- One issue, one pull request, automated tests on every change, and I review and merge.
- Client data stays private, and hosted AI is used only with the client's OK.
- You get code you can run yourself, with docs for your team and your developers.

## ▶️ Run it yourself

```bash
git clone https://github.com/RoxanaTapia/receipt-intelligence-api.git
cd receipt-intelligence-api
cp .env.example .env
```

The example `RECEIPT_DATA_PATH` points at a sibling checkout of [receipt-intelligence-n8n](https://github.com/RoxanaTapia/receipt-intelligence-n8n), which writes the categorized JSON. Set `ANTHROPIC_API_KEY` in `.env` when you want a question answered. The totals do not need it.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Health is at [http://localhost:8000/health](http://localhost:8000/health). To run this API with the visitor page, use the Compose file in [Receipt Intelligence](https://github.com/RoxanaTapia/receipt-intelligence-demo).

[Analytics](docs/analytics.md) · [Questions](docs/question-answering.md) · [License](LICENSE)
