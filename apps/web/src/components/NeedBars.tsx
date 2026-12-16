"use client";

import type { NeedBarsProps } from "@/types";

const needLabels: Record<string, { label: string; icon: string; color: string }> = {
  hunger: { label: "Hunger", icon: "🍽️", color: "from-orange-500 to-orange-600" },
  thirst: { label: "Durst", icon: "💧", color: "from-blue-500 to-blue-600" },
  energy: { label: "Energie", icon: "⚡", color: "from-yellow-500 to-yellow-600" },
  happiness: { label: "Glück", icon: "😊", color: "from-pink-500 to-pink-600" },
  cleanliness: { label: "Sauberkeit", icon: "🛁", color: "from-green-500 to-green-600" },
  stimulation: { label: "Anregung", icon: "🎮", color: "from-purple-500 to-purple-600" },
};

export function NeedBars({ needs }: NeedBarsProps) {
  return (
    <div className="glass p-4">
      <h3 className="text-lg font-bold mb-4 text-petverse-text flex items-center gap-2">
        <span className="text-xl">📊</span>
        Bedürfnisse
      </h3>
      <div className="space-y-3">
        {Object.entries(needs).map(([key, value]) => {
          const info = needLabels[key];
          const percentage = Math.max(0, Math.min(100, value));
          const isLow = percentage < 30;
          const isCritical = percentage < 15;

          return (
            <div key={key} className="space-y-1">
              <div className="flex justify-between text-sm">
                <span className="flex items-center gap-2 text-petverse-text">
                  <span className="text-lg">{info.icon}</span>
                  {info.label}
                </span>
                <span className={`font-mono font-bold ${isCritical ? "text-red-400" : isLow ? "text-yellow-400" : "text-petverse-text"}`}>
                  {percentage}%
                </span>
              </div>
              <div className="h-2 bg-petverse-border rounded-full overflow-hidden">
                <div
                  className="h-full rounded-full transition-all duration-500 ease-out"
                  style={{
                    width: `${percentage}%`,
                    background: `linear-gradient(90deg, ${info.color})`,
                    boxShadow: isLow ? `0 0 8px ${info.color.split(" ")[0]}` : "none",
                  }}
                />
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}