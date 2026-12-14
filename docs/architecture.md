# Architecture

```
                         ┌─────────────────────┐
                         │  Streamlit web app  │   ← what Hania, Dr. Salar,
                         │  (the front desk)   │     and Imama see
                         └──────────┬──────────┘
                                    │ user message
                                    ▼
                         ┌─────────────────────┐
                         │ Coordinator Agent   │   ← reads the request,
                         │  (the receptionist) │     picks the right specialist
                         └───┬──────┬──────┬───┘
                             │      │      │      (A2A: agents talk to
              ┌──────────────┘      │      └─────────────┐   each other)
              ▼                     ▼                    ▼
   ┌───────────────────┐ ┌───────────────────┐ ┌───────────────────┐
   │ Admission Agent   │ │ Faculty Assistant │ │ Event Agent       │
   │ (knows brochure)  │ │ (attendance help) │ │ (event planner)   │
   └─────────┬─────────┘ └─────────┬─────────┘ └─────────┬─────────┘
             │                     │                     │
             ▼                     ▼                     ▼
   ┌───────────────────┐ ┌───────────────────┐ ┌───────────────────┐
   │ RAG: ChromaDB     │ │ Tools: Excel /    │ │ Tools: budget     │
   │ + brochure PDF    │ │ Sheets reader     │ │ calculator        │
   └───────────────────┘ └───────────────────┘ └───────────────────┘

        All agents call Gemini (the brain) using the key from .env
```