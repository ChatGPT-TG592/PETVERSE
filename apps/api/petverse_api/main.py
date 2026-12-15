from uuid import uuid4

from fastapi import FastAPI, HTTPException

from petverse_api.dialogue import pet_reply
from petverse_api.schemas import DialogueRequest, PetCreate
from petverse_api.simulation import Needs

app = FastAPI(title="PETVERSE API", version="0.1.0")

# Development-only in-memory store. Replace with owner-scoped SQLAlchemy repositories
# and YunoHost SSO/LDAP authentication before any multi-user deployment.
PETS: dict[str, dict] = {}


@app.get("/api/v1/health")
async def health():
    return {"status": "ok", "service": "petverse-api"}


@app.post("/api/v1/pets", status_code=201)
async def create_pet(payload: PetCreate):
    pet_id = str(uuid4())
    needs = Needs()
    pet = {
        "id": pet_id,
        "name": payload.name,
        "species": payload.species.value,
        "personality": "curious",
        "mood": "content",
        **vars(needs),
    }
    PETS[pet_id] = pet
    return pet


@app.get("/api/v1/pets")
async def list_pets():
    return list(PETS.values())


@app.post("/api/v1/pets/{pet_id}/dialogue")
async def dialogue(pet_id: str, payload: DialogueRequest):
    pet = PETS.get(pet_id)
    if not pet:
        raise HTTPException(status_code=404, detail="Pet not found")
    return await pet_reply(pet, payload.message)
