# Cinematic overhaul — blocked at the artwork quality gate

## Latest correction: remove dolls; static cinematic humans only

The active profile now uses **environment-only compositions**. The procedural Price/Ghost/Soap/Gaz drawing functions, head/arm/body animation code, exported human SVGs and weak helicopter overlay have been removed. All eight desktop and mobile scene assets are regenerated without human substitutes. Existing generated bunker architecture remains, along with the real professional text, data and working updater. This clean fallback is not presented as a completed realistic-operator overhaul.

Human artwork must now be static raster imagery, preferably complete baked scenes with matching anatomy, camera perspective, light and contact shadows. No character movement, frame sequence, breathing, head-turn simulation, puppet rig or sliding cutout is requested. The manifest and prompts carry this updated rule. The close-up Ghost interlude is optional; eight scene-specific complete compositions remain required for the full replacement. Reserved insertion slots are recorded in `assets/frozen-bunker/STATIC-ART-SLOTS.json`; empty placeholder boxes are deliberately not drawn in the profile.

The older statements below about preserving the README entirely describe the previous preparation-only stage. The latest cleanup changes active artwork references and regenerated images while retaining the same information and automation. No changes are pushed automatically.

The working profile has **not** been replaced. The existing README, assets, dynamic updater and Actions workflow are preserved.

The built-in image generator was tested with a complete photorealistic hero composition: Ghost in the foreground, Price at a snow-covered bunker entrance, a distant helicopter, physically consistent lighting, and quiet space for Thisul's identity. It returned an **output moderation block**, so no usable cinematic asset was produced. This is a tool outcome, not a claim that the requested fan-art style is prohibited. No repeated cartoon/vector substitutes were created and no official game artwork was downloaded. The earlier generated bunker environment remains in the working repo but is not evidence that the new realistic operator requirement has been met.

The CLI/API image-generation fallback exists, requires `OPENAI_API_KEY`, and has not been selected or used. Do not put API keys into this repository or chat.

## Artwork to supply

See [manifest.json](manifest.json) and the exact individual prompts in [prompts/](prompts/). The manifest specifies filenames, dimensions, formats, transparency, camera, lighting, identities, text-safe regions, animation requirements, provenance and review state for every scene.

Required coherent raster scenes:

1. `00-hero.png`: realistic Ghost/Price mountain insertion and distant helicopter; 2048×1152.
2. `01-identity.png`: Price leaning over a physical map and dossier table; 2048×1024.
3. `02-intelligence.png`: Ghost seated/leaning at distinct project-analysis stations; 2048×1152.
4. `03-engineering.png`: Soap working with a rugged laptop and equipment; 2048×1024.
5. `04-road.png`: realistic snow-covered satellite reconnaissance terrain on a physical display; 2048×1024.
6. `05-signals.png`: Gaz seated at communications equipment, with a clear physical monitor for real data; 2048×1152.
7. `06-extraction.png`: Gaz in a different pose at realistic radio/satellite communications hardware; 2048×1024.
8. `07-ceasefire.png`: naturally interacting seated/standing Ghost, Price, Soap and Gaz in a warm Christmas lounge; 2048×1152.
9. `08-ghost-reveal.png`: detailed skull-mask/eyes close-up in a cold corridor; 1536×1024.

These are complete compositions; transparency is **not** required. Integrated characters avoid mismatched light, contact shadows or pasted-cutout appearance. PNG is preferred; high-quality JPEG or WebP is accepted. The source must be original generated artwork or appropriately licensed, with its generation/license record. Please provide the images as attachments or a local folder path; a candidate hero can be supplied first to validate the quality before sourcing the whole set.

No human animation frames are needed. `optional_animation_assets` is now empty. Static scene artwork will not be deformed to fake walking, breathing or head movement. Use local environmental lighting, snow, fog and restrained scene-wide camera movement only. No autoplay audio is planned.

## Prepared intake/render pipeline

`scripts/cinematic_assets.py` is isolated from the active profile. It imports and verifies raster formats/dimensions, preserves original files, requires provenance, defaults each image to `awaiting_visual_review`, and refuses a complete draft until all required art is supplied and reviewed.

```powershell
python scripts/cinematic_assets.py --check
python scripts/cinematic_assets.py --import 00-hero --source "C:\Artwork\00-hero.png" --provenance "Original generated artwork; model/tool and generation record"
```

Inspect imported artwork before setting that asset's `reviewed` field to `true` in the manifest. Review recognition, realistic anatomy, textures, shared lighting, grounded shadows, distinct poses, quiet text zones and consistent architecture. Do not mark artwork reviewed merely because file validation passes.

Once all eight required scenes pass the artistic gate (the additional Ghost close-up is optional):

```powershell
python scripts/cinematic_assets.py --build-draft
```

This creates self-contained raster-first SVGs and `.preview/cinematic-v2/README.draft.md`, using the real existing snapshot for telemetry and Asia/Colombo for countdown. JPEG encodings are cached by source hash; image generation is never part of daily updates. The prototype uses raster scenes for people, environments and equipment, with separate text/data layers and a mobile image-above-text treatment. It draws no replacement human anatomy and applies no transforms to body parts.

The renderer is a **prepared draft pipeline**, not a finished visual implementation. Text-safe areas, precise monitor registration, typography, seam alignment and lighting masks must be tuned against the actual supplied images. `scripts/cinematic_effects.py` prepares layered snow and a 12-second localized light-exposure mask over real Ghost raster textures, with reduced-motion alternatives. The mask registration is provisional until a suitable face image is supplied and inspected; this is not a fabricated cinematic preview. Monitors may require bounds adjustments to keep the grid inside the photographed display. No new animation-compatibility claim is made before actual assets are rendered and tested.

## Activation and validation still required

No working README or workflow has been rewired to the new draft. After successful artistic review, desktop/mobile screenshot inspection and embedded-image tests, activation can replace the old image references, remove the obsolete vector-operator rendering path and hook the cinematic date/telemetry renderer into the existing daily workflow. Keep the current full accessible text, all links, real data and fan disclaimer. Only date and statistics layers should change during daily updates; artwork and real motion frames stay static.

Do not push or describe the overhaul as complete until suitable realistic artwork is integrated and the quality checklist passes.
