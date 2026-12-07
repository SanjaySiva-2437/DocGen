from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import health, documents, history
from models.database import Base, engine
from models import schemas
from routes import trainers, email as email_routes, warnings, settings, received_documents, mou_companies, ai, finance, interns, passwords, backup


Base.metadata.create_all(bind=engine)

# Optional module: PO field extraction (OCR + regex + on-device LLM).
# It needs Tesseract, Poppler and the `tinyllama-po` Ollama model. When
# those aren't installed (e.g. the lean installer build), the rest of
# the app still starts normally and the Editor page simply reports that
# extraction is unavailable.
try:
    from routes import extraction
except Exception as exc:  # missing OCR binaries or optional packages
    extraction = None
    print(f"[docgen] extraction module disabled: {exc}")

app = FastAPI(title="DocGen Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["Content-Disposition", "X-Document-Id"],
)

app.include_router(health.router)
app.include_router(documents.router)
if extraction is not None:
    app.include_router(extraction.router)
app.include_router(history.router)
app.include_router(trainers.router)
app.include_router(email_routes.router)
app.include_router(warnings.router)
app.include_router(settings.router)
app.include_router(received_documents.router)
app.include_router(mou_companies.router)
app.include_router(ai.router)
app.include_router(finance.router)
app.include_router(interns.router)
app.include_router(passwords.router)
app.include_router(backup.router)


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)