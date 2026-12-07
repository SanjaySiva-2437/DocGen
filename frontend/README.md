# Frontend

React 19 + TypeScript single-page app, built with Vite and styled with Tailwind CSS 4 and per-page CSS. It talks to the backend over HTTP on `127.0.0.1:8000`.

## Pages

| Route | Purpose |
|---|---|
| `/` Dashboard | Counts, recent documents, finance chart (Recharts) |
| `/editor` | Upload a PO, review extracted fields, generate the output |
| `/creator` | Create any document type from a schema-driven form |
| `/trainers` | Trainer records, documents and invoice flow |
| `/mou-companies` | Partner companies and MoUs |
| `/interns` | Interns, offer letters, certificates |
| `/finance` | Income and expense records by category |
| `/history` | All generated documents with in-app preview |
| `/warnings` | Expiry and follow-up warnings, email dispatch |
| `/passwords` | Local password vault |
| `/settings` | SMTP, company defaults, backup and restore |

## Notes

- **Hash routing** (`/#/route`) so the packaged app works from `file://` without a server rewrite.
- **Lazy-loaded pages** (`lazyPages.ts`) keep first paint fast inside Electron.
- `pages/Editor` is split into hooks (`useExtract`, `useGenerate`, `usePdfSelection`, `useSendEmail`) and presentational components.
- Motion via Framer Motion.

## Scripts

```bash
npm install
npm run dev        # Vite on :5173
npm run build      # type-check and production build into dist/
```
