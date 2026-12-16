"use client";

import { useEffect, useRef } from "react";
import type { DialoguePanelProps } from "@/types";

export function DialoguePanel({ pet, isOpen, onClose, onSend, message, setMessage }: DialoguePanelProps) {
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [message]);

  if (!isOpen) return null;

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/60 backdrop-blur-sm" onClick={onClose}>
      <div
        className="glass w-full max-w-md max-h-[80vh] flex flex-col"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex items-center justify-between p-4 border-b border-petverse-border">
          <h3 className="text-lg font-bold text-petverse-text flex items-center gap-2">
            <span className="text-xl">💬</span>
            Chat mit {pet.name}
          </h3>
          <button
            onClick={onClose}
            className="p-2 rounded-lg hover:bg-petverse-border transition-colors text-petverse-muted hover:text-petverse-text"
            aria-label="Chat schließen"
          >
            <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>

        <div className="flex-1 overflow-y-auto p-4 space-y-4" id="messages">
          <div className="flex justify-start">
            <div className="bg-petverse-primary/20 text-petverse-text px-4 py-3 rounded-2xl rounded-bl-sm max-w-[80%]">
              <p className="text-sm">{message || "Tippe eine Nachricht..."}</p>
            </div>
          </div>
          <div ref={messagesEndRef} />
        </div>

        <form onSubmit={onSend} className="p-4 border-t border-petverse-border">
          <div className="flex gap-2">
            <input
              type="text"
              value={message}
              onChange={(e) => setMessage(e.target.value)}
              placeholder="Schreib deinem Haustier..."
              className="input flex-1"
              autoFocus
              maxLength={1000}
            />
            <button
              type="submit"
              className="btn-primary px-6 whitespace-nowrap"
              disabled={!message.trim()}
            >
              Senden
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}