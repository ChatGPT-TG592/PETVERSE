# Contributing to PETVERSE

Thank you for your interest in contributing to PETVERSE! This document outlines the process for contributing to the project.

## Code of Conduct

By participating in this project, you agree to abide by our Code of Conduct:
- Be respectful and inclusive
- Welcome newcomers and help them learn
- Focus on constructive criticism
- Accept feedback gracefully

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/YOUR_USERNAME/PETVERSE.git`
3. Create a feature branch: `git checkout -b feature/amazing-feature`
4. Make your changes
5. Run tests and linting
6. Commit your changes: `git commit -m 'Add amazing feature'`
7. Push to your branch: `git push origin feature/amazing-feature`
7. Open a Pull Request

## Development Setup

See [README.md](README.md#quick-start-development) for detailed setup instructions.

## Coding Standards

### Python (Backend)
- **Formatter:** `ruff format`
- **Linter:** `ruff check`
- **Type Checking:** `mypy` (configured in pyproject.toml)
- **Test Framework:** `pytest` with `pytest-asyncio`
- **Target Python:** 3.12+

### TypeScript (Frontend)
- **Formatter:** Prettier (via ESLint)
- **Linter:** ESLint with TypeScript rules
- **Type Checking:** `tsc --noEmit`
- **Target:** ES2022, React 18

### Git Commits
Follow [Conventional Commits](https://www.conventionalcommits.org/):
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation changes
- `style:` Formatting, missing semicolons, etc.
- `refactor:` Code restructuring
- `test:` Adding tests
- `chore:` Maintenance tasks

Example: `feat: add koala species with custom dialogue`

## Pull Request Process

1. Ensure your PR targets the `main` branch
2. Update documentation if needed
3. Add tests for new functionality
4. Ensure all CI checks pass
5. Request review from maintainers
6. Address review feedback
7. Squash and merge when approved

## Testing

### Backend Tests
```bash
cd apps/api
pytest -v --cov=petverse_api
```

### Frontend Tests
```bash
cd apps/web
npm run test
```

### Integration Tests
Run the full test suite:
```bash
# From project root
./run_tests.sh  # If available
```

## Adding New Species

To add a new species:

1. Add the species to `petverse_api/enums.py` (Species enum)
2. Add species data to `petverse_api/species.py` with:
   - Display names (EN/DE)
   - Descriptions (EN/DE)
   - Base personality
   - Base needs (hunger, thirst, energy, happiness, cleanliness, stimulation)
   - Decay rates per hour
   - Action modifiers
   - Model path and animation set
   - Size category and lifespan
   - Special traits
   - Custom data (fallback dialogue, etc.)
3. Add 3D model to `apps/web/public/models/{species}.glb`
4. Update species configuration in `PetScene.tsx`
5. Add tests in `tests/test_species.py`
6. Update documentation

## Architecture Guidelines

- **Separation of Concerns:** Simulation logic is separate from AI and persistence
- **Deterministic Simulation:** Needs/behavior must be fully deterministic and AI-independent
- **Owner Scoping:** All database queries must be scoped to the authenticated owner
- **Security First:** Validate all inputs, sanitize outputs, use parameterized queries
- **Graceful Degradation:** AI features must have local fallbacks

## Reporting Issues

Use GitHub Issues with:
- Clear title and description
- Steps to reproduce
- Expected vs actual behavior
- Environment details (OS, Python/Node versions)
- Screenshots if applicable

## Security Issues

Report security vulnerabilities privately to the maintainers. Do not open public issues for security problems.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

### Original Contributing Guidelines
- Use feature branches; do not push directly to `main`.
- Keep simulation deterministic and independent from AI.
- Add tests for behavior, security, and API changes.
- Never commit secrets, credentials, private user data, or generated build artifacts.
- Keep pull requests focused and document user-visible changes.