"use client";

import { usePetStore } from "@/store/petStore";
import type { PetSelectorProps } from "@/types";

export function PetSelector({ onSelect }: PetSelectorProps) {
  const { pets, currentPet, setCurrentPet } = usePetStore();

  if (pets.length <= 1) return null;

  return (
    <div className="glass p-4">
      <h3 className="text-lg font-bold mb-4 text-petverse-text flex items-center gap-2">
        <span className="text-xl">👥</span>
        Deine Haustiere
      </h3>
      <div className="space-y-2">
        {pets.map((pet) => (
          <button
            key={pet.id}
            onClick={() => {
              setCurrentPet(pet);
              onSelect?.(pet.id);
            }}
            className={`w-full p-3 rounded-xl text-left transition-all ${
              currentPet?.id === pet.id
                ? "bg-petverse-primary/20 border border-petverse-primary"
                : "bg-petverse-card/50 hover:bg-petverse-border"
            }`}
          >
            <div className="flex items-center gap-3">
              <div className="text-2xl">🐾</div>
              <div className="flex-1 min-w-0">
                <div className="font-medium text-petverse-text truncate">{pet.name}</div>
                <div className="text-sm text-petverse-muted capitalize">{pet.species.replace("_", " ")}</div>
              </div>
              <div className="flex items-center gap-2 text-xs text-petverse-muted">
                <span>❤️ {pet.happiness}%</span>
                <span>⚡ {pet.energy}%</span>
              </div>
            </div>
          </button>
        ))}
      </div>
    </div>
  );
}