from datetime import datetime
from typing import Annotated
from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Query, status
from pydantic import BaseModel, Field

from petverse_api.auth import get_user_from_token
from petverse_api.enums import ActionType, Mood, Species
from petverse_api.models import User
from petverse_api.services import PetService
from petverse_api.species import get_species_data, list_species
from petverse_api.database import get_session

router = APIRouter(prefix="/api/v1", tags=["pets"])


class PetCreateRequest(BaseModel):
    name: str = Field(min_length=1, max_length=64)
    species: Species


class PetResponse(BaseModel):
    id: UUID
    name: str
    species: Species
    personality: str
    mood: Mood
    behavior_state: str
    hunger: int
    thirst: int
    energy: int
    happiness: int
    cleanliness: int
    stimulation: int
    experience: int
    level: int
    born_at: datetime
    last_interaction_at: datetime

    @classmethod
    def from_pet(cls, pet) -> "PetResponse":
        return cls(
            id=pet.id,
            name=pet.name,
            species=pet.species,
            personality=pet.personality,
            mood=pet.mood,
            behavior_state=pet.behavior_state.value,
            hunger=pet.hunger,
            thirst=pet.thirst,
            energy=pet.energy,
            happiness=pet.happiness,
            cleanliness=pet.cleanliness,
            stimulation=pet.stimulation,
            experience=pet.experience,
            level=pet.level,
            born_at=pet.born_at,
            last_interaction_at=pet.last_interaction_at,
        )


class PetListResponse(BaseModel):
    pets: list[PetResponse]


class ActionRequest(BaseModel):
    action: ActionType


class ActionResponse(BaseModel):
    pet: PetResponse
    response: str | None
    xp_gained: int


class DialogueRequest(BaseModel):
    message: str = Field(min_length=1, max_length=1000)


class DialogueResponse(BaseModel):
    pet: PetResponse
    response: str
    provider: str
    model: str | None


class MemoryCreateRequest(BaseModel):
    content: str = Field(min_length=1, max_length=500)
    memory_type: str = Field(pattern="^(interaction|milestone|preference|custom)$")
    importance: int = Field(default=5, ge=1, le=10)


class MemoryResponse(BaseModel):
    id: UUID
    content: str
    memory_type: str
    importance: int
    created_at: datetime
    expires_at: datetime | None


class InteractionResponse(BaseModel):
    id: UUID
    action_type: str
    user_message: str | None
    pet_response: str | None
    needs_before: dict
    needs_after: dict
    created_at: datetime


class SpeciesInfo(BaseModel):
    species: Species
    display_name: str
    display_name_de: str
    description: str
    description_de: str
    base_personality: str
    size_category: str
    lifespan_years: int
    special_traits: list[str]


class SpeciesListResponse(BaseModel):
    species: list[SpeciesInfo]


@router.get("/health")
async def health():
    return {"status": "ok", "service": "petverse-api"}


@router.get("/species", response_model=SpeciesListResponse)
async def list_species_endpoint():
    species_data = list_species()
    return SpeciesListResponse(
        species=[
            SpeciesInfo(
                species=s.species,
                display_name=s.display_name,
                display_name_de=s.display_name_de,
                description=s.description,
                description_de=s.description_de,
                base_personality=s.base_personality.value,
                size_category=s.size_category,
                lifespan_years=s.lifespan_years,
                special_traits=s.special_traits,
            )
            for s in species_data
        ]
    )


@router.get("/species/{species_id}", response_model=SpeciesInfo)
async def get_species_endpoint(species_id: Species):
    data = get_species_data(species_id)
    return SpeciesInfo(
        species=data.species,
        display_name=data.display_name,
        display_name_de=data.display_name_de,
        description=data.description,
        description_de=data.description_de,
        base_personality=data.base_personality.value,
        size_category=data.size_category,
        lifespan_years=data.lifespan_years,
        special_traits=data.special_traits,
    )


@router.post("/pets", response_model=PetResponse, status_code=status.HTTP_201_CREATED)
async def create_pet(
    payload: PetCreateRequest,
    user: User = Depends(get_user_from_token),
):
    async with get_session() as session:
        service = PetService(session)
        pet = await service.adopt_pet(user.id, payload.name, payload.species)
        await session.commit()
        await session.refresh(pet)
        return PetResponse.from_pet(pet)


@router.get("/pets", response_model=PetListResponse)
async def list_pets(
    user: User = Depends(get_user_from_token),
):
    async with get_session() as session:
        service = PetService(session)
        pets = await service.list_pets(user.id)
        return PetListResponse(pets=[PetResponse.from_pet(p) for p in pets])


@router.get("/pets/{pet_id}", response_model=PetResponse)
async def get_pet(
    pet_id: UUID,
    user: User = Depends(get_user_from_token),
):
    async with get_session() as session:
        service = PetService(session)
        pet = await service.get_pet_with_needs(pet_id, user.id)
        if not pet:
            raise HTTPException(status_code=404, detail="Pet not found")
        return PetResponse.from_pet(pet)


@router.post("/pets/{pet_id}/action", response_model=ActionResponse)
async def perform_action(
    pet_id: UUID,
    payload: ActionRequest,
    user: User = Depends(get_user_from_token),
):
    async with get_session() as session:
        service = PetService(session)
        pet, response, xp = await service.perform_action(pet_id, user.id, payload.action.value)
        await session.commit()
        await session.refresh(pet)
        return ActionResponse(pet=PetResponse.from_pet(pet), response=response, xp_gained=xp)


@router.post("/pets/{pet_id}/dialogue", response_model=DialogueResponse)
async def dialogue(
    pet_id: UUID,
    payload: DialogueRequest,
    user: User = Depends(get_user_from_token),
):
    async with get_session() as session:
        service = PetService(session)
        pet, response, provider, model = await service.dialogue(pet_id, user.id, payload.message)
        await session.commit()
        await session.refresh(pet)
        return DialogueResponse(pet=PetResponse.from_pet(pet), response=response, provider=provider, model=model)


@router.get("/pets/{pet_id}/memories", response_model=list[MemoryResponse])
async def list_memories(
    pet_id: UUID,
    limit: Annotated[int, Query(le=100)] = 50,
    user: User = Depends(get_user_from_token),
):
    async with get_session() as session:
        service = PetService(session)
        memories = await service.get_memories(pet_id, user.id, limit)
        return [
            MemoryResponse(
                id=m.id,
                content=m.content,
                memory_type=m.memory_type,
                importance=m.importance,
                created_at=m.created_at,
                expires_at=m.expires_at,
            )
            for m in memories
        ]


@router.post("/pets/{pet_id}/memories", response_model=MemoryResponse, status_code=status.HTTP_201_CREATED)
async def create_memory(
    pet_id: UUID,
    payload: MemoryCreateRequest,
    user: User = Depends(get_user_from_token),
):
    async with get_session() as session:
        service = PetService(session)
        memory = await service.add_memory(pet_id, user.id, payload.content, payload.memory_type, payload.importance)
        await session.commit()
        await session.refresh(memory)
        return MemoryResponse(
            id=memory.id,
            content=memory.content,
            memory_type=memory.memory_type,
            importance=memory.importance,
            created_at=memory.created_at,
            expires_at=memory.expires_at,
        )


@router.delete("/pets/{pet_id}/memories/{memory_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_memory(
    pet_id: UUID,
    memory_id: UUID,
    user: User = Depends(get_user_from_token),
):
    async with get_session() as session:
        service = PetService(session)
        deleted = await service.delete_memory(pet_id, user.id, memory_id)
        if not deleted:
            raise HTTPException(status_code=404, detail="Memory not found")
        await session.commit()


@router.get("/pets/{pet_id}/interactions", response_model=list[InteractionResponse])
async def list_interactions(
    pet_id: UUID,
    limit: Annotated[int, Query(le=200)] = 100,
    user: User = Depends(get_user_from_token),
):
    async with get_session() as session:
        service = PetService(session)
        interactions = await service.get_interactions(pet_id, user.id, limit)
        return [
            InteractionResponse(
                id=i.id,
                action_type=i.action_type,
                user_message=i.user_message,
                pet_response=i.pet_response,
                needs_before=i.needs_before,
                needs_after=i.needs_after,
                created_at=i.created_at,
            )
            for i in interactions
        ]