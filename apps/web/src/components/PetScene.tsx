"use client";

import { useMemo } from "react";
import { Canvas, useFrame, useThree } from "@react-three/fiber";
import { Html, OrbitControls, Stage, Environment, ContactShadows } from "@react-three/drei";
import * as THREE from "three";

interface PetSceneProps {
  species: string;
  mood: string;
  behaviorState: string;
  className?: string;
}

const speciesConfigs: Record<string, {
  bodyColor: string;
  accentColor: string;
  eyeColor: string;
  scale: number;
  bodyShape: "sphere" | "capsule" | "box";
  hasEars: boolean;
  earShape: "cone" | "sphere" | "triangle";
  hasTail: boolean;
  tailShape: "curve" | "straight" | "fluffy";
}> = {
  dog: {
    bodyColor: "#8B7355",
    accentColor: "#D2B48C",
    eyeColor: "#2C1810",
    scale: 1.2,
    bodyShape: "capsule",
    hasEars: true,
    earShape: "triangle",
    hasTail: true,
    tailShape: "curve",
  },
  cat: {
    bodyColor: "#B89AFF",
    accentColor: "#D5C4FF",
    eyeColor: "#17131F",
    scale: 1.0,
    bodyShape: "sphere",
    hasEars: true,
    earShape: "cone",
    hasTail: true,
    tailShape: "curve",
  },
  parrot: {
    bodyColor: "#FF6B35",
    accentColor: "#FFD700",
    eyeColor: "#1A1A1A",
    scale: 0.8,
    bodyShape: "sphere",
    hasEars: false,
    earShape: "sphere",
    hasTail: true,
    tailShape: "straight",
  },
  hamster: {
    bodyColor: "#F5DEB3",
    accentColor: "#DEB887",
    eyeColor: "#1A1A1A",
    scale: 0.4,
    bodyShape: "sphere",
    hasEars: true,
    earShape: "sphere",
    hasTail: false,
    tailShape: "straight",
  },
  tortoise: {
    bodyColor: "#8FBC8F",
    accentColor: "#6B8E23",
    eyeColor: "#1A1A1A",
    scale: 0.9,
    bodyShape: "box",
    hasEars: false,
    earShape: "sphere",
    hasTail: true,
    tailShape: "straight",
  },
  guinea_pig: {
    bodyColor: "#D2B48C",
    accentColor: "#8B7355",
    eyeColor: "#1A1A1A",
    scale: 0.6,
    bodyShape: "capsule",
    hasEars: true,
    earShape: "sphere",
    hasTail: false,
    tailShape: "straight",
  },
  rabbit: {
    bodyColor: "#F5F5F5",
    accentColor: "#E8E8E8",
    eyeColor: "#C0392B",
    scale: 0.8,
    bodyShape: "sphere",
    hasEars: true,
    earShape: "cone",
    hasTail: true,
    tailShape: "fluffy",
  },
  hedgehog: {
    bodyColor: "#8B7355",
    accentColor: "#5D4E37",
    eyeColor: "#1A1A1A",
    scale: 0.5,
    bodyShape: "sphere",
    hasEars: true,
    earShape: "sphere",
    hasTail: false,
    tailShape: "straight",
  },
  salamander: {
    bodyColor: "#FF6B35",
    accentColor: "#FFD700",
    eyeColor: "#1A1A1A",
    scale: 0.7,
    bodyShape: "capsule",
    hasEars: false,
    earShape: "sphere",
    hasTail: true,
    tailShape: "curve",
  },
  koala: {
    bodyColor: "#7A7A7A",
    accentColor: "#A0A0A0",
    eyeColor: "#1A1A1A",
    scale: 1.0,
    bodyShape: "sphere",
    hasEars: true,
    earShape: "sphere",
    hasTail: false,
    tailShape: "straight",
  },
};

function PetModel({ species, mood, behaviorState }: { species: string; mood: string; behaviorState: string }) {
  const config = speciesConfigs[species] || speciesConfigs.cat;
  const { bodyColor, accentColor, eyeColor, scale, bodyShape, hasEars, earShape, hasTail, tailShape } = config;

  const groupRef = useMemo(() => new THREE.Group(), []);
  const time = useThree((state) => state.clock.getElapsedTime());

  const isSleeping = behaviorState === "sleeping" || mood === "sleepy";
  const isHappy = mood === "happy" || mood === "excited" || mood === "playful";
  const isSad = mood === "lonely" || mood === "sad" || mood === "annoyed";

  useFrame(() => {
    if (!isSleeping) {
      groupRef.current.rotation.y = Math.sin(time * 0.5) * 0.15;
      groupRef.current.position.y = Math.sin(time * 2) * 0.05;
    }

    if (isHappy && !isSleeping) {
      groupRef.current.rotation.z = Math.sin(time * 3) * 0.05;
    }
  });

  const createBody = () => {
    switch (bodyShape) {
      case "capsule":
        return (
          <mesh castShadow receiveShadow>
            <capsuleGeometry args={[0.5 * scale, 0.6 * scale, 8, 16]} />
            <meshStandardMaterial color={bodyColor} roughness={0.7} metalness={0.1} />
          </mesh>
        );
      case "box":
        return (
          <mesh castShadow receiveShadow>
            <boxGeometry args={[0.8 * scale, 0.5 * scale, 1.0 * scale]} />
            <meshStandardMaterial color={bodyColor} roughness={0.8} metalness={0.05} />
          </mesh>
        );
      default:
        return (
          <mesh castShadow receiveShadow>
            <sphereGeometry args={[0.65 * scale, 32, 32]} />
            <meshStandardMaterial color={bodyColor} roughness={0.65} metalness={0.1} />
          </mesh>
        );
    }
  };

  const createEars = () => {
    if (!hasEars) return null;

    const earPositions = earShape === "cone"
      ? [[-0.35 * scale, 0.8 * scale, 0], [0.35 * scale, 0.8 * scale, 0]]
      : [[-0.3 * scale, 0.7 * scale, 0.2 * scale], [0.3 * scale, 0.7 * scale, 0.2 * scale]];

    return earPositions.map((pos, i) => (
      <mesh key={i} position={pos} rotation={earShape === "cone" ? [0, 0, i === 0 ? -0.3 : 0.3] : [0, 0, 0]} castShadow>
        {earShape === "cone" && <coneGeometry args={[0.15 * scale, 0.35 * scale, 16]} />}
        {earShape === "sphere" && <sphereGeometry args={[0.12 * scale, 16, 16]} />}
        {earShape === "triangle" && <coneGeometry args={[0.18 * scale, 0.4 * scale, 3]} />}
        <meshStandardMaterial color={accentColor} roughness={0.7} />
      </mesh>
    ));
  };

  const createEyes = () => {
    const eyeOffset = isSleeping ? 0.02 : 0;
    const eyeScale = isSleeping ? 0.1 : 1;

    return [
      <mesh key="left" position={[-0.18 * scale, 0.15 * scale, 0.55 * scale]} scale={[1, eyeScale, 1]}>
        <sphereGeometry args={[0.08 * scale, 16, 16]} />
        <meshStandardMaterial color={eyeColor} roughness={0.3} />
      </mesh>,
      <mesh key="right" position={[0.18 * scale, 0.15 * scale, 0.55 * scale]} scale={[1, eyeScale, 1]}>
        <sphereGeometry args={[0.08 * scale, 16, 16]} />
        <meshStandardMaterial color={eyeColor} roughness={0.3} />
      </mesh>,
    ];
  };

  const createTail = () => {
    if (!hasTail) return null;

    return (
      <mesh position={tailShape === "curve" ? [0, 0.3 * scale, -0.6 * scale] : [0, 0.2 * scale, -0.7 * scale]}
            rotation={tailShape === "curve" ? [0.5, 0, 0] : [0.3, 0, 0]}
            castShadow>
        {tailShape === "fluffy" ? (
          <sphereGeometry args={[0.1 * scale, 16, 16]} />
        ) : tailShape === "curve" ? (
          <coneGeometry args={[0.08 * scale, 0.4 * scale, 8]} />
        ) : (
          <coneGeometry args={[0.05 * scale, 0.3 * scale, 8]} />
        )}
        <meshStandardMaterial color={accentColor} roughness={0.7} />
      </mesh>
    );
  };

  const createKoalaNose = () => {
    if (species !== "koala") return null;
    return (
      <mesh position={[0, 0.05 * scale, 0.62 * scale]} castShadow>
        <sphereGeometry args={[0.18 * scale, 16, 16]} />
        <meshStandardMaterial color="#1A1A1A" roughness={0.5} />
      </mesh>
    );
  };

  return (
    <group ref={groupRef}>
      {createBody()}
      {createEars()}
      {createEyes()}
      {createTail()}
      {createKoalaNose()}
    </group>
  );
}

export function PetScene({ species, mood, behaviorState, className }: PetSceneProps) {
  return (
    <Canvas
      camera={{ position: [0, 1.2, 4], fov: 40 }}
      style={{ width: "100%", height: "100%", outline: "none" }}
      className={className}
    >
      <Stage
        contactShadowOpacity={0.3}
        environment="city"
        intensity={1.5}
        shadows={true}
        preset="rembrandt"
      >
        <PetModel species={species} mood={mood} behaviorState={behaviorState} />
        <ContactShadows opacity={0.4} scale={3} blur={2} far={5} />
      </Stage>
      <OrbitControls enablePan={false} enableZoom={true} minDistance={2} maxDistance={8} autoRotate={true} autoRotateSpeed={0.3} />
    </Canvas>
  );
}