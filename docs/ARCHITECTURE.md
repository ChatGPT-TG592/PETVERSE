# Architecture

The browser owns presentation and real-time rendering. The API owns identity, persistence, simulation timestamps, and AI provider access.

## Boundaries
- `pet-engine`: deterministic needs, progression, species rules.
- `behavior-engine`: finite-state behavior selection.
- `rendering-engine`: Three.js scene and asset loading.
- `animation-engine`: animation state machine.
- `dialogue-engine`: prompt construction and response validation.
- `memory-engine`: user-visible, editable pet memories.

AI must never own authoritative simulation state. AI output is untrusted text and cannot trigger database writes or gameplay actions.
