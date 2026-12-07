# Backend

FastAPI service that owns all state and document logic. It binds to `127.0.0.1:8000` and is started by the Electron shell.

## Layout

```
backend/
├── main.py              app wiring, CORS, router registration, optional extraction router
├── config/              document_types.py: schema that drives the Creator form
├── models/              SQLAlchemy models (18 tables) and Pydantic schemas
├── routes/              HTTP layer: documents, trainers, interns, mou_companies, finance,
│                        history, warnings, settings, email, backup, passwords, extraction, ai
├── services/            business logic
│   ├── generator.py         Jinja2 -> Chromium PDF, docxtpl -> DOCX
│   ├── *_counter.py         atomic auto-numbering (PO, invoice, trainer, intern, MoU)
│   ├── pattern_extraction.py, mou_pattern_extraction.py, parser.py, ai_extraction.py
│   ├── ai_refine.py         certificate contribution refinement (Llama 3.2 3B)
│   ├── backup_service.py    zip backup / restore of DB and generated files
│   ├── email_sender.py, email_templates.py, email_config.py
│   └── app_paths.py         dev vs frozen (PyInstaller) data directories
├── templates/           HTML and DOCX templates for each document type
└── test_*.py            generator, invoice, MoU and extraction tests
```

## Design notes

- **Schema-driven forms.** `config/document_types.py` declares every field (type, label, required, default). The Creator page renders from it, so a new document type needs a template and a schema entry, not new UI code.
- **Numbering.** Counters live in their own tables (`po_counter`, `invoice_counter`, `trainer_counter`, `intern_counter`, `mou_company_counter`) and are incremented at generation time, so numbers survive restarts and never collide.
- **Auto-linking.** Generated documents are matched to trainers, MoU companies and interns by name and stored as `documents` rows with their owning record.
- **Optional extraction.** `routes/extraction.py` is imported inside a `try`. Missing OCR binaries disable the module with a log line instead of stopping the app.
- **Local AI.** Calls go to Ollama on `127.0.0.1:11434` with a short `keep_alive`, so RAM is released soon after use.

## Data model

18 tables: `companies`, `documents`, `trainers`, `interns`, `mou_companies`, `company_accounts`, `received_documents`, `finance_categories`, `finance_records`, `password_categories`, `password_entries`, `email_settings`, `warning_email_log`, and the five counters listed above.

## Run and test

```bash
pip install -r requirements.txt
playwright install chromium
uvicorn main:app --reload --port 8000     # API docs at /docs
python test_generator.py
```

Packaging uses `docgen_backend.spec` (PyInstaller `onedir`).
