import { useCallback, useEffect } from "react";
import { usePetStore } from "@/store/petStore";
import { api } from "@/api/client";
import toast from "react-hot-toast";

export function usePets() {
  const { pets, setPets, addPet, updatePet, removePet, setLoading, setError, clearError } = usePetStore();

  const fetchPets = useCallback(async () => {
    setLoading(true);
    clearError();
    try {
      const response = await api.pets.list();
      setPets(response.pets);
    } catch (err) {
      const message = err instanceof Error ? err.message : "Failed to load pets";
      setError(message);
      toast.error(message);
    } finally {
      setLoading(false);
    }
  }, [setPets, setLoading, setError, clearError]);

  const createPet = useCallback(async (name: string, species: string) => {
    setLoading(true);
    clearError();
    try {
      const pet = await api.pets.create({ name, species: species as any });
      addPet(pet);
      toast.success(`${name} wurde adoptiert! 🎉`);
      return pet;
    } catch (err) {
      const message = err instanceof Error ? err.message : "Failed to adopt pet";
      setError(message);
      toast.error(message);
      throw err;
    } finally {
      setLoading(false);
    }
  }, [addPet, setLoading, setError, clearError]);

  const performAction = useCallback(async (petId: string, action: string) => {
    const pet = pets.find((p) => p.id === petId);
    if (!pet) return;

    try {
      const response = await api.pets.action(petId, { action: action as any });
      updatePet(response.pet);
      if (response.response) {
        toast.success(response.response);
      }
      return response;
    } catch (err) {
      const message = err instanceof Error ? err.message : "Action failed";
      toast.error(message);
      throw err;
    }
  }, [pets, updatePet]);

  const sendDialogue = useCallback(async (petId: string, message: string) => {
    const pet = pets.find((p) => p.id === petId);
    if (!pet) return;

    try {
      const response = await api.pets.dialogue(petId, { message });
      updatePet(response.pet);
      return response;
    } catch (err) {
      const message = err instanceof Error ? err.message : "Dialogue failed";
      toast.error(message);
      throw err;
    }
  }, [pets, updatePet]);

  useEffect(() => {
    fetchPets();
  }, [fetchPets]);

  return {
    pets,
    fetchPets,
    createPet,
    performAction,
    sendDialogue,
    isLoading: usePetStore((s) => s.isLoading),
    error: usePetStore((s) => s.error),
  };
}