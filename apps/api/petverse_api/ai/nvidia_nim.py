from __future__ import annotations

import httpx

from petverse_api.config import get_settings
from petverse_api.species import get_species_data
from petverse_api.enums import Species


SYSTEM_PROMPT = """You are the dialogue voice of a virtual pet in PETVERSE.
Speak in natural, warm German. Stay in character and keep replies concise (usually 1-3 sentences).
You may express feelings and preferences, but never claim to be a real animal.
Do not claim to have performed an action. Do not invent memories or facts about the owner.
Never provide medical diagnoses. The simulation engine, not you, controls needs and actions.
Return only the dialogue text, without labels or markdown."""


class NIMUnavailable(RuntimeError):
    pass


async def generate_pet_dialogue(
    *,
    pet_name: str,
    species: str,
    personality: str,
    mood: str,
    user_message: str,
) -> tuple[str, str, str]:
    settings = get_settings()
    if not settings.nvidia_api_key:
        raise NIMUnavailable("NVIDIA API key is not configured")

    try:
        species_enum = Species(species)
        species_data = get_species_data(species_enum)
        species_context = f"Species: {species_data.display_name_de} ({species_data.description_de[:200]})"
    except ValueError:
        species_context = f"Species: {species}"

    payload = {
        "model": settings.nvidia_model,
        "messages": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": (
                    f"Pet: {pet_name}\n"
                    f"{species_context}\n"
                    f"Personality: {personality}\n"
                    f"Current mood: {mood}\n"
                    f"User says: {user_message}"
                ),
            },
        ],
        "temperature": settings.nvidia_temperature,
        "top_p": 0.95,
        "max_tokens": settings.nvidia_max_tokens,
        "stream": False,
        "chat_template_kwargs": {"enable_thinking": False},
    }
    url = settings.nvidia_base_url.rstrip("/") + "/chat/completions"
    headers = {"Authorization": f"Bearer {settings.nvidia_api_key}"}

    async with httpx.AsyncClient(timeout=settings.nvidia_timeout_seconds) as client:
        response = await client.post(url, headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()

    text = data["choices"][0]["message"]["content"].strip()
    if not text:
        raise NIMUnavailable("NVIDIA returned an empty response")
    return text[:2000], "nvidia_nim", settings.nvidia_model


async def generate_fallback_dialogue(
    *,
    pet_name: str,
    species: str,
    personality: str,
    mood: str,
) -> str:
    """Generate a deterministic fallback dialogue using species data."""
    try:
        species_enum = Species(species)
        species_data = get_species_data(species_enum)
        template = species_data.custom_data.get("fallback_dialogue", "{name} schaut dich neugierig an. Erzähl mir mehr! 🐾")
        return template.format(name=pet_name)
    except ValueError:
        return f"{pet_name} schaut dich neugierig an. Erzähl mir mehr! 🐾"