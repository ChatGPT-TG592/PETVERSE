import { useState } from "react";
import { Canvas } from "@react-three/fiber";

const API = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000";

function PetScene() {
  return (
    <Canvas camera={{ position: [0, 1.7, 5], fov: 42 }}>
      <ambientLight intensity={1.2} />
      <directionalLight position={[3, 5, 3]} intensity={2} />
      <mesh position={[0, 0.65, 0]} castShadow>
        <sphereGeometry args={[0.72, 32, 32]} />
        <meshStandardMaterial color="#b89aff" roughness={0.65} />
      </mesh>
      <mesh position={[-0.48, 1.25, 0]} rotation={[0, 0, -0.35]}>
        <coneGeometry args={[0.22, 0.55, 24]} />
        <meshStandardMaterial color="#d5c4ff" />
      </mesh>
      <mesh position={[0.48, 1.25, 0]} rotation={[0, 0, 0.35]}>
        <coneGeometry args={[0.22, 0.55, 24]} />
        <meshStandardMaterial color="#d5c4ff" />
      </mesh>
      <mesh position={[-0.23, 0.78, 0.64]}>
        <sphereGeometry args={[0.07, 16, 16]} />
        <meshStandardMaterial color="#17131f" />
      </mesh>
      <mesh position={[0.23, 0.78, 0.64]}>
        <sphereGeometry args={[0.07, 16, 16]} />
        <meshStandardMaterial color="#17131f" />
      </mesh>
    </Canvas>
  );
}

export default function App() {
  const [name, setName] = useState("Mochi");
  const [message, setMessage] = useState("");
  const [reply, setReply] = useState("Hallo! Ich freue mich, dich zu sehen. 🐾");
  const [petId, setPetId] = useState<string | null>(null);

  async function adopt() {
    const response = await fetch(`${API}/api/v1/pets`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ name, species: "cat" }),
    });
    if (response.ok) setPetId((await response.json()).id);
  }

  async function talk() {
    if (!petId || !message.trim()) return;
    const response = await fetch(`${API}/api/v1/pets/${petId}/dialogue`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message }),
    });
    if (response.ok) setReply((await response.json()).text);
    setMessage("");
  }

  return (
    <main className="shell">
      <header><span className="mark">P</span><div><b>PETVERSE</b><small>A world for your little friend.</small></div></header>
      <section className="hero">
        <div className="scene"><PetScene /></div>
        <div className="panel">
          <p className="eyebrow">YOUR LITTLE UNIVERSE</p>
          <h1>Ein kleines Leben.<br /><em>Eine große Freundschaft.</em></h1>
          <p className="speech">{reply}</p>
          <label htmlFor="petname">Name deines Haustiers</label>
          <input id="petname" value={name} onChange={(e) => setName(e.target.value)} maxLength={32} />
          <button onClick={adopt}>{petId ? "Haustier adoptiert ✓" : "Haustier adoptieren"}</button>
          {petId && <div className="chat"><input value={message} onChange={(e) => setMessage(e.target.value)} placeholder="Schreib deinem Haustier ..." onKeyDown={(e) => e.key === "Enter" && talk()} /><button onClick={talk}>Senden</button></div>}
          <small className="notice">Foundation Preview · 3D-Demo · API erforderlich</small>
        </div>
      </section>
    </main>
  );
}
