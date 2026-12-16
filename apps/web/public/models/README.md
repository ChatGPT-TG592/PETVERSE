# 3D Models Directory

Place GLB/GLTF model files here for each species.

## Required Models

- `dog.glb`
- `cat.glb`
- `parrot.glb`
- `hamster.glb`
- `tortoise.glb`
- `guinea_pig.glb`
- `rabbit.glb`
- `hedgehog.glb`
- `salamander.glb`
- `koala.glb`

## Model Specifications

- Format: GLB (binary GLTF)
- Scale: Models should be roughly 1 unit = 1 meter
- Origin: Centered at feet/base
- Animations (optional but recommended):
  - `idle` - Standing/waiting
  - `sleep` - Sleeping pose
  - `eat` - Eating animation
  - `play` - Playing/happy animation
  - `walk` - Walking animation

## Fallback

If models are not present, the PetScene component will render procedural geometries as fallback.

## Sources

Free/CC0 models can be found at:
- https://github.com/khronosgltf/gltf-sample-models
- https://poly.pizza/
- https://sketchfab.com/
- https://www.turbosquid.com/ (free section)

Please verify licenses before adding models to the repository.