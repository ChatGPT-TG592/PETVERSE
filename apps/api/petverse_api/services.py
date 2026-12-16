from datetime import datetime, timezone
from typing import TYPE_CHECKING
from uuid import UUID

from petverse_api.enums import ActionType, BehaviorState, Mood, Species
from petverse_api.models import Interaction, Memory, Pet
from petverse_api.repositories import InteractionRepository, MemoryRepository, PetRepository
from petverse_api.simulation import (
    Needs,
    advance_needs,
    apply_action,
    calculate_behavior_state,
    calculate_experience_reward,
    calculate_mood,
)

if TYPE_CHECKING:
    from sqlalchemy.ext.asyncio import AsyncSession


class PetService:
    def __init__(self, session: "AsyncSession"):
        self.session = session
        self.pet_repo = PetRepository(session)
        self.memory_repo = MemoryRepository(session)
        self.interaction_repo = InteractionRepository(session)

    async def get_pet_with_needs(self, pet_id: UUID, owner_id: UUID) -> Pet | None:
        pet = await self.pet_repo.get_by_id(pet_id, owner_id)
        if not pet:
            return None
        await self._update_needs_from_time(pet)
        return pet

    async def list_pets(self, owner_id: UUID) -> list[Pet]:
        pets = await self.pet_repo.list_by_owner(owner_id)
        for pet in pets:
            await self._update_needs_from_time(pet)
        return pets

    async def adopt_pet(self, owner_id: UUID, name: str, species: Species) -> Pet:
        pet = await self.pet_repo.create(owner_id=owner_id, name=name, species=species)
        await self._create_initial_memory(pet)
        return pet

    async def perform_action(
        self,
        pet_id: UUID,
        owner_id: UUID,
        action_type: str,
        user_message: str | None = None,
    ) -> tuple[Pet, str | None, int]:
        pet = await self.pet_repo.get_by_id(pet_id, owner_id)
        if not pet:
            raise ValueError("Pet not found")

        await self._update_needs_from_time(pet)

        needs_before = Needs.from_pet(pet)
        needs_after = apply_action(needs_before, action_type, pet.species)
        await self.pet_repo.update_needs(pet, needs_after)

        mood = calculate_mood(needs_after)
        behavior = calculate_behavior_state(needs_after, mood)
        await self.pet_repo.update_mood_and_behavior(pet, Mood(mood), BehaviorState(behavior))

        xp = calculate_experience_reward(action_type, needs_before, needs_after)
        await self.pet_repo.add_experience(pet, xp)

        pet_response = None
        if action_type in ("pet", "play", "feed"):
            pet_response = await self._generate_contextual_response(pet, action_type, needs_after)

        await self.interaction_repo.create(
            pet_id=pet_id,
            action_type=action_type,
            user_message=user_message,
            pet_response=pet_response,
            needs_before=needs_before.to_dict(),
            needs_after=needs_after.to_dict(),
        )

        await self._maybe_create_memory(pet, action_type, needs_before, needs_after)

        await self.pet_repo.update_last_interaction(pet)

        return pet, pet_response, xp

    async def dialogue(self, pet_id: UUID, owner_id: UUID, message: str) -> tuple[Pet, str, str, str | None]:
        from petverse_api.dialogue import pet_reply

        pet = await self.pet_repo.get_by_id(pet_id, owner_id)
        if not pet:
            raise ValueError("Pet not found")

        await self._update_needs_from_time(pet)

        needs_before = Needs.from_pet(pet)

        reply = await pet_reply(
            {
                "name": pet.name,
                "species": pet.species.value,
                "personality": pet.personality,
                "mood": pet.mood.value,
            },
            message,
        )

        needs_after = Needs.from_pet(pet)
        needs_after.happiness = min(100, needs_after.happiness + 3)
        needs_after.stimulation = min(100, needs_after.stimulation + 5)
        needs_after.clamp()
        await self.pet_repo.update_needs(pet, needs_after)

        mood = calculate_mood(needs_after)
        behavior = calculate_behavior_state(needs_after, mood)
        await self.pet_repo.update_mood_and_behavior(pet, Mood(mood), BehaviorState(behavior))

        await self.interaction_repo.create(
            pet_id=pet_id,
            action_type="dialogue",
            user_message=message,
            pet_response=reply["text"],
            needs_before=needs_before.to_dict(),
            needs_after=needs_after.to_dict(),
        )

        await self.pet_repo.update_last_interaction(pet)

        return pet, reply["text"], reply["provider"], reply.get("model")

    async def get_memories(self, pet_id: UUID, owner_id: UUID, limit: int = 50) -> list[Memory]:
        pet = await self.pet_repo.get_by_id(pet_id, owner_id)
        if not pet:
            raise ValueError("Pet not found")
        return await self.memory_repo.list_by_pet(pet_id, limit=limit)

    async def add_memory(
        self, pet_id: UUID, owner_id: UUID, content: str, memory_type: str, importance: int = 5
    ) -> Memory:
        pet = await self.pet_repo.get_by_id(pet_id, owner_id)
        if not pet:
            raise ValueError("Pet not found")
        return await self.memory_repo.create(pet_id=pet_id, content=content, memory_type=memory_type, importance=importance)

    async def delete_memory(self, pet_id: UUID, owner_id: UUID, memory_id: UUID) -> bool:
        pet = await self.pet_repo.get_by_id(pet_id, owner_id)
        if not pet:
            raise ValueError("Pet not found")
        return await self.memory_repo.delete(memory_id, pet_id)

    async def get_interactions(self, pet_id: UUID, owner_id: UUID, limit: int = 100) -> list[Interaction]:
        pet = await self.pet_repo.get_by_id(pet_id, owner_id)
        if not pet:
            raise ValueError("Pet not found")
        return await self.interaction_repo.list_by_pet(pet_id, limit=limit)

    async def _update_needs_from_time(self, pet: Pet) -> None:
        now = datetime.now(timezone.utc)
        elapsed = (now - pet.last_needs_update_at).total_seconds()
        if elapsed > 60:
            needs = advance_needs(Needs.from_pet(pet), elapsed, pet.species)
            await self.pet_repo.update_needs(pet, needs)
            mood = calculate_mood(needs)
            behavior = calculate_behavior_state(needs, mood)
            await self.pet_repo.update_mood_and_behavior(pet, Mood(mood), BehaviorState(behavior))

    async def _generate_contextual_response(self, pet: Pet, action_type: str, needs: Needs) -> str:
        responses = {
            "feed": [
                f"{pet.name} mampft genüsslich. 🍽️",
                f"Mmmh, lecker! {pet.name} ist dankbar. 😋",
                f"{pet.name} schleckt den Napf sauber. ✨",
            ],
            "water": [
                f"{pet.name} trinkt gierig. 💧",
                f"Erfrischend! {pet.name} wirkt belebt. 💦",
            ],
            "pet": [
                f"{pet.name} schnurrt vor Zufriedenheit. 💕",
                f"{pet.name} lehnt sich an deine Hand. 🤲",
                f"Ein zufriedenes Seufzen entfährt {pet.name}. 😌",
            ],
            "play": [
                f"{pet.name} tobt fröhlich herum! 🎮",
                f"Was für ein Spaß! {pet.name} ist ganz aufgeregt. 🎉",
                f"{pet.name} macht einen Freudensprung! ✨",
            ],
            "clean": [
                f"{pet.name} fühlt sich frisch und sauber. 🛁",
                f"Das tut gut! {pet.name} putzt sich gleich nach. ✨",
            ],
        }
        import random
        return random.choice(responses.get(action_type, [f"{pet.name} reagiert. 🐾"]))

    async def _create_initial_memory(self, pet: Pet) -> None:
        await self.memory_repo.create(
            pet_id=pet.id,
            content=f"Ich wurde von meinem Menschen adoptiert und heiße jetzt {pet.name}!",
            memory_type="adoption",
            importance=10,
        )

    async def _maybe_create_memory(
        self, pet: Pet, action_type: str, needs_before: Needs, needs_after: Needs
    ) -> None:
        import random
        if random.random() < 0.15:
            memories = {
                "feed": f"{pet.name} erinnert sich an das leckere Futter von heute.",
                "play": f"{pet.name} träumt noch von dem tollen Spiel.",
                "pet": f"{pet.name} genießt die Erinnerung an die Streicheleinheiten.",
                "clean": f"{pet.name} fühlt sich noch immer frisch und sauber.",
            }
            if action_type in memories:
                await self.memory_repo.create(
                    pet_id=pet.id,
                    content=memories[action_type],
                    memory_type="interaction",
                    importance=3,
                )