from datetime import datetime, timezone
from typing import TYPE_CHECKING
from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from petverse_api.enums import ActionType, BehaviorState, Mood, NeedType, Species
from petverse_api.models import Interaction, Memory, Pet, User
from petverse_api.species import get_species_data

if TYPE_CHECKING:
    from petverse_api.simulation import Needs


class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, user_id: UUID) -> User | None:
        result = await self.session.execute(select(User).where(User.id == user_id))
        return result.scalar_one_or_none()

    async def get_by_yunohost_uid(self, yunohost_uid: str) -> User | None:
        result = await self.session.execute(select(User).where(User.yunohost_uid == yunohost_uid))
        return result.scalar_one_or_none()

    async def create(self, *, yunohost_uid: str | None, username: str, display_name: str | None = None, email: str | None = None) -> User:
        user = User(yunohost_uid=yunohost_uid, username=username, display_name=display_name, email=email)
        self.session.add(user)
        await self.session.flush()
        return user

    async def get_or_create_from_sso(self, *, yunohost_uid: str, username: str, display_name: str | None = None, email: str | None = None) -> User:
        user = await self.get_by_yunohost_uid(yunohost_uid)
        if user:
            user.last_login_at = datetime.now(timezone.utc)
            if display_name:
                user.display_name = display_name
            if email:
                user.email = email
            await self.session.flush()
            return user
        return await self.create(yunohost_uid=yunohost_uid, username=username, display_name=display_name, email=email)


class PetRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_id(self, pet_id: UUID, owner_id: UUID) -> Pet | None:
        result = await self.session.execute(select(Pet).where(Pet.id == pet_id, Pet.owner_id == owner_id))
        return result.scalar_one_or_none()

    async def get_by_id_unscoped(self, pet_id: UUID) -> Pet | None:
        result = await self.session.execute(select(Pet).where(Pet.id == pet_id))
        return result.scalar_one_or_none()

    async def list_by_owner(self, owner_id: UUID) -> list[Pet]:
        result = await self.session.execute(select(Pet).where(Pet.owner_id == owner_id).order_by(Pet.born_at.desc()))
        return list(result.scalars().all())

    async def create(self, *, owner_id: UUID, name: str, species: Species, personality: str | None = None) -> Pet:
        species_data = get_species_data(species)
        base_needs = species_data.base_needs
        pet = Pet(
            owner_id=owner_id,
            name=name,
            species=species,
            personality=personality or species_data.base_personality.value,
            hunger=base_needs["hunger"],
            thirst=base_needs["thirst"],
            energy=base_needs["energy"],
            happiness=base_needs["happiness"],
            cleanliness=base_needs["cleanliness"],
            stimulation=base_needs["stimulation"],
            last_needs_update_at=datetime.now(timezone.utc),
        )
        self.session.add(pet)
        await self.session.flush()
        return pet

    async def update_needs(self, pet: Pet, needs: "Needs") -> Pet:
        pet.hunger = needs.hunger
        pet.thirst = needs.thirst
        pet.energy = needs.energy
        pet.happiness = needs.happiness
        pet.cleanliness = needs.cleanliness
        pet.stimulation = needs.stimulation
        pet.last_needs_update_at = datetime.now(timezone.utc)
        await self.session.flush()
        return pet

    async def update_mood_and_behavior(self, pet: Pet, mood: Mood, behavior_state: BehaviorState) -> Pet:
        pet.mood = mood
        pet.behavior_state = behavior_state
        await self.session.flush()
        return pet

    async def add_experience(self, pet: Pet, amount: int) -> Pet:
        pet.experience += amount
        new_level = 1 + pet.experience // 1000
        if new_level > pet.level:
            pet.level = new_level
        await self.session.flush()
        return pet

    async def update_last_interaction(self, pet: Pet) -> Pet:
        pet.last_interaction_at = datetime.now(timezone.utc)
        await self.session.flush()
        return pet


class MemoryRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def list_by_pet(self, pet_id: UUID, *, limit: int = 50, include_expired: bool = False) -> list[Memory]:
        from sqlalchemy import and_
        query = select(Memory).where(Memory.pet_id == pet_id)
        if not include_expired:
            query = query.where((Memory.expires_at.is_(None)) | (Memory.expires_at > datetime.now(timezone.utc)))
        query = query.order_by(Memory.importance.desc(), Memory.created_at.desc()).limit(limit)
        result = await self.session.execute(query)
        return list(result.scalars().all())

    async def create(
        self,
        *,
        pet_id: UUID,
        content: str,
        memory_type: str,
        importance: int = 5,
        expires_at: datetime | None = None,
    ) -> Memory:
        memory = Memory(
            pet_id=pet_id,
            content=content,
            memory_type=memory_type,
            importance=importance,
            expires_at=expires_at,
        )
        self.session.add(memory)
        await self.session.flush()
        return memory

    async def delete(self, memory_id: UUID, pet_id: UUID) -> bool:
        from sqlalchemy import delete
        result = await self.session.execute(delete(Memory).where(Memory.id == memory_id, Memory.pet_id == pet_id))
        return result.rowcount > 0


class InteractionRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(
        self,
        *,
        pet_id: UUID,
        action_type: str,
        user_message: str | None = None,
        pet_response: str | None = None,
        needs_before: dict,
        needs_after: dict,
    ) -> Interaction:
        interaction = Interaction(
            pet_id=pet_id,
            action_type=action_type,
            user_message=user_message,
            pet_response=pet_response,
            needs_before=needs_before,
            needs_after=needs_after,
        )
        self.session.add(interaction)
        await self.session.flush()
        return interaction

    async def list_by_pet(self, pet_id: UUID, *, limit: int = 100) -> list[Interaction]:
        query = select(Interaction).where(Interaction.pet_id == pet_id).order_by(Interaction.created_at.desc()).limit(limit)
        result = await self.session.execute(query)
        return list(result.scalars().all())