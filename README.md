# Visual Cypher Builder (Python Rewrite) 🔨

This repository now contains a Python-first rewrite of the Visual Cypher Builder prototype.

## What was rewritten
- Frontend rewritten to plain **HTML + JavaScript**.
- Backend rewritten to **Python (Flask)**.
- Core functionality preserved in simplified form:
  - Visual block-based query composition.
  - Cypher generation API (`/api/generate`).
  - Wizard-like query hints.
  - Query templates.

## Project Structure

- `py_builder/app.py` — Flask application, Cypher generation logic, wizard hint engine, template API.
- `py_builder/templates/index.html` — Main UI page.
- `py_builder/static/app.js` — Client-side block interactions and API calls.
- `py_builder/static/styles.css` — Styling.
- `requirements.txt` — Python dependencies.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python py_builder/app.py
```

Then open:

- <http://localhost:8000>

## Notes

This rewrite intentionally focuses on functional parity for the most important user flow (build blocks → generate query → receive next-step hints).
Advanced React-specific behavior from the previous implementation (drag-and-drop, rich component ecosystem, editor integrations) can be reintroduced incrementally on top of this Python architecture.
