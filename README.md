This repository demonstrates a production-style implementation of:

Module 2 – Intent Identification (LLM-based)

Module 3 – Intent Confidence Check + Clarification Gate

The goal is to showcase safe, auditable agent orchestration rather than raw LLM prompting.

### Problem
User queries are inherently ambiguous:

“I want to do something with my money”
“Can you help me with investing?”

Jumping directly into recommendations or RAG pipelines is unsafe in regulated financial environments.

This system first understands user intent before doing anything else.

### Architecture Overview
```bash
User Free Text
      ↓
┌──────────────────────────┐
│ Module 2                 │
│ LLM Intent Router        │
│ Output:                  │
│ {intent, confidence}     │
└──────────────────────────┘
      ↓
┌──────────────────────────┐
│ Module 3                 │
│ Confidence Gate          │
│                          │
│ If confidence < threshold│
│ → Ask 1 clarification    │
│ → Deterministic mapping  │
└──────────────────────────┘
      ↓
Resolved Intent
```

### Project Structure
```
intent_router_demo/
│
├── README.md
├── requirements.txt
├── .env.example
│
├── app/
│   ├── core/
│   │   ├── models.py
│   │   └── llm_client.py
│   │
│   ├── agents/
│   │   ├── intent_router_llm.py   # Module 2
│   │   └── confidence_gate.py     # Module 3
│   │
│   └── main_cli.py
│
└── notebooks/
    └── intent_router_walkthrough.ipynb
```

### Setup
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# edit .env to add OPENAI_API_KEY
```