from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import TYPE_CHECKING

from petverse_api.enums import NeedType, Species
from petverse_api.species import get_species_data

if TYPE_CHECKING:
    from petverse_api.models import Pet


@dataclass
class Needs:
    hunger: int = 80
    thirst: int = 80
    energy: int = 80
    happiness: int = 80
    cleanliness: int = 80
    stimulation: int = 80

    def clamp(self) -> None:
        for key in vars(self):
            value = getattr(self, key)
            setattr(self, key, max(0, min(100, int(value))))

    def to_dict(self) -> dict[str, int]:
        return {
            "hunger": self.hunger,
            "thirst": self.thirst,
            "energy": self.energy,
            "happiness": self.happiness,
            "cleanliness": self.cleanliness,
            "stimulation": self.stimulation,
        }

    @classmethod
    def from_pet(cls, pet: "Pet") -> "Needs":
        return cls(
            hunger=pet.hunger,
            thirst=pet.thirst,
            energy=pet.energy,
            happiness=pet.happiness,
            cleanliness=pet.cleanliness,
            stimulation=pet.stimulation,
        )

    @classmethod
    def from_species(cls, species: Species) -> "Needs":
        data = get_species_data(species)
        return cls(**data.base_needs)


def advance_needs(needs: Needs, elapsed_seconds: float, species: Species) -> Needs:
    """Deterministic offline progression. AI is deliberately not involved."""
    data = get_species_data(species)
    hours = max(0.0, elapsed_seconds) / 3600

    needs.hunger -= round(hours * data.decay_rates["hunger"])
    needs.thirst -= round(hours * data.decay_rates["thirst"])
    needs.energy -= round(hours * data.decay_rates["energy"])
    needs.happiness -= round(hours * data.decay_rates["happiness"])
    needs.cleanliness -= round(hours * data.decay_rates["cleanliness"])
    needs.stimulation -= round(hours * data.decay_rates["stimulation"])
    needs.clamp()
    return needs


def apply_action(needs: Needs, action_type: str, species: Species) -> Needs:
    """Apply an action's effects to needs."""
    data = get_species_data(species)
    modifiers = data.action_modifiers.get(action_type, {})
    for need, delta in modifiers.items():
        if hasattr(needs, need):
            current = getattr(needs, need)
            setattr(needs, need, current + delta)
    needs.clamp()
    return needs


def calculate_mood(needs: Needs) -> str:
    """Determine mood from current needs."""
    avg = (needs.hunger + needs.thirst + needs.energy + needs.happiness + needs.cleanliness + needs.stimulation) / 6

    if needs.energy < 20:
        return "sleepy"
    if needs.hunger < 20 or needs.thirst < 20:
        return "hungry"
    if needs.happiness < 25:
        return "lonely"
    if needs.cleanliness < 20:
        return "annoyed"
    if needs.stimulation < 20:
        return "bored"
    if avg >= 80:
        return "happy"
    if avg >= 60:
        return "content"
    return "sad"


def calculate_behavior_state(needs: Needs, mood: str) -> str:
    """Determine behavior state from needs and mood."""
    if mood == "sleepy" or needs.energy < 15:
        return "sleeping"
    if mood == "hungry":
        return "eating"
    if needs.cleanliness < 25:
        return "grooming"
    if needs.stimulation > 70 and needs.energy > 50:
        return "playing"
    if needs.energy < 40:
        return "resting"
    return "idle"


def calculate_experience_reward(action_type: str, needs_before: Needs, needs_after: Needs) -> int:
    """Calculate XP reward for an action based on need improvement."""
    total_improvement = 0
    for key in vars(needs_before):
        before = getattr(needs_before, key)
        after = getattr(needs_after, key)
        if after > before:
            total_improvement += after - before
    base_xp = max(1, total_improvement // 2)
    action_bonus = {"feed": 10, "water": 5, "pet": 8, "play": 15, "clean": 12, "medicine": 20}.get(action_type, 5)
    return base_xp + action_bonus