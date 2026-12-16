# PETVERSE

**A world for your little friend.**

PETVERSE is a private virtual-pet simulation featuring animated 3D creatures, a deterministic needs/behavior engine, and optional AI-powered conversations through NVIDIA NIM.

> **Project status:** Active development. Core features implemented, YunoHost packaging ready.

## Features

- 🐾 **11 Unique Species** – Dog, Cat, Parrot, Hamster, Tortoise, Guinea Pig, Rabbit, Hedgehog, Salamander, **Koala** (with special description mentioning Frau Lorsbach vom CKR)
- 🎮 **3D Interactive Creatures** – Species-specific models with animations using Three.js / React Three Fiber
- 🧠 **Deterministic Simulation** – Needs (hunger, thirst, energy, happiness, cleanliness, stimulation) decay over time based on species-specific rates
- 🤖 **AI-Powered Dialogue** – Optional NVIDIA NIM integration for natural conversations (with local fallback)
- 💾 **Persistent Memory** – Pets remember interactions, form preferences, and recall milestones
- 🏆 **Progression System** – Experience points, levels, and unlockable content
- 🔐 **Owner-Scoped Security** – Every pet belongs to exactly one authenticated owner
- 🏠 **YunoHost Ready** – Complete packaging with SSO/LDAP integration, backup/restore, systemd service
- 📱 **Responsive UI** – Works on desktop and mobile

## Stack

- **Frontend:** React 18, TypeScript, Vite, Tailwind CSS, Three.js / React Three Fiber, Zustand
- **Backend:** Python 3.12+, FastAPI, SQLAlchemy 2.0, Alembic, Pydantic
- **Database:** PostgreSQL (production), SQLite (development)
- **AI:** NVIDIA NIM chat-completions API (OpenAI-compatible)
- **Deployment:** YunoHost on Debian ARM64 / Raspberry Pi 5

## Quick Start (Development)

1. **Copy environment config:**
   ```bash
   cp .env.example .env
   # Edit .env with your settings
   ```

2. **Start Backend:**
   ```bash
   cd apps/api
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   pip install -e ".[dev]"
   uvicorn petverse_api.main:app --reload
   ```

3. **Start Frontend:**
   ```bash
   cd apps/web
   npm install
   npm run dev
   ```

4. **Open http://localhost:5173** and adopt your first pet!

The AI integration is optional. Without an NVIDIA key, PETVERSE returns a deterministic local dialogue fallback.

## Species

| Species | Personality | Size | Lifespan | Special Traits |
|---------|-------------|------|----------|----------------|
| Dog | Playful | Medium | 13 years | Loyal, Trainable, Social, Protective |
| Cat | Independent | Small | 15 years | Independent, Clean, Agile, Nocturnal |
| Parrot | Curious | Small | 50 years | Vocal, Intelligent, Social, Long-lived |
| Hamster | Curious | Tiny | 3 years | Nocturnal, Hoarder, Burrower, Solitary |
| Tortoise | Calm | Small | 80 years | Long-lived, Slow, Basking, Herbivore |
| Guinea Pig | Affectionate | Small | 7 years | Social, Vocal, Herbivore, Prey Animal |
| Rabbit | Energetic | Small | 10 years | Social, Energetic, Burrower, Herbivore |
| Hedgehog | Shy | Small | 5 years | Nocturnal, Solitary, Insectivore, Spiny |
| Salamander | Calm | Small | 15 years | Amphibious, Regenerative, Moist Skin, Carnivore |
| **Koala** | **Lazy** | **Medium** | **12 years** | **Nocturnal, Arboreal, Specialist Diet, Sleepy, Strong Grip** |

**Koala Description:** "Ein schläfriger Eukalyptus-Spezialist aus Australien. Koalas schlafen bis zu 20 Stunden am Tag, fressen nur Eukalyptusblätter und haben einen überraschend starken Griff. Frau Lorsbach vom CKR schwärmt immer wieder von ihrer geduldigen Art und dem sanften Eukalyptus-Duft, der sie umgibt, wenn man sie streichelt."

## NVIDIA NIM Integration

- **Default Model:** `nvidia/nemotron-3.5-lightning-30b-a3b`
- **Endpoint:** `https://integrate.api.nvidia.com/v1/chat/completions`
- **API Key:** Keep `NVIDIA_API_KEY` on the server only (in `.env` or YunoHost secrets). Never put it in frontend variables or commit it to Git.

## Security Principles

- Every pet belongs to exactly one authenticated owner
- All pet queries must be scoped by the authenticated owner
- AI output is dialogue only; it cannot execute simulation actions or write database records
- Simulation state is deterministic and independent of AI availability
- External AI use must be disclosed and configurable
- JWT-based authentication with YunoHost SSO/LDAP integration
- Rate limiting, CORS, and secure headers configured

## Project Structure

```
PETVERSE/
├── apps/
│   ├── api/                 # FastAPI backend
│   │   ├── petverse_api/    # Main package
│   │   │   ├── ai/          # NVIDIA NIM integration
│   │   │   ├── models/      # SQLAlchemy models
│   │   │   ├── routes.py    # API endpoints
│   │   │   ├── services.py  # Business logic
│   │   │   ├── simulation.py # Needs/behavior engine
│   │   │   ├── species.py   # Species data & configs
│   │   │   ├── auth.py      # Authentication
│   │   │   └── database.py  # DB session management
│   │   ├── alembic/         # Database migrations
│   │   └── tests/           # Pytest suite
│   └── web/                 # React frontend
│       ├── src/
│       │   ├── components/  # React components
│       │   ├── hooks/       # Custom hooks
│       │   ├── store/       # Zustand state
│       │   ├── api/         # API client
│       │   └── types/       # TypeScript types
│       └── package.json
├── packaging/
│   └── yunohost/            # YunoHost packaging
│       ├── manifest.json
│       ├── scripts/         # install, backup, restore, upgrade, remove
│       └── conf/            # nginx config template
├── docs/
│   ├── AI.md
│   ├── ARCHITECTURE.md
│   ├── DEPLOYMENT.md
│   └── SECURITY.md
├── .env.example
├── LICENSE
└── README.md
```

## API Endpoints

### Pets
- `GET /api/v1/health` – Health check
- `GET /api/v1/species` – List all species
- `GET /api/v1/species/{species_id}` – Get species details
- `POST /api/v1/pets` – Adopt a new pet
- `GET /api/v1/pets` – List user's pets
- `GET /api/v1/pets/{pet_id}` – Get pet details (with real-time needs)
- `POST /api/v1/pets/{pet_id}/action` – Perform action (feed, water, pet, play, clean, medicine)
- `POST /api/v1/pets/{pet_id}/dialogue` – Chat with pet
- `GET /api/v1/pets/{pet_id}/memories` – List pet memories
- `POST /api/v1/pets/{pet_id}/memories` – Add custom memory
- `DELETE /api/v1/pets/{pet_id}/memories/{memory_id}` – Delete memory
- `GET /api/v1/pets/{pet_id}/interactions` – List interaction history

### Authentication
- JWT Bearer token in Authorization header
- YunoHost SSO via `X-Yunohost-User` and `X-Yunohost-UID` headers

## Development

### Running Tests
```bash
cd apps/api
pytest -v
```

### Database Migrations
```bash
cd apps/api
alembic -c alembic.ini revision --autogenerate -m "description"
alembic -c alembic.ini upgrade head
```

### Code Quality
```bash
cd apps/api
ruff check .
ruff format .

cd apps/web
npm run lint
```

## Deployment (YunoHost)

1. **Build the package:**
   ```bash
   cd packaging/yunohost
   # Create .deb or install directly with yunohost-app
   ```

2. **Install on YunoHost:**
   ```bash
   yunohost app install https://github.com/ChatGPT-TG592/PETVERSE --branch main
   ```

3. **Configure:**
   - Domain and path
   - Public/private access
   - NVIDIA API key (optional)
   - Secret key (auto-generated)

The package handles:
- PostgreSQL database setup
- Python virtual environment
- Frontend build (Vite + Tailwind)
- Systemd service with security hardening
- NGINX reverse proxy with SPA fallback
- YunoHost SSO/LDAP integration
- Backup/restore/upgrade hooks

## License

MIT License – see `LICENSE` file for details.

## Contributing

See `CONTRIBUTING.md` for guidelines.

---

**Made with ❤️ for virtual pet lovers everywhere.**