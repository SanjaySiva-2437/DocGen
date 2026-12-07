# 📄 DocGen

**Local-first desktop app that reads purchase orders with OCR and an on-device language model, then generates PDF and DOCX business documents. Nothing leaves the machine.**

![License](https://img.shields.io/badge/license-proprietary-red)
![Electron](https://img.shields.io/badge/Electron-desktop-47848F?logo=electron&logoColor=white)
![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=black)
![TypeScript](https://img.shields.io/badge/TypeScript-5-3178C6?logo=typescript&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-SQLite-009688?logo=fastapi&logoColor=white)
![Ollama](https://img.shields.io/badge/Ollama-local%20LLM-000000)
![Platform](https://img.shields.io/badge/platform-Windows-0078D6)

DocGen was built for **ACA Technologies**, a trainer-staffing business that used to produce purchase orders, MoUs, invoices, offer letters and certificates by hand in Word. It is in production use there. Everything runs offline in a single installer: an Electron shell supervises a FastAPI backend, a SQLite database, a Chromium PDF renderer and a local Ollama server.

> **Proprietary.** This repository is shared for evaluation only. See [LICENSE](LICENSE).

---

## What it does

| Area | Capability |
|---|---|
| **Extraction** | Upload a client PO (PDF or DOCX). Text layer first, OCR fallback (Poppler + Tesseract), regex for labelled fields, a fine-tuned 1.1B model for free-form names. A person reviews before anything is generated. |
| **Generation** | Purchase orders, MoUs, offer letters and certificates as PDF (Jinja2 → Chromium). Trainer invoices as DOCX (docxtpl). |
| **Numbering** | Atomic per-type counters: `PO-ACA-0001`, `INVOICE-ACA-0001`, `TRN-0001`, `INT-0001`, `MOU-0001`. |
| **People** | Trainers, MoU companies and interns, with documents auto-linked to their owner by name. |
| **Finance** | Categorised income and expense records, linked to generated invoices. |
| **Operations** | Document history with preview, expiry warnings by email, SMTP sending, password vault, one-click backup and restore. |
| **AI** | `tinyllama-po` (fine-tuned) extracts PO fields; `llama3.2:3b` polishes certificate contribution text. |

## Demo

All screenshots use fictional data produced by a seed script. No client data is in this repository.

| Dashboard | Editor (extraction) |
|---|---|
| ![Dashboard](docs/screenshots/dashboard.png) | ![Editor](docs/screenshots/editor.png) |
| **Creator** | **Trainers** |
| ![Creator](docs/screenshots/creator.png) | ![Trainers](docs/screenshots/trainers.png) |
| **Interns** | **Finance** |
| ![Interns](docs/screenshots/interns.png) | ![Finance](docs/screenshots/finance.png) |

More: [MoU companies](docs/screenshots/mou-companies.png) · [History](docs/screenshots/history.png) · [Warnings](docs/screenshots/warnings.png) · [Passwords](docs/screenshots/passwords.png) · [Settings](docs/screenshots/settings.png)

### Generated output

Real output of the running app (fictional data, signatures and contact details redacted).

| Purchase order | MoU | Internship certificate |
|---|---|---|
| ![PO](docs/samples/purchase-order.png) | ![MoU](docs/samples/mou.png) | ![Certificate](docs/samples/internship-certificate.png) |

## System architecture

![Architecture](docs/architecture/system-architecture.svg)

Electron spawns and supervises the backend and Ollama (reusing an Ollama that is already running), and passes bundled Tesseract/Poppler/Chromium paths to the backend through environment variables. The packaged app runs the backend as a PyInstaller `onedir` build; `app_paths.py` switches between development and frozen data directories (`%APPDATA%\DocGen` when frozen).

| Extraction pipeline | Generation flow |
|---|---|
| ![Extraction](docs/architecture/extraction-pipeline.svg) | ![Flow](docs/architecture/document-flow.svg) |

## Measured numbers

Measured on the repository itself in a Linux container (headless Chromium, no GPU, LLM not loaded). Treat them as indicative, not as a benchmark of the Windows build.

| Metric | Value |
|---|---|
| Generation latency, PO / MoU / offer letter / certificate (PDF) | **0.63 – 0.67 s** median, p90 under 0.72 s (includes a cold Chromium launch per document) |
| Generation latency, trainer invoice (DOCX) | **64 ms** median |
| REST surface | 77 operations over 57 paths |
| Database | 18 tables |
| Code | ~4.5k lines Python, ~6.1k lines TypeScript, ~2.7k lines CSS, 5 document templates |

Extraction round-trip on three generated POs (regex + OCR stage only, LLM stage unavailable in the container): quantity, rate, total, GSTIN, PAN and trainer email were recovered on 3 of 3. Dates, location and the three LLM fields came back empty, so they are shown as gaps for review. This is a self-consistency test on generated documents, not an accuracy claim on real client POs. Details in [extraction/README](docs/extraction.md).

## Repository structure

| Module | Description | Docs |
|---|---|---|
| [`backend/`](backend) | FastAPI service: routes, services, SQLAlchemy models, document templates | [backend/README](backend/README.md) |
| [`frontend/`](frontend) | React 19 + TypeScript UI, 11 pages | [frontend/README](frontend/README.md) |
| [`electron/`](electron) | Desktop shell, process supervision, packaging hooks | [electron/README](electron/README.md) |
| [`ml/`](ml) | Fine-tuned PO extractor and certificate refinement: method and configuration | [ml/README](ml/README.md) |
| [`docs/`](docs) | Diagrams, screenshots, sample output, extraction notes | [docs/extraction.md](docs/extraction.md) |
| `installer.iss` | Inno Setup script (disk-spanned installer for the large bundle) | n/a |

## Tech stack

| Layer | Technology |
|---|---|
| Desktop | Electron, electron-builder, Inno Setup |
| Frontend | React 19, TypeScript, Vite, Tailwind CSS 4, Framer Motion, Recharts |
| Backend | FastAPI, Uvicorn, SQLAlchemy, SQLite, Pydantic |
| Documents | Jinja2, Playwright/Chromium (PDF), docxtpl and python-docx (DOCX) |
| Extraction | pdfplumber, pdf2image, Poppler, Tesseract, regex |
| AI | Ollama, TinyLlama-1.1B QLoRA (GGUF q8_0), Llama 3.2 3B |
| Packaging | PyInstaller (`onedir`) |

## Run from source

Requirements: Node 20+, Python 3.11+, and optionally [Ollama](https://ollama.com), Tesseract and Poppler for the AI and OCR features.

```bash
# backend
cd backend
python -m venv venv && venv\Scripts\activate      # source venv/bin/activate on Linux/macOS
pip install -r requirements.txt
playwright install chromium
uvicorn main:app --port 8000

# frontend (second terminal)
cd frontend && npm install && npm run dev

# desktop shell (third terminal, from repo root)
npm install && npm run electron:dev
```

`run-dev.bat` / `run-dev.ps1` start the whole stack on Windows. The extraction router is optional: if Tesseract or Poppler are missing the backend logs a warning and starts without it.

The fine-tuned model weights are not included. Without them the Editor still extracts labelled fields by regex; see [ml/README](ml/README.md).

## Roadmap

- [x] PO, MoU, invoice, offer letter, certificate generation
- [x] OCR + regex + LLM extraction pipeline
- [x] Trainer, MoU company and intern tracking with auto-linking
- [x] Finance tracking, warnings, backup and restore
- [x] Offline Windows installer
- [ ] Date and location patterns tuned to the generated PO layout
- [ ] Held-out evaluation set for the extraction model, with published field-level accuracy
- [ ] Automated end-to-end tests in CI

## Team

| Contributor | Role |
|---|---|
| [Sanjay Siva](https://github.com/SanjaySiva-2437) | Backend, document engine, extraction pipeline, packaging |
| Sarvesh Sathyanarayanan | Frontend |
| Sanchai | ML collaboration |

## License

Copyright (c) 2026 Sanjay Siva. All rights reserved. Proprietary and confidential: no use, copying, modification or distribution without written permission. See [LICENSE](LICENSE).
