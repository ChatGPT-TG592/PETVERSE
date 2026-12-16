import pytest
from petverse_api.enums import Species, Personality, Mood, BehaviorState, NeedType, ActionType
from petverse_api.species import get_species_data, list_species
from petverse_api.simulation import (
    Needs,
    advance_needs,
    apply_action,
    calculate_mood,
    calculate_behavior_state,
    calculate_experience_reward,
)


class TestSpecies:
    def test_all_species_defined(self):
        species_list = list_species()
        assert len(species_list) == 11  # 10 original + koala

    def test_koala_exists(self):
        koala = get_species_data(Species.KOALA)
        assert koala.display_name == "Koala"
        assert koala.display_name_de == "Koala"
        assert "Frau Lorsbach" in koala.description_de
        assert "Frau Lorsbach" in koala.description
        assert koala.base_personality == Personality.LAZY
        assert koala.size_category == "medium"
        assert koala.lifespan_years == 12
        assert "nocturnal" in koala.special_traits
        assert "arboreal" in koala.special_traits
        assert "specialist_diet" in koala.special_traits
        assert "sleepy" in koala.special_traits
        assert "strong_grip" in koala.special_traits

    def test_koala_custom_data(self):
        koala = get_species_data(Species.KOALA)
        assert "fallback_dialogue" in koala.custom_data
        assert "eucalyptus_quote" in koala.custom_data
        assert "Frau Lorsbach" in koala.custom_data["eucalyptus_quote"]

    def test_all_species_have_custom_data(self):
        for species_data in list_species():
            assert "fallback_dialogue" in species_data.custom_data
            assert "{name}" in species_data.custom_data["fallback_dialogue"]


class TestNeeds:
    def test_needs_clamp(self):
        needs = Needs(hunger=150, thirst=-10, energy=50)
        needs.clamp()
        assert needs.hunger == 100
        assert needs.thirst == 0
        assert needs.energy == 50

    def test_needs_to_dict(self):
        needs = Needs(hunger=80, thirst=70, energy=60, happiness=90, cleanliness=50, stimulation=40)
        d = needs.to_dict()
        assert d["hunger"] == 80
        assert d["thirst"] == 70
        assert d["energy"] == 60
        assert d["happiness"] == 90
        assert d["cleanliness"] == 50
        assert d["stimulation"] == 40


class TestSimulation:
    def test_advance_needs_dog(self):
        needs = Needs.from_species(Species.DOG)
        original_hunger = needs.hunger
        advance_needs(needs, 3600, Species.DOG)  # 1 hour
        assert needs.hunger < original_hunger

    def test_advance_needs_koala_slow(self):
        dog_needs = Needs.from_species(Species.DOG)
        koala_needs = Needs.from_species(Species.KOALA)

        dog_hunger_before = dog_needs.hunger
        koala_hunger_before = koala_needs.hunger

        advance_needs(dog_needs, 3600, Species.DOG)
        advance_needs(koala_needs, 3600, Species.KOALA)

        dog_decay = dog_hunger_before - dog_needs.hunger
        koala_decay = koala_hunger_before - koala_needs.hunger

        assert koala_decay < dog_decay  # Koala decays slower

    def test_apply_action_feed(self):
        needs = Needs(hunger=50, thirst=80, energy=80, happiness=70, cleanliness=80, stimulation=70)
        apply_action(needs, "feed", Species.DOG)
        assert needs.hunger > 50
        assert needs.happiness > 70

    def test_apply_action_play(self):
        needs = Needs(hunger=80, thirst=80, energy=80, happiness=70, cleanliness=80, stimulation=50)
        apply_action(needs, "play", Species.DOG)
        assert needs.energy < 80
        assert needs.stimulation > 50
        assert needs.happiness > 70

    def test_calculate_mood_happy(self):
        needs = Needs(hunger=90, thirst=90, energy=90, happiness=90, cleanliness=90, stimulation=90)
        assert calculate_mood(needs) == "happy"

    def test_calculate_mood_sleepy(self):
        needs = Needs(hunger=80, thirst=80, energy=10, happiness=80, cleanliness=80, stimulation=80)
        assert calculate_mood(needs) == "sleepy"

    def test_calculate_mood_hungry(self):
        needs = Needs(hunger=10, thirst=80, energy=80, happiness=80, cleanliness=80, stimulation=80)
        assert calculate_mood(needs) == "hungry"

    def test_calculate_behavior_state(self):
        needs = Needs(hunger=80, thirst=80, energy=10, happiness=80, cleanliness=80, stimulation=80)
        assert calculate_behavior_state(needs, "sleepy") == "sleeping"

        needs = Needs(hunger=10, thirst=80, energy=80, happiness=80, cleanliness=80, stimulation=80)
        assert calculate_behavior_state(needs, "hungry") == "eating"

    def test_calculate_experience_reward(self):
        before = Needs(hunger=50, thirst=50, energy=50, happiness=50, cleanliness=50, stimulation=50)
        after = Needs(hunger=80, thirst=60, energy=50, happiness=65, cleanliness=50, stimulation=55)
        xp = calculate_experience_reward("feed", before, after)
        assert xp > 0