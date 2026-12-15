# AI / NVIDIA NIM

## Default model
`nvidia/nemotron-3.5-lightning-30b-a3b`

NVIDIA's current model card lists German among supported languages and describes the model for agentic workflows. For short pet dialogue, disable reasoning unless an evaluated use case demonstrates a benefit.

## Fallback
`nvidia/nemotron-3.5-bolt-e4b` is configured as a candidate fallback. Verify availability and model ID in NVIDIA Build before production rollout.

## API
`POST https://integrate.api.nvidia.com/v1/chat/completions`

The initial adapter uses the OpenAI-compatible chat-completions shape. API keys stay server-side.

## Guardrails
- Dialogue only; no tool calls.
- Never accept model output as simulation commands.
- Bound user input and output tokens.
- Timeout and rate-limit requests.
- Local deterministic fallback when NIM is unavailable.
- Do not send sensitive user data or unnecessary conversation history.
- Make external processing transparent and provide an opt-out.
- Store memories only through explicit, validated application logic.
