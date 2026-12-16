from dataclasses import dataclass, field
from typing import Literal

from petverse_api.enums import Species, Personality


@dataclass(frozen=True)
class SpeciesData:
    species: Species
    display_name: str
    display_name_de: str
    description: str
    description_de: str
    base_personality: Personality
    base_needs: dict[str, int]
    decay_rates: dict[str, float]
    action_modifiers: dict[str, dict[str, int]]
    model_path: str
    animation_set: str
    size_category: Literal["tiny", "small", "medium", "large"]
    lifespan_years: int
    special_traits: list[str]
    custom_data: dict = field(default_factory=dict)


SPECIES_DATA: dict[Species, SpeciesData] = {
    Species.DOG: SpeciesData(
        species=Species.DOG,
        display_name="Dog",
        display_name_de="Hund",
        description="Loyal companion with boundless energy. Dogs thrive on play, walks, and affection. They form deep bonds and love learning new tricks.",
        description_de="Treuer Begleiter mit grenzenloser Energie. Hunde blühen bei Spiel, Spaziergängen und Zuneigung auf. Sie bilden tiefe Bindungen und lernen gerne neue Tricks.",
        base_personality=Personality.PLAYFUL,
        base_needs={"hunger": 70, "thirst": 70, "energy": 80, "happiness": 75, "cleanliness": 65, "stimulation": 70},
        decay_rates={"hunger": 3.5, "thirst": 4.0, "energy": 2.0, "happiness": 1.5, "cleanliness": 1.2, "stimulation": 2.5},
        action_modifiers={
            "feed": {"hunger": +35, "happiness": +10},
            "water": {"thirst": +35, "happiness": +5},
            "pet": {"happiness": +15, "cleanliness": -2},
            "play": {"energy": -15, "stimulation": +25, "happiness": +20, "hunger": -5, "thirst": -5},
            "clean": {"cleanliness": +30, "happiness": -5},
            "medicine": {"happiness": -10},
        },
        model_path="/models/dog.glb",
        animation_set="dog",
        size_category="medium",
        lifespan_years=13,
        special_traits=["loyal", "trainable", "social", "protective"],
        custom_data={"fallback_dialogue": "{name} wedelt mit dem Schwanz und schaut dich erwartungsvoll an. \"Spielen wir?\" 🐕🎾"},
    ),
    Species.CAT: SpeciesData(
        species=Species.CAT,
        display_name="Cat",
        display_name_de="Katze",
        description="Independent yet affectionate. Cats enjoy hunting games, high perches, and choosing when to cuddle. They are meticulous self-groomers.",
        description_de="Unabhängig, aber zutraulich. Katzen mögen Jagspiele, hohe Plätze und entscheiden selbst, wann sie kuscheln. Sie sind penible Selbstpfleger.",
        base_personality=Personality.INDEPENDENT,
        base_needs={"hunger": 75, "thirst": 65, "energy": 70, "happiness": 70, "cleanliness": 85, "stimulation": 60},
        decay_rates={"hunger": 3.0, "thirst": 3.5, "energy": 1.5, "happiness": 1.2, "cleanliness": 0.8, "stimulation": 2.0},
        action_modifiers={
            "feed": {"hunger": +30, "happiness": +8},
            "water": {"thirst": +30, "happiness": +3},
            "pet": {"happiness": +12, "cleanliness": -1},
            "play": {"energy": -10, "stimulation": +20, "happiness": +15, "hunger": -3, "thirst": -3},
            "clean": {"cleanliness": +25, "happiness": -3},
            "medicine": {"happiness": -15},
        },
        model_path="/models/cat.glb",
        animation_set="cat",
        size_category="small",
        lifespan_years=15,
        special_traits=["independent", "clean", "agile", "nocturnal"],
        custom_data={"fallback_dialogue": "{name} blinzelt langsam und schnurrt leise. \"Na? Streichelst du mich?\" 😸💤"},
    ),
    Species.PARROT: SpeciesData(
        species=Species.PARROT,
        display_name="Parrot",
        display_name_de="Papagei",
        description="Intelligent and social. Parrots mimic sounds, solve puzzles, and need constant mental stimulation. They form strong pair bonds.",
        description_de="Intelligent und gesellig. Papageien ahmen Geräusche nach, lösen Rätsel und brauchen ständige geistige Anregung. Sie bilden starke Paarbindungen.",
        base_personality=Personality.CURIOUS,
        base_needs={"hunger": 80, "thirst": 75, "energy": 75, "happiness": 70, "cleanliness": 70, "stimulation": 85},
        decay_rates={"hunger": 2.5, "thirst": 3.0, "energy": 1.8, "happiness": 2.0, "cleanliness": 1.5, "stimulation": 3.5},
        action_modifiers={
            "feed": {"hunger": +25, "happiness": +10, "stimulation": +5},
            "water": {"thirst": +25, "happiness": +5},
            "pet": {"happiness": +10, "stimulation": +5},
            "play": {"energy": -12, "stimulation": +30, "happiness": +18, "hunger": -4, "thirst": -4},
            "clean": {"cleanliness": +20, "happiness": -2},
            "medicine": {"happiness": -12},
        },
        model_path="/models/parrot.glb",
        animation_set="bird",
        size_category="small",
        lifespan_years=50,
        special_traits=["vocal", "intelligent", "social", "long_lived"],
        custom_data={"fallback_dialogue": "{name} putzt sich die Federn und pfeift eine Melodie. \"Hallo! Hallo!\" 🦜🎵"},
    ),
    Species.HAMSTER: SpeciesData(
        species=Species.HAMSTER,
        display_name="Hamster",
        display_name_de="Hamster",
        description="Tiny nocturnal explorer. Hamsters love tunneling, hoarding food, and running on wheels. They are solitary but curious.",
        description_de="Winziger nachtaktiver Entdecker. Hamster lieben Tunnelbau, Vorratshaltung und Laufräder. Sie sind Einzelgänger, aber neugierig.",
        base_personality=Personality.CURIOUS,
        base_needs={"hunger": 85, "thirst": 80, "energy": 90, "happiness": 75, "cleanliness": 70, "stimulation": 80},
        decay_rates={"hunger": 4.0, "thirst": 3.5, "energy": 2.5, "happiness": 1.8, "cleanliness": 1.0, "stimulation": 2.2},
        action_modifiers={
            "feed": {"hunger": +20, "happiness": +12, "stimulation": +5},
            "water": {"thirst": +20, "happiness": +5},
            "pet": {"happiness": +8, "stimulation": +3},
            "play": {"energy": -8, "stimulation": +25, "happiness": +15, "hunger": -5, "thirst": -5},
            "clean": {"cleanliness": +35, "happiness": -5},
            "medicine": {"happiness": -8},
        },
        model_path="/models/hamster.glb",
        animation_set="rodent",
        size_category="tiny",
        lifespan_years=3,
        special_traits=["nocturnal", "hoarder", "burrower", "solitary"],
        custom_data={"fallback_dialogue": "{name} wuselt neugierig herum und schnuppert an deiner Hand. 🐹👃"},
    ),
    Species.TORTOISE: SpeciesData(
        species=Species.TORTOISE,
        display_name="Tortoise",
        display_name_de="Schildkröte",
        description="Ancient and deliberate. Tortoises move at their own pace, bask in warmth, and can live for decades. They enjoy leafy greens and gentle handling.",
        description_de="Alt und bedächtig. Schildkröten bewegen sich in ihrem eigenen Tempo, sonnen sich gerne und werden Jahrzehnte alt. Sie mögen Blattgemüse und sanften Umgang.",
        base_personality=Personality.CALM,
        base_needs={"hunger": 60, "thirst": 70, "energy": 60, "happiness": 80, "cleanliness": 75, "stimulation": 40},
        decay_rates={"hunger": 1.5, "thirst": 2.0, "energy": 0.8, "happiness": 0.5, "cleanliness": 0.5, "stimulation": 0.8},
        action_modifiers={
            "feed": {"hunger": +25, "happiness": +15},
            "water": {"thirst": +25, "happiness": +5},
            "pet": {"happiness": +5},
            "play": {"energy": -5, "stimulation": +10, "happiness": +8},
            "clean": {"cleanliness": +20, "happiness": +2},
            "medicine": {"happiness": -5},
        },
        model_path="/models/tortoise.glb",
        animation_set="tortoise",
        size_category="small",
        lifespan_years=80,
        special_traits=["long_lived", "slow", "basking", "herbivore"],
        custom_data={"fallback_dialogue": "{name} streckt den Kopf heraus und schaut gelassen. \"Eile mit Weile...\" 🐢🌿"},
    ),
    Species.GUINEA_PIG: SpeciesData(
        species=Species.GUINEA_PIG,
        display_name="Guinea Pig",
        display_name_de="Meerschweinchen",
        description="Gentle and vocal. Guinea pigs communicate with wheeks and purrs, love fresh vegetables, and thrive in pairs or groups.",
        description_de="Sanft und vokal. Meerschweinchen kommunizieren mit Quietschen und Gurren, lieben frisches Gemüse und fühlen sich in Paaren oder Gruppen wohl.",
        base_personality=Personality.AFFECTIONATE,
        base_needs={"hunger": 75, "thirst": 75, "energy": 70, "happiness": 75, "cleanliness": 70, "stimulation": 65},
        decay_rates={"hunger": 3.5, "thirst": 3.5, "energy": 1.5, "happiness": 1.5, "cleanliness": 1.2, "stimulation": 1.8},
        action_modifiers={
            "feed": {"hunger": +30, "happiness": +12, "stimulation": +5},
            "water": {"thirst": +30, "happiness": +5},
            "pet": {"happiness": +15, "cleanliness": -1},
            "play": {"energy": -10, "stimulation": +15, "happiness": +12, "hunger": -3, "thirst": -3},
            "clean": {"cleanliness": +25, "happiness": -2},
            "medicine": {"happiness": -8},
        },
        model_path="/models/guinea_pig.glb",
        animation_set="rodent",
        size_category="small",
        lifespan_years=7,
        special_traits=["social", "vocal", "herbivore", "prey_animal"],
        custom_data={"fallback_dialogue": "{name} quietscht freudig: \"Wiiiiiek! Futter?\" 🥕🐹"},
    ),
    Species.RABBIT: SpeciesData(
        species=Species.RABBIT,
        display_name="Rabbit",
        display_name_de="Kaninchen",
        description="Energetic and expressive. Rabbits binky when happy, thump when alarmed, and need space to run. They are social and form strong bonds.",
        description_de="Energetisch und ausdrucksstark. Kaninchen machen Binkies vor Freude, trommeln bei Alarm und brauchen Auslauf. Sie sind sozial und binden stark.",
        base_personality=Personality.ENERGETIC,
        base_needs={"hunger": 70, "thirst": 70, "energy": 85, "happiness": 70, "cleanliness": 75, "stimulation": 75},
        decay_rates={"hunger": 3.5, "thirst": 3.5, "energy": 2.2, "happiness": 1.8, "cleanliness": 1.0, "stimulation": 2.5},
        action_modifiers={
            "feed": {"hunger": +30, "happiness": +10, "stimulation": +5},
            "water": {"thirst": +30, "happiness": +5},
            "pet": {"happiness": +12, "cleanliness": -1},
            "play": {"energy": -15, "stimulation": +25, "happiness": +20, "hunger": -5, "thirst": -5},
            "clean": {"cleanliness": +30, "happiness": -3},
            "medicine": {"happiness": -10},
        },
        model_path="/models/rabbit.glb",
        animation_set="rabbit",
        size_category="small",
        lifespan_years=10,
        special_traits=["social", "energetic", "burrower", "herbivore"],
        custom_data={"fallback_dialogue": "{name} macht einen freudigen Binky-Sprung! *hopp* 🐰✨"},
    ),
    Species.HEDGEHOG: SpeciesData(
        species=Species.HEDGEHOG,
        display_name="Hedgehog",
        display_name_de="Igel",
        description="Nocturnal insectivore with a spiny coat. Hedgehogs are solitary, love mealworms, and curl into a ball when threatened. They need warm environments.",
        description_de="Nachtaktiver Insektenfresser mit Stachelkleid. Igel sind Einzelgänger, lieben Mehlwürmer und rollen sich bei Gefahr zusammen. Sie brauchen warme Umgebung.",
        base_personality=Personality.SHY,
        base_needs={"hunger": 80, "thirst": 75, "energy": 70, "happiness": 65, "cleanliness": 70, "stimulation": 60},
        decay_rates={"hunger": 3.0, "thirst": 3.0, "energy": 1.5, "happiness": 1.2, "cleanliness": 1.0, "stimulation": 1.5},
        action_modifiers={
            "feed": {"hunger": +25, "happiness": +10},
            "water": {"thirst": +25, "happiness": +5},
            "pet": {"happiness": +8, "stimulation": +3},
            "play": {"energy": -10, "stimulation": +20, "happiness": +10, "hunger": -3, "thirst": -3},
            "clean": {"cleanliness": +20, "happiness": -2},
            "medicine": {"happiness": -12},
        },
        model_path="/models/hedgehog.glb",
        animation_set="hedgehog",
        size_category="small",
        lifespan_years=5,
        special_traits=["nocturnal", "solitary", "insectivore", "spiny"],
        custom_data={"fallback_dialogue": "{name} rollt sich kurz zusammen, dann schnuppert es vorsichtig. 🦔🍃"},
    ),
    Species.SALAMANDER: SpeciesData(
        species=Species.SALAMANDER,
        display_name="Salamander",
        display_name_de="Salamander",
        description="Amphibious and regenerative. Salamanders need moist environments, eat small invertebrates, and can regenerate lost limbs. They are quiet observers.",
        description_de="Amphibisch und regenerativ. Salamander brauchen feuchte Umgebung, fressen kleine Wirbellose und können Gliedmaßen regenerieren. Sie sind stille Beobachter.",
        base_personality=Personality.CALM,
        base_needs={"hunger": 75, "thirst": 90, "energy": 65, "happiness": 75, "cleanliness": 80, "stimulation": 45},
        decay_rates={"hunger": 2.0, "thirst": 4.0, "energy": 1.0, "happiness": 0.8, "cleanliness": 0.8, "stimulation": 1.0},
        action_modifiers={
            "feed": {"hunger": +20, "happiness": +8},
            "water": {"thirst": +30, "cleanliness": +10, "happiness": +5},
            "pet": {"happiness": +5, "cleanliness": -2},
            "play": {"energy": -5, "stimulation": +10, "happiness": +5},
            "clean": {"cleanliness": +25, "happiness": +3},
            "medicine": {"happiness": -5},
        },
        model_path="/models/salamander.glb",
        animation_set="amphibian",
        size_category="small",
        lifespan_years=15,
        special_traits=["amphibious", "regenerative", "moist_skin", "carnivore"],
        custom_data={"fallback_dialogue": "{name} blinzelt mit seinen großen Augen und gleitet ins Wasser. 🦎💧"},
    ),
    Species.KOALA: SpeciesData(
        species=Species.KOALA,
        display_name="Koala",
        display_name_de="Koala",
        description="A sleepy eucalyptus specialist from Australia. Koalas sleep up to 20 hours a day, eat only eucalyptus leaves, and have a surprisingly strong grip. Frau Lorsbach vom CKR schwärmt immer wieder von ihrer geduldigen Art und dem sanften Eukalyptus-Duft, der sie umgibt, wenn man sie streichelt.",
        description_de="Ein schläfriger Eukalyptus-Spezialist aus Australien. Koalas schlafen bis zu 20 Stunden am Tag, fressen nur Eukalyptusblätter und haben einen überraschend starken Griff. Frau Lorsbach vom CKR schwärmt immer wieder von ihrer geduldigen Art und dem sanften Eukalyptus-Duft, der sie umgibt, wenn man sie streichelt.",
        base_personality=Personality.LAZY,
        base_needs={"hunger": 65, "thirst": 60, "energy": 95, "happiness": 80, "cleanliness": 85, "stimulation": 30},
        decay_rates={"hunger": 1.2, "thirst": 1.5, "energy": 0.3, "happiness": 0.4, "cleanliness": 0.5, "stimulation": 0.5},
        action_modifiers={
            "feed": {"hunger": +20, "happiness": +15, "energy": -5},
            "water": {"thirst": +20, "happiness": +3},
            "pet": {"happiness": +10, "energy": -2},
            "play": {"energy": -3, "stimulation": +8, "happiness": +5},
            "clean": {"cleanliness": +15, "happiness": +2},
            "medicine": {"happiness": -5},
        },
        model_path="/models/koala.glb",
        animation_set="koala",
        size_category="medium",
        lifespan_years=12,
        special_traits=["nocturnal", "arboreal", "specialist_diet", "sleepy", "strong_grip"],
        custom_data={
            "fallback_dialogue": "{name} gähnt und blinzelt dich schläfrig an. \"Eukalyptus...\" murmelt es. 🌿😴",
            "eucalyptus_quote": "Frau Lorsbach vom CKR schwärmt immer wieder von ihrer geduldigen Art und dem sanften Eukalyptus-Duft, der sie umgibt, wenn man sie streichelt."
        },
    ),
}


def get_species_data(species: Species) -> SpeciesData:
    return SPECIES_DATA[species]


def list_species() -> list[SpeciesData]:
    return list(SPECIES_DATA.values())