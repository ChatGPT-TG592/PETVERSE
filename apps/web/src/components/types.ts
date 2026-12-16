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