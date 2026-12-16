import { useCallback, useEffect, useState } from "react";
import { useSpeciesStore } from "@/store/petStore";
import { api } from "@/api/client";
import type { SpeciesInfo, Species } from "@/types";

export function useSpecies() {
  const { speciesData, setSpeciesData, getSpecies } = useSpeciesStore();
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const fetchSpecies = useCallback(async () => {
    setIsLoading(true);
    setError(null);
    try {
      const response = await api.species.list();
      const data: Record<Species, SpeciesInfo> = {} as Record<Species, SpeciesInfo>;
      response.species.forEach((s) => {
        data[s.species] = s;
      });
      setSpeciesData(data);
    } catch (err) {
      const message = err instanceof Error ? err.message : "Failed to load species";
      setError(message);
    } finally {
      setIsLoading(false);
    }
  }, [setSpeciesData]);

  useEffect(() => {
    if (Object.keys(speciesData).length === 0) {
      fetchSpecies();
    }
  }, [fetchSpecies, speciesData]);

  return {
    speciesList: Object.values(speciesData),
    getSpecies,
    fetchSpecies,
    isLoading,
    error,
  };
}