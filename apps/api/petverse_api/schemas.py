from enum import StrEnum
from pydantic import BaseModel, Field


class Species(StrEnum):
    DOG = "dog"
    CAT = "cat"
    PARROT = "parrot"
    HAMSTER = "hamster"
    TORTOISE = "tortoise"
    GUINEA_PIG = "guinea_pig"
    RABBIT = "rabbit"
    HEDGEHOG = "hedgehog"
    SALAMANDER = "salamander"


class PetCreate(BaseModel):
    name: str = Field(min_length=1, max_length=32)
    species: Species


class PetRead(BaseModel):
    id: str
    name: str
    species: Species
    hunger: int
    happiness: int
    energy: int


class DialogueRequest(BaseModel):
    message: str = Field(min_length=1, max_length=1000)


class DialogueResponse(BaseModel):
    text: str
    provider: str
    model: str | None = None
