from petverse_api.ai.nvidia_nim import NIMUnavailable, generate_pet_dialogue, generate_fallback_dialogue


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
        fallback_text = await generate_fallback_dialogue(
            pet_name=pet["name"],
            species=pet["species"],
            personality=pet.get("personality", "curious"),
            mood=pet.get("mood", "content"),
        )
        return {"text": fallback_text, "provider": "local_fallback", "model": None}