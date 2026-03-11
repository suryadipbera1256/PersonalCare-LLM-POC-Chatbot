# LiLi AI: Personal Care Assistant (POC)

![Python](https://img.shields.io/badge/Python-3.9%2B-blue?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql)
![Groq](https://img.shields.io/badge/Groq-AI-orange?style=for-the-badge)

**LiLi AI** is an intelligent chatbot designed to act as a domain expert for personal care and grooming products. Built as a Proof of Concept (POC), it demonstrates the integration of Large Language Models (LLMs) with structured SQL databases and strict operational guardrails.

## Architecture & Data Flow
```mermaid
flowchart LR
  classDef frontend fill:#0f172a,stroke:#334155,color:#fff,stroke-width:2px
  classDef backend fill:#1e293b,stroke:#0891b2,color:#fff,stroke-width:2px
  classDef ai fill:#312e81,stroke:#6366f1,color:#fff,stroke-width:2px
  classDef db fill:#064e3b,stroke:#10b981,color:#fff,stroke-width:2px

  subgraph UI [User Interface]
    S(Streamlit Web App)
  end
  class UI frontend

  subgraph Backend [App Logic and Guardrails]
    direction TB
    Input(User Query) --> Guard{Check Returns or Offers}
    Guard -- Pass --> Context(Inject Product Data from JSON)
    Context --> Prompt(Format System Instructions)
  end
  class Backend backend

  subgraph LLM [AI Engine]
    Llama(Groq API Llama-3.3-70b)
  end
  class LLM ai

  subgraph DB [Audit Logging]
    PG(PostgreSQL Database Session History)
  end
  class DB db

  UI --> Input
  Prompt --> Llama
  Llama --> Response(AI Response)
  Response --> UI
  Guard -- Triggered --> Handoff(Human Support Handoff)
  Handoff --> UI
  UI -. Logs Interaction .-> PG
```

## Features

* **Domain Expert:** Provides accurate advice on ingredients, usage, and benefits using a curated product knowledge base.
* **Operational Guardrails:** Implements a strict "Human Handoff" logic. If a user asks about **returns, refunds, or offers**, the bot declines to answer and redirects to support.
* **High-Performance LLM:** Powered by Groq (Llama-3.3-70b-versatile) for lightning-fast inference.
* **Conversation Tracking:** All user-AI interactions are logged into a **PostgreSQL** database for auditability.
* **Dual Interface:**
    * **Terminal Mode:** For backend testing.
    * **Streamlit Web App:** For a modern, user-friendly frontend.

---

## Tech Stack

* **Language:** Python
* **Frontend:** Streamlit
* **LLM Provider:** Groq API (Llama 3.3)
* **Database:** PostgreSQL
* **Libraries:** `psycopg2`, `python-dotenv`, `pandas`

---

## Project Structure

```bash
PersonalCare-LLM-POC-Chatbot/
│
├── app.py               #  Main Streamlit Web Application
├── chatbot.py           #  Terminal-based Chatbot script
├── requirements.txt     #  Python dependencies
├── .env                 #  API Keys & Database credentials (Hidden)
├── products.json        #  Dummy knowledge base (JSON)
└── README.md            #  Project Documentation
