# Gigi Platform

End-to-end platform built on Google Cloud that enables authenticated users to chat with an AI agent, upload ID documents for modification, and retrieve historical documents. The system combines a React frontend, Python backend, and Vertex AI/Document AI services while following production-grade engineering practices.

## High-Level Architecture
- **Frontend**: React + TypeScript app served via Vite. Handles Google sign-in, chat UI with streaming updates, document uploads, and historical document browsing.
- **Backend**: FastAPI service deployed on Cloud Run. Exposes REST + SSE endpoints for chat, orchestrates Vertex AI Agent interactions, manages Document AI processing, persists state in Firestore, and secures Cloud Storage access.
- **Agent/AI Stack**: Vertex AI Agent Builder using Gemini 2.5 Flash with streaming responses and reasoning traces. Custom tools integrate Document AI for ID parsing and leverage Vertex AI Memory Store for long-term chat context.
- **Data Layer**: Firestore (Native mode) for users, sessions, messages, and audit logs. Cloud Storage buckets for user uploads and generated outputs. Secret Manager for configuration. Cloud Logging/Monitoring/Trace for observability.

## Repository Structure
```
apps/
  backend/
    src/
      core/            # domain models, config, utils
      routers/         # FastAPI routers
      services/        # business logic, agent orchestration
      repositories/    # Firestore, Storage gateways
      schemas/         # Pydantic DTOs
  frontend/            # React app (Vite scaffold)
docs/                  # design docs, ADRs
infra/                 # Terraform IaC for GCP resources
main.py                # uv init stub (will move into backend package)
pyproject.toml         # shared Python toolchain configuration
```

## Toolchain
- **Package management**: `uv` for Python, `pnpm` for frontend.
- **Linting & Formatting**: `ruff`, `mypy`, `pre-commit`/`lefthook` (to add), ESLint/Prettier for frontend.
- **Testing**: `pytest`, `pytest-asyncio`, `httpx` for API tests; Playwright for frontend e2e (later).
- **CI/CD**: GitHub Actions (lint/test on PR, deploy dev on merge to main, promote to prod manually).

## Environments
- **Dev**: Local emulators (Firestore, Storage via Cloud Storage emulator, Identity Platform), optional Cloud Run dev service.
- **Prod**: Cloud Run, managed Firestore, Cloud Storage, Vertex AI, Document AI.

## Getting Started
1. Clone repo and create virtual environment:
   ```bash
   uv venv .venv
   source .venv/bin/activate
   ```
2. Install Python dependencies:
   ```bash
   uv pip sync
   ```
3. Bootstrap frontend:
   ```bash
   cd apps/frontend
   pnpm install
   pnpm dev
   ```
4. Configure GCP credentials:
   ```bash
   gcloud auth application-default login
   gcloud config set project gcp-dev-gigi
   ```
5. Run backend (temporary placeholder):
   ```bash
   uvicorn apps.backend.src.main:app --reload
   ```

## Git Workflow
- Default branch: `main` (prod). Create feature branches: `git checkout -b feat/<slug>`.
- Use Conventional Commits (`feat:`, `fix:`, `chore:`) with small, focused changes.
- Open PRs on GitHub, ensure CI passes, squash & merge.
- Tag releases on prod deploy (`v0.1.0`, etc.).

More detailed docs will live in `docs/` as the project evolves (architecture decision records, API contracts, runbooks).
