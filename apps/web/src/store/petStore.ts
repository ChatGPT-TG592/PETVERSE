import { create } from "zustand";
import { persist } from "zustand/middleware";
import type { Pet, SpeciesInfo, Species } from "@/types";

interface PetState {
  pets: Pet[];
  currentPet: Pet | null;
  speciesList: SpeciesInfo[];
  isLoading: boolean;
  error: string | null;

  setPets: (pets: Pet[]) => void;
  addPet: (pet: Pet) => void;
  updatePet: (pet: Pet) => void;
  removePet: (id: string) => void;
  setCurrentPet: (pet: Pet | null) => void;
  setSpeciesList: (species: SpeciesInfo[]) => void;
  setLoading: (loading: boolean) => void;
  setError: (error: string | null) => void;
  clearError: () => void;
}

export const usePetStore = create<PetState>()(
  persist(
    (set) => ({
      pets: [],
      currentPet: null,
      speciesList: [],
      isLoading: false,
      error: null,

      setPets: (pets) => set({ pets }),
      addPet: (pet) => set((state) => ({ pets: [...state.pets, pet] })),
      updatePet: (pet) =>
        set((state) => ({
          pets: state.pets.map((p) => (p.id === pet.id ? pet : p)),
          currentPet: state.currentPet?.id === pet.id ? pet : state.currentPet,
        })),
      removePet: (id) =>
        set((state) => ({
          pets: state.pets.filter((p) => p.id !== id),
          currentPet: state.currentPet?.id === id ? null : state.currentPet,
        })),
      setCurrentPet: (pet) => set({ currentPet: pet }),
      setSpeciesList: (species) => set({ speciesList: species }),
      setLoading: (isLoading) => set({ isLoading }),
      setError: (error) => set({ error }),
      clearError: () => set({ error: null }),
    }),
    {
      name: "petverse-storage",
      partialize: (state) => ({
        pets: state.pets,
        currentPet: state.currentPet,
        speciesList: state.speciesList,
      }),
    }
  )
);

export const useSpeciesStore = create<{
  speciesData: Record<Species, SpeciesInfo>;
  setSpeciesData: (data: Record<Species, SpeciesInfo>) => void;
  getSpecies: (species: Species) => SpeciesInfo | undefined;
}>((set, get) => ({
  speciesData: {} as Record<Species, SpeciesInfo>,
  setSpeciesData: (data) => set({ speciesData: data }),
  getSpecies: (species) => get().speciesData[species],
}));