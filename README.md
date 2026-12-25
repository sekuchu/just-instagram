# Just Instagram

Personal-use modification of Instagram Android (461.0.0.0.0, arm64) that removes Reels discovery and feed recommendations while preserving direct Reel links and all unrelated Instagram features.

## Features
- Removes the Reels tab from the bottom navigation bar
- Blocks Reels browsing entry points while allowing explicit direct Reel links
- Clamps direct-linked Reels to a single item (no vertical swipe, fling, auto-advance, or pull-to-refresh)
- Filters Reel items and suggested Reels out of the home feed while keeping normal photo, carousel, and video posts
- Adds a native **Scroll Control** row in **Settings and activity** with persistent per-feature toggles
- Custom **Just Instagram** app label and launcher icon

## Build & Sign
1. Apply smali patches and assemble modified DEX files in WSL (/root/uninsta).
2. Generate icon assets and patched AndroidManifest.xml:
   ```powershell
   python work/patch_manifest_and_icon.py
   ```
3. Repackage, zipalign, and sign with `apksigner`.
