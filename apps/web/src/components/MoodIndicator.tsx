"use client";

import type { MoodIndicatorProps } from "@/types";

const moodConfig: Record<string, { label: string; icon: string; color: string; bgColor: string }> = {
  content: { label: "Zufrieden", icon: "😊", color: "text-green-400", bgColor: "bg-green-500/20" },
  happy: { label: "Glücklich", icon: "😄", color: "text-yellow-400", bgColor: "bg-yellow-500/20" },
  excited: { label: "Aufgeregt", icon: "🤩", color: "text-orange-400", bgColor: "bg-orange-500/20" },
  sleepy: { label: "Schläfrig", icon: "😴", color: "text-blue-400", bgColor: "bg-blue-500/20" },
  hungry: { label: "Hungrig", icon: "😋", color: "text-red-400", bgColor: "bg-red-500/20" },
  lonely: { label: "Einsam", icon: "😢", color: "text-purple-400", bgColor: "bg-purple-500/20" },
  annoyed: { label: "Genervt", icon: "😤", color: "text-red-500", bgColor: "bg-red-500/20" },
  scared: { label: "Ängstlich", icon: "😨", color: "text-gray-400", bgColor: "bg-gray-500/20" },
  playful: { label: "Verspielt", icon: "🎮", color: "text-pink-400", bgColor: "bg-pink-500/20" },
  sick: { label: "Krank", icon: "🤒", color: "text-red-600", bgColor: "bg-red-600/20" },
};

const behaviorConfig: Record<string, { label: string; icon: string }> = {
  idle: { label: "Wartet", icon: "💤" },
  sleeping: { label: "Schläft", icon: "😴" },
  eating: { label: "Isst", icon: "🍽️" },
  drinking: { label: "Trinkt", icon: "💧" },
  playing: { label: "Spielt", icon: "🎮" },
  exploring: { label: "Erkundet", icon: "🔍" },
  grooming: { label: "Putzt sich", icon: "🛁" },
  socializing: { label: "Sozialisiert", icon: "🤝" },
  resting: { label: "Rastet", icon: "😌" },
  sick: { label: "Krank", icon: "🤒" },
};

export function MoodIndicator({ mood, behaviorState, level, experience }: MoodIndicatorProps) {
  const moodInfo = moodConfig[mood] || moodConfig.content;
  const behaviorInfo = behaviorConfig[behaviorState] || behaviorConfig.idle;
  const xpForNextLevel = level * 1000;
  const xpProgress = experience % 1000;
  const progressPercent = (xpProgress / 1000) * 100;

  return (
    <div className="glass p-4">
      <div className="grid grid-cols-2 gap-4 mb-4">
        <div className={`${moodInfo.bgColor} rounded-xl p-4 text-center`}>
          <div className="text-4xl mb-1">{moodInfo.icon}</div>
          <div className="text-sm text-petverse-muted">Stimmung</div>
          <div className={`font-bold text-lg ${moodInfo.color}`}>{moodInfo.label}</div>
        </div>
        <div className={`${moodInfo.bgColor} rounded-xl p-4 text-center`}>
          <div className="text-4xl mb-1">{behaviorInfo.icon}</div>
          <div className="text-sm text-petverse-muted">Verhalten</div>
          <div className="font-bold text-lg text-petverse-text">{behaviorInfo.label}</div>
        </div>
      </div>

      <div className="space-y-2">
        <div className="flex justify-between text-sm">
          <span className="text-petverse-muted">Level {level}</span>
          <span className="font-medium text-petverse-text">XP: {experience} / {xpForNextLevel}</span>
        </div>
        <div className="h-2 bg-petverse-border rounded-full overflow-hidden">
          <div
            className="h-full bg-gradient-to-r from-petverse-primary to-petverse-accent rounded-full transition-all duration-500"
            style={{ width: `${progressPercent}%` }}
          />
        </div>
      </div>
    </div>
  );
}