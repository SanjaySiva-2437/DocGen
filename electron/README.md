# Electron shell

`main.js` is the process supervisor for the whole app.

- Spawns the backend and the bundled Ollama server; if an Ollama is already listening on port 11434 it uses that instead of starting a second copy.
- Passes `PLAYWRIGHT_BROWSERS_PATH`, `TESSERACT_PATH` and `POPPLER_PATH` to the backend so Chromium, OCR and PDF rasterisation run from the bundle, with nothing installed system-wide.
- Loads the Vite dev server in development and the built `frontend/dist` when packaged.
- Stops child processes when the window closes.

Packaging: `npm run dist` builds the frontend and runs electron-builder (`extraResources`: backend, ollama, playwright-browsers). `installer.iss` wraps the result in an Inno Setup installer with disk spanning, because the bundle (models and Chromium) exceeds single-file limits.
