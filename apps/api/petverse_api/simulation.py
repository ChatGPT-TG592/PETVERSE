from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass
class Needs:
    hunger: int = 80
    thirst: int = 80
    energy: int = 80
    happiness: int = 80
    cleanliness: int = 80
    stimulation: int = 80

    def clamp(self) -> None:
        for key, value in vars(self).items():
            setattr(self, key, max(0, min(100, int(value))))


def advance_needs(needs: Needs, elapsed_seconds: float) -> Needs:
    """Deterministic offline progression. AI is deliberately not involved."""
    hours = max(0.0, elapsed_seconds) / 3600
    needs.hunger -= round(hours * 3)
    needs.thirst -= round(hours * 4)
    needs.energy -= round(hours * 1.5)
    needs.stimulation -= round(hours * 2)
    needs.cleanliness -= round(hours * 1)
    needs.happiness -= round(hours * 1.2)
    needs.clamp()
    return needs


def utc_now() -> datetime:
    return datetime.now(timezone.utc)
