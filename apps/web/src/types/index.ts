export type Species =
  | "dog"
  | "cat"
  | "parrot"
  | "hamster"
  | "tortoise"
  | "guinea_pig"
  | "rabbit"
  | "hedgehog"
  | "salamander"
  | "koala";

export type Personality =
  | "curious"
  | "playful"
  | "calm"
  | "shy"
  | "bold"
  | "affectionate"
  | "independent"
  | "lazy"
  | "energetic"
  | "grumpy";

export type Mood =
  | "content"
  | "happy"
  | "excited"
  | "sleepy"
  | "hungry"
  | "lonely"
  | "annoyed"
  | "scared"
  | "playful"
  | "sick";

export type BehaviorState =
  | "idle"
  | "sleeping"
  | "eating"
  | "drinking"
  | "playing"
  | "exploring"
  | "grooming"
  | "socializing"
  | "resting"
  | "sick";

export type ActionType =
  | "feed"
  | "water"
  | "pet"
  | "play"
  | "clean"
  | "medicine"
  | "sleep"
  | "wake";

export interface SpeciesInfo {
  species: Species;
  display_name: string;
  display_name_de: string;
  description: string;
  description_de: string;
  base_personality: Personality;
  size_category: "tiny" | "small" | "medium" | "large";
  lifespan_years: number;
  special_traits: string[];
}

export interface Pet {
  id: string;
  name: string;
  species: Species;
  personality: Personality;
  mood: Mood;
  behavior_state: BehaviorState;
  hunger: number;
  thirst: number;
  energy: number;
  happiness: number;
  cleanliness: number;
  stimulation: number;
  experience: number;
  level: number;
  born_at: string;
  last_interaction_at: string;
}

export interface PetCreateRequest {
  name: string;
  species: Species;
}

export interface ActionRequest {
  action: ActionType;
}

export interface ActionResponse {
  pet: Pet;
  response: string | null;
  xp_gained: number;
}

export interface DialogueRequest {
  message: string;
}

export interface DialogueResponse {
  pet: Pet;
  response: string;
  provider: string;
  model: string | null;
}

export interface Memory {
  id: string;
  content: string;
  memory_type: string;
  importance: number;
  created_at: string;
  expires_at: string | null;
}

export interface MemoryCreateRequest {
  content: string;
  memory_type: "interaction" | "milestone" | "preference" | "custom";
  importance: number;
}

export interface Interaction {
  id: string;
  action_type: string;
  user_message: string | null;
  pet_response: string | null;
  needs_before: Record<string, number>;
  needs_after: Record<string, number>;
  created_at: string;
}

export interface SpeciesListResponse {
  species: SpeciesInfo[];
}

export interface PetListResponse {
  pets: Pet[];
}

export interface ApiError {
  detail: string;
}

export interface NeedBarsProps {
  needs: {
    hunger: number;
    thirst: number;
    energy: number;
    happiness: number;
    cleanliness: number;
    stimulation: number;
  };
}

export interface ActionButtonsProps {
  pet: {
    id: string;
    species: string;
  };
  onAction: (action: string) => Promise<void>;
}

export interface DialoguePanelProps {
  pet: {
    id: string;
    name: string;
  };
  isOpen: boolean;
  onClose: () => void;
  onSend: (e: React.FormEvent) => Promise<void>;
  message: string;
  setMessage: (message: string) => void;
}

export interface AdoptModalProps {
  isOpen: boolean;
  onClose: () => void;
  onAdopt: () => Promise<void>;
  name: string;
  setName: (name: string) => void;
  species: string;
  setSpecies: (species: string) => void;
}

export interface MoodIndicatorProps {
  mood: string;
  behaviorState: string;
  level: number;
  experience: number;
}

export interface PetSelectorProps {
  onSelect?: (petId: string) => void;
}