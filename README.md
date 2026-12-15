# PETVERSE

**A world for your little friend.**

PETVERSE is a private virtual-pet simulation featuring animated 3D creatures, a deterministic needs/behavior engine, and optional AI-powered conversations through NVIDIA NIM.

> **Project status:** foundation scaffold. This repository is not production-ready yet.

## Stack
- Frontend: React, TypeScript, Vite, Tailwind CSS, Three.js / React Three Fiber
- Backend: Python 3.12+, FastAPI, SQLAlchemy 2, Alembic
- Database: PostgreSQL
- AI: NVIDIA NIM chat-completions API (OpenAI-compatible)
- Deployment target: YunoHost on Debian ARM64 / Raspberry Pi 5

## Quick start (development)
1. Copy `.env.example` to `.env` and configure PostgreSQL and (optionally) `NVIDIA_API_KEY`.
2. Backend: `cd apps/api && python -m venv .venv && . .venv/bin/activate && pip install -e . && uvicorn petverse_api.main:app --reload`
3. Frontend: `cd apps/web && npm install && npm run dev`

The AI integration is optional. Without an NVIDIA key, PETVERSE returns a deterministic local dialogue fallback.

## NVIDIA NIM
Default model: `nvidia/nemotron-3.5-lightning-30b-a3b`.

The backend sends requests to `https://integrate.api.nvidia.com/v1/chat/completions`. Keep `NVIDIA_API_KEY` on the server only. Never put it in frontend variables or commit it to Git.

## Security principles
- Every pet belongs to exactly one authenticated owner.
- All pet queries must be scoped by the authenticated owner.
- AI output is dialogue only; it cannot execute simulation actions or write database records.
- Simulation state is deterministic and independent of AI availability.
- External AI use must be disclosed and configurable.

## Planned species
Dog, cat, parrot, hamster, tortoise, guinea pig, rabbit, hedgehog, salamander.

## License
See `LICENSE`.
