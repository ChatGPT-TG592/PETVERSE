from petverse_api.ai.nvidia_nim import NIMUnavailable, generate_pet_dialogue


async def pet_reply(pet: dict, user_message: str) -> dict:
    try:
        text, provider, model = await generate_pet_dialogue(
            pet_name=pet["name"],
            species=pet["species"],
            personality=pet.get("personality", "curious"),
            mood=pet.get("mood", "content"),
            user_message=user_message,
        )
        return {"text": text, "provider": provider, "model": model}
    except (NIMUnavailable, TimeoutError, OSError):
        # Safe, predictable fallback. No simulation side effects.
        return {
            "text": f"{pet['name']} schaut dich neugierig an. Erzähl mir mehr! 🐾",
            "provider": "local_fallback",
            "model": None,
        }
