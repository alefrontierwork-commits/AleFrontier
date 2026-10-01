# Marble import workflow — AshCity

This project uses Unreal Engine 5.7. Marble assets belong in `Content/Marble/`.
No Marble export or Gaussian-splat renderer plugin is included yet.

## Choose an export

- **Editable geometry:** export a high-resolution textured mesh from Marble. Keep its texture files beside the mesh. Import it through Unreal's mesh importer into `Content/Marble/Meshes/`. Use the collider mesh export separately for collision or navigation; it is not a visual substitute for the textured mesh.
- **Gaussian splat appearance:** export a splat file from Marble and use a renderer plugin that explicitly supports that exact file format and Unreal Engine 5.7. Unreal does not render a splat merely because its file is copied into `Content/`. Install and enable the selected plugin, then follow its importer instructions.

## Import and place a mesh

1. Copy the mesh export and its textures into `Content/Marble/Incoming/`.
2. In Unreal Editor, import the mesh into `/Game/Marble/Meshes/` and enable **Import Textures** and **Create Materials** where offered.
3. Import the collider export, if supplied, into `/Game/Marble/Collision/` as a separate asset. Assign simple collision to the visual mesh or use the collider mesh where appropriate; inspect it before enabling complex collision.
4. Place the imported visual mesh in `L_AshCity` or a dedicated test level first. Check scale, orientation, material appearance, collision, navigation, and packaged-build rendering before using it in the playable level.

## Gaussian splat checks

Before selecting a renderer plugin, confirm its supported Unreal version, Marble export format (for example PLY or SPZ), platform/rendering requirements, and redistribution terms. Keep the original export under `Incoming/`; import or convert a working copy. Test the splat in a separate level before mixing it with AshCity's existing geometry.

## Current state

- Project version: Unreal Engine 5.7 (`AshCity.uproject`).
- Ready: project-local landing folders and this import workflow.
- Pending: a Marble export from the user and, for splats, a compatible renderer plugin. No asset has been imported or placed in a level yet.
