import type {
  Pet,
  PetCreateRequest,
  PetListResponse,
  ActionRequest,
  ActionResponse,
  DialogueRequest,
  DialogueResponse,
  SpeciesInfo,
  SpeciesListResponse,
  Memory,
  MemoryCreateRequest,
  Interaction,
} from "@/types";

const API_BASE = import.meta.env.VITE_API_BASE_URL ?? "";

async function request<T>(endpoint: string, options: RequestInit = {}): Promise<T> {
  const response = await fetch(`${API_BASE}${endpoint}`, {
    headers: {
      "Content-Type": "application/json",
      ...options.headers,
    },
    ...options,
  });

  if (!response.ok) {
    const error = await response.json().catch(() => ({ detail: "Unknown error" }));
    throw new Error(error.detail || `HTTP ${response.status}`);
  }

  if (response.status === 204) {
    return {} as T;
  }

  return response.json();
}

export const api = {
  health: () => request<{ status: string; service: string }>("/api/v1/health"),

  species: {
    list: () => request<SpeciesListResponse>("/api/v1/species"),
    get: (species: string) => request<SpeciesInfo>(`/api/v1/species/${species}`),
  },

  pets: {
    list: () => request<PetListResponse>("/api/v1/pets"),
    get: (id: string) => request<Pet>(`/api/v1/pets/${id}`),
    create: (data: PetCreateRequest) => request<Pet>("/api/v1/pets", {
      method: "POST",
      body: JSON.stringify(data),
    }),
    action: (id: string, data: ActionRequest) => request<ActionResponse>(`/api/v1/pets/${id}/action`, {
      method: "POST",
      body: JSON.stringify(data),
    }),
    dialogue: (id: string, data: DialogueRequest) => request<DialogueResponse>(`/api/v1/pets/${id}/dialogue`, {
      method: "POST",
      body: JSON.stringify(data),
    }),
    memories: {
      list: (id: string, limit = 50) => request<Memory[]>(`/api/v1/pets/${id}/memories?limit=${limit}`),
      create: (id: string, data: MemoryCreateRequest) => request<Memory>(`/api/v1/pets/${id}/memories`, {
        method: "POST",
        body: JSON.stringify(data),
      }),
      delete: (petId: string, memoryId: string) => request<void>(`/api/v1/pets/${petId}/memories/${memoryId}`, {
        method: "DELETE",
      }),
    },
    interactions: {
      list: (id: string, limit = 100) => request<Interaction[]>(`/api/v1/pets/${id}/interactions?limit=${limit}`),
    },
  },
};