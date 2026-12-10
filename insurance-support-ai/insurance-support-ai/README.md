# Generative AI for Insurance Customer Support

A simple base project: a Flask web chatbot powered by Claude that answers insurance questions
using a retrieval step (FAQ knowledge base + mock policy lookup), with guardrails and human escalation.

## Features
- Chat UI (HTML/CSS/JS) with quick-reply chips
- Retrieval-grounded answers (`data/faqs.json`) to reduce hallucination
- Policy lookup by number (e.g. `POL-1001`) from mock data (`data/policies.json`)
- Guardrails: no claim approvals/promises, PII masking (card/ID numbers), escalation to human on complaints/legal/fraud keywords
- Offline fallback mode (no API key needed) for demos/tests

## Structure
```
app.py              Flask server + /api/chat
chatbot.py          Prompting, guardrails, Claude call
knowledge_base.py   Keyword retriever over FAQs
policy_service.py   Mock policy API
data/               faqs.json, policies.json
templates/, static/ Frontend
tests/              pytest tests
```

## Run
```bash
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # add your ANTHROPIC_API_KEY
python app.py               # open http://127.0.0.1:5000
pytest                      # run tests
```

## Try
- "How do I file a claim?"
- "What is the status of POL-1003?"
- "I want to file a complaint" (triggers escalation)

## Next steps
Vector search (embeddings), real policy/CRM API, authentication, conversation logging,
streaming responses, voice channel, and an evaluation set for answer quality.
