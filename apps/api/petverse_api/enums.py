from enum import StrEnum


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
    KOALA = "koala"


class Personality(StrEnum):
    CURIOUS = "curious"
    PLAYFUL = "playful"
    CALM = "calm"
    SHY = "shy"
    BOLD = "bold"
    AFFECTIONATE = "affectionate"
    INDEPENDENT = "independent"
    LAZY = "lazy"
    ENERGETIC = "energetic"
    GRUMPY = "grumpy"


class Mood(StrEnum):
    CONTENT = "content"
    HAPPY = "happy"
    EXCITED = "excited"
    SLEEPY = "sleepy"
    HUNGRY = "hungry"
    LONELY = "lonely"
    ANNOYED = "annoyed"
    SCARED = "scared"
    PLAYFUL = "playful"
    SICK = "sick"


class BehaviorState(StrEnum):
    IDLE = "idle"
    SLEEPING = "sleeping"
    EATING = "eating"
    DRINKING = "drinking"
    PLAYING = "playing"
    EXPLORING = "exploring"
    GROOMING = "grooming"
    SOCIALIZING = "socializing"
    RESTING = "resting"
    SICK = "sick"


class NeedType(StrEnum):
    HUNGER = "hunger"
    THIRST = "thirst"
    ENERGY = "energy"
    HAPPINESS = "happiness"
    CLEANLINESS = "cleanliness"
    STIMULATION = "stimulation"


class ActionType(StrEnum):
    FEED = "feed"
    WATER = "water"
    PET = "pet"
    PLAY = "play"
    CLEAN = "clean"
    MEDICINE = "medicine"
    SLEEP = "sleep"
    WAKE = "wake"