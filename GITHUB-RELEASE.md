# Better Default 1.9.0 — Revision 12 compatibility

Updated for the December 16, 2026 PokeMMO interface rework, keeping the familiar Better Default design.

## Downloads

| File | Platform |
|---|---|
| `Better-Default-1.9.0.mod` | Desktop (PC) |
| `Better-Default-1.9.0-Mobile-Beta.zip` | Android and iPhone / iPad (Mobile Beta) |

## What's new

- Revision 12 compatibility, retaining the original Better Default artwork, customization and 13 presets.
- Updated shared HUD colors and chat preview styling. Native December interface definitions retained, including the Encounter Tracker pinning and Donator countdown surfaces.
- New color options: HUD friend names, team names and whisper text, premium highlight, and battle stat increase/decrease backgrounds.
- New Location HUD and Chat preview opacity choices.
- Four game-derived presets (Standard, Colour-blind safe, High contrast, and High contrast + colour-blind safe), alongside the 13 Better Default presets. The game accessibility changes are primarily HUD-focused; no full accessibility certification is claimed.
- Restored desktop Bag header and pocket layout, PC preview spacing, Trainer Card date-band accent, Type Chart anchor, Pokémon Summary spacing and fading location HUD backdrop.
- Mobile A/B and D-pad textures styled at 1x, 2x and 3x, retaining the official control regions and alpha silhouettes.
- **83 desktop settings (67 colours + 16 other settings)** and **78 mobile settings (63 colours + 15 other settings)**.

## Compatibility and testing

The desktop development build (dev07) was successfully loaded and manually reviewed on Linux by the owner. The final package changes only release metadata and this README. Mobile Beta passed static package, XML, preset, atlas and ordered-reference audits; the Revision 12 mobile build has not yet been run on Android or iOS. Windows-specific runtime and all individual preset combinations have not been independently tested. Separate desktop/mobile packages are retained; stacked-theme migration is deferred until the official authoring guide is available.

## Install / update

Disable/remove earlier Better Default copies before importing. Import the file as-is through Mod Management; do not extract it. Select **Better Default** on PC or **Better Default (Mobile Beta)** on mobile in Settings → Interface → Theme. Apply your preferred preset once to initialize new settings; this resets customized preset values. Restart if prompted. If the mobile theme fails, disable it and use the official default while reporting the issue.

Credits: Better Water Levels (Fancy) by Pancho412, recoloured to match Better Default. Existing artwork credits remain unchanged.

Official game changelog: https://forums.pokemmo.com/index.php?/topic/202235-changelog-december-16th-2026/
Full Better Default changelog: https://github.com/haqzo/better-default/blob/main/CHANGELOG.md
