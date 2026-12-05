# stick3d-render
Public render-only repo for Stick Parables TV 3D Shorts. Contains only Blender scene scripts (plain bpy Python) and render jobs (story text + timing). No secrets.
- `scenes/*.py` build a scene and render frames: `blender -b -P scenes/<set>.py -- <story.json> <jobdir> [--range A B] [--res 0.75] [--rcyc CPU --samples 12]`
- `.github/workflows/` render on GitHub-hosted runners.
