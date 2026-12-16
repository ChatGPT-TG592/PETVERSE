"use client";

import { useEffect } from "react";
import { useSpecies } from "@/hooks/useSpecies";
import type { AdoptModalProps, Species } from "@/types";

const speciesIcons: Record<string, string> = {
  dog: "🐕",
  cat: "🐈",
  parrot: "🦜",
  hamster: "🐹",
  tortoise: "🐢",
  guinea_pig: "🐹",
  rabbit: "🐰",
  hedgehog: "🦔",
  salamander: "🦎",
  koala: "🐨",
};

export function AdoptModal({ isOpen, onClose, onAdopt, name, setName, species, setSpecies }: AdoptModalProps) {
  const { speciesList } = useSpecies();

  useEffect(() => {
    if (isOpen) {
      document.body.style.overflow = "hidden";
    }
    return () => {
      document.body.style.overflow = "unset";
    };
  }, [isOpen]);

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/60 backdrop-blur-sm" onClick={onClose}>
      <div
        className="glass w-full max-w-md max-h-[90vh] overflow-y-auto"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="p-6 border-b border-petverse-border">
          <h2 className="text-2xl font-bold text-petverse-text text-center mb-2">Neues Haustier adoptieren</h2>
          <p className="text-petverse-muted text-center">Gib deinem neuen Freund einen Namen und wähle eine Art</p>
        </div>

        <div className="p-6 space-y-6">
          <div>
            <label className="block text-sm font-medium text-petverse-text mb-2">Name</label>
            <input
              type="text"
              value={name}
              onChange={(e) => setName(e.target.value)}
              placeholder="z.B. Mochi"
              maxLength={32}
              className="input"
              autoFocus
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-petverse-text mb-3">Art</label>
            <div className="grid grid-cols-2 gap-3">
              {speciesList.map((s) => (
                <button
                  key={s.species}
                  type="button"
                  onClick={() => setSpecies(s.species)}
                  className={`p-4 rounded-xl border-2 transition-all text-left ${
                    species === s.species
                      ? "border-petverse-primary bg-petverse-primary/10"
                      : "border-petverse-border hover:border-petverse-muted/50"
                  }`}
                >
                  <div className="text-3xl mb-1">{speciesIcons[s.species] || "🐾"}</div>
                  <div className="font-medium text-petverse-text">{s.display_name_de}</div>
                  <div className="text-xs text-petverse-muted">{s.size_category}, ~{s.lifespan_years} Jahre</div>
                </button>
              ))}
            </div>
          </div>

          <div className="flex gap-3 pt-4">
            <button
              onClick={onClose}
              className="btn-secondary flex-1"
            >
              Abbrechen
            </button>
            <button
              onClick={onAdopt}
              className="btn-primary flex-1"
              disabled={!name.trim()}
            >
              Adoptieren
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}