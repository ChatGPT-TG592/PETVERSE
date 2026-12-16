"use client";

import { useState, useEffect } from "react";
import { usePets } from "@/hooks/usePets";
import { useSpecies } from "@/hooks/useSpecies";
import { PetScene } from "@/components/PetScene";
import { NeedBars } from "@/components/NeedBars";
import { ActionButtons } from "@/components/ActionButtons";
import { DialoguePanel } from "@/components/DialoguePanel";
import { AdoptModal } from "@/components/AdoptModal";
import { PetSelector } from "@/components/PetSelector";
import { MoodIndicator } from "@/components/MoodIndicator";
import { usePetStore } from "@/store/petStore";
import type { Pet, Species } from "@/types";
import toast from "react-hot-toast";

function Header() {
  return (
    <header className="flex items-center gap-4 px-6 py-4 border-b border-petverse-border bg-petverse-card/50 backdrop-blur-sm sticky top-0 z-10">
      <div className="flex items-center gap-3">
        <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-gradient-to-br from-petverse-primary to-petverse-accent font-black text-petverse-bg">
          P
        </div>
        <div>
          <h1 className="text-xl font-bold text-petverse-text">PETVERSE</h1>
          <p className="text-xs text-petverse-muted">A world for your little friend.</p>
        </div>
      </div>
      <div className="flex-1" />
      <div className="text-right text-sm text-petverse-muted">
        <p>Foundation Preview</p>
        <p className="text-xs">3D Demo · API Required</p>
      </div>
    </header>
  );
}

function PetView({ pet }: { pet: Pet }) {
  const { performAction, sendDialogue } = usePets();
  const [showDialogue, setShowDialogue] = useState(false);
  const [dialogueMessage, setDialogueMessage] = useState("");

  const handleAction = async (action: string) => {
    await performAction(pet.id, action);
  };

  const handleDialogue = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!dialogueMessage.trim()) return;
    await sendDialogue(pet.id, dialogueMessage);
    setDialogueMessage("");
    setShowDialogue(false);
  };

  const needs = {
    hunger: pet.hunger,
    thirst: pet.thirst,
    energy: pet.energy,
    happiness: pet.happiness,
    cleanliness: pet.cleanliness,
    stimulation: pet.stimulation,
  };

  return (
    <main className="flex-1 p-6 max-w-6xl mx-auto w-full">
      <div className="grid lg:grid-cols-3 gap-6">
        <div className="lg:col-span-2 space-y-6">
          <div className="glass p-4">
            <PetScene
              species={pet.species}
              mood={pet.mood}
              behaviorState={pet.behavior_state}
              className="h-[500px] w-full rounded-xl"
            />
          </div>

          <div className="grid md:grid-cols-2 gap-4">
            <NeedBars needs={needs} />
            <MoodIndicator mood={pet.mood} behaviorState={pet.behavior_state} level={pet.level} experience={pet.experience} />
          </div>

          <ActionButtons pet={pet} onAction={handleAction} />

          <DialoguePanel
            pet={pet}
            isOpen={showDialogue}
            onClose={() => setShowDialogue(false)}
            onSend={handleDialogue}
            message={dialogueMessage}
            setMessage={setDialogueMessage}
          />
        </div>

        <div className="lg:col-span-1 space-y-6">
          <PetSelector />

          <div className="glass p-4">
            <h2 className="text-lg font-bold mb-4 text-petverse-text">Dein Haustier</h2>
            <div className="space-y-3">
              <div className="flex justify-between text-sm">
                <span className="text-petverse-muted">Name</span>
                <span className="font-medium text-petverse-text">{pet.name}</span>
              </div>
              <div className="flex justify-between text-sm">
                <span className="text-petverse-muted">Art</span>
                <span className="font-medium text-petverse-text capitalize">{pet.species.replace("_", " ")}</span>
              </div>
              <div className="flex justify-between text-sm">
                <span className="text-petverse-muted">Persönlichkeit</span>
                <span className="font-medium text-petverse-text capitalize">{pet.personality}</span>
              </div>
              <div className="flex justify-between text-sm">
                <span className="text-petverse-muted">Level</span>
                <span className="font-medium text-petverse-text">{pet.level} (XP: {pet.experience})</span>
              </div>
              <div className="flex justify-between text-sm">
                <span className="text-petverse-muted">Geboren</span>
                <span className="font-medium text-petverse-text">{new Date(pet.born_at).toLocaleDateString("de-DE")}</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <button
        onClick={() => setShowDialogue(true)}
        className="fixed bottom-6 right-6 btn-primary shadow-xl hover:shadow-2xl transition-shadow"
        aria-label="Mit deinem Haustier sprechen"
      >
        <svg className="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M8 12h16M8 12l-4 4m4-4l-4-4m16 0h-16a2 2 0 01-2-2V6a2 2 0 012-2h16a2 2 0 012 2v8a2 2 0 01-2 2z" />
        </svg>
      </button>
    </main>
  );
}

function EmptyState({ onAdopt }: { onAdopt: () => void }) {
  const { speciesList } = useSpecies();

  return (
    <main className="flex-1 flex items-center justify-center p-6">
      <div className="text-center max-w-md mx-auto">
        <div className="flex justify-center mb-6">
          <div className="flex h-20 w-20 items-center justify-center rounded-2xl bg-gradient-to-br from-petverse-primary to-petverse-accent font-black text-4xl text-petverse-bg">
            P
          </div>
        </div>
        <h1 className="text-4xl font-bold mb-4 bg-gradient-to-r from-petverse-primary to-petverse-accent bg-clip-text text-transparent">
          Willkommen in PETVERSE
        </h1>
        <p className="text-petverse-muted mb-8 text-lg">
          Adoptiere dein erstes virtuelles Haustier und erlebe eine einzigartige Freundschaft.
        </p>
        <button
          onClick={onAdopt}
          className="btn-primary w-full text-lg py-4"
        >
          Haustier adoptieren
        </button>
        <p className="mt-6 text-sm text-petverse-muted">
          Verfügbare Arten: {speciesList.map(s => s.display_name_de).join(", ")}
        </p>
      </div>
    </main>
  );
}

export default function App() {
  const { pets, createPet, isLoading } = usePets();
  const { fetchSpecies } = useSpecies();
  const { currentPet, setCurrentPet } = usePetStore();
  const [showAdoptModal, setShowAdoptModal] = useState(false);
  const [adoptingName, setAdoptingName] = useState("");
  const [adoptingSpecies, setAdoptingSpecies] = useState<Species>("cat");

  useEffect(() => {
    fetchSpecies();
  }, [fetchSpecies]);

  const handleAdopt = async () => {
    if (!adoptingName.trim()) {
      toast.error("Bitte gib einen Namen ein");
      return;
    }
    try {
      const pet = await createPet(adoptingName.trim(), adoptingSpecies);
      setCurrentPet(pet);
      setShowAdoptModal(false);
      setAdoptingName("");
    } catch (err) {
      // Error handled in createPet
    }
  };

  if (isLoading) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-petverse-bg">
        <div className="text-center">
          <div className="w-12 h-12 border-4 border-petverse-primary border-t-transparent rounded-full animate-spin mx-auto mb-4" />
          <p className="text-petverse-muted">Lade PETVERSE...</p>
        </div>
      </div>
    );
  }

  const pet = currentPet || pets[0];

  return (
    <div className="min-h-screen flex flex-col bg-petverse-bg">
      <Header />
      {pet ? (
        <PetView pet={pet} />
      ) : (
        <EmptyState onAdopt={() => setShowAdoptModal(true)} />
      )}

      <AdoptModal
        isOpen={showAdoptModal}
        onClose={() => setShowAdoptModal(false)}
        onAdopt={handleAdopt}
        name={adoptingName}
        setName={setAdoptingName}
        species={adoptingSpecies}
        setSpecies={setAdoptingSpecies}
      />
    </div>
  );
}
