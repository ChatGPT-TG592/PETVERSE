"use client";

import type { ActionButtonsProps } from "@/types";

const actions = [
  { id: "feed", label: "Füttern", icon: "🍽️", color: "bg-orange-500 hover:bg-orange-600" },
  { id: "water", label: "Trinken", icon: "💧", color: "bg-blue-500 hover:bg-blue-600" },
  { id: "pet", label: "Streicheln", icon: "🤲", color: "bg-pink-500 hover:bg-pink-600" },
  { id: "play", label: "Spielen", icon: "🎮", color: "bg-purple-500 hover:bg-purple-600" },
  { id: "clean", label: "Reinigen", icon: "🛁", color: "bg-green-500 hover:bg-green-600" },
  { id: "medicine", label: "Medizin", icon: "💊", color: "bg-red-500 hover:bg-red-600" },
];

export function ActionButtons({ pet, onAction }: ActionButtonsProps) {
  return (
    <div className="glass p-4">
      <h3 className="text-lg font-bold mb-4 text-petverse-text flex items-center gap-2">
        <span className="text-xl">🎯</span>
        Aktionen
      </h3>
      <div className="grid grid-cols-3 gap-3">
        {actions.map((action) => (
          <button
            key={action.id}
            onClick={() => onAction(action.id)}
            className={`btn ${action.color} text-white font-medium py-3 transition-all duration-200 hover:scale-105 active:scale-95`}
            aria-label={action.label}
          >
            <div className="flex flex-col items-center gap-1">
              <span className="text-2xl">{action.icon}</span>
              <span className="text-sm font-semibold">{action.label}</span>
            </div>
          </button>
        ))}
      </div>
    </div>
  );
}