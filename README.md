> **Development branch — not a stable release.** [Development archive and test records](docs/research/2026-12-20-development-archive.md) · [Published main branch](https://github.com/haqzo/better-default/tree/main)

<h1 align="center">
  <img src="docs/branding/readme-header.png" alt="Better Default" width="610">
</h1>

PokeMMO's default theme, cleaned up and restyled to match the newer HUD while keeping the familiar layout. Better Default includes **13 presets**, an integrated **Type Chart**, and **83 desktop customization options** — 67 colour options and 16 additional settings — all in one theme. There is also a **Mobile Beta** for phones and tablets (Android and iPhone / iPad).

**PC · Mobile Beta (Android / iOS)**

[![Latest release](https://img.shields.io/github/v/release/haqzo/better-default?style=flat-square)](https://github.com/haqzo/better-default/releases) [![Release downloads](https://img.shields.io/github/downloads/haqzo/better-default/total?style=flat-square)](https://github.com/haqzo/better-default/releases) [![Stars](https://img.shields.io/github/stars/haqzo/better-default?style=flat-square)](https://github.com/haqzo/better-default/stargazers)

[Downloads](https://github.com/haqzo/better-default/releases/latest) · [Installation (PC)](#install--update-pc) · [Mobile Beta](#mobile-beta) · [Theme settings](#theme-settings) · [What's new](#whats-new-in-190) · [Changelog](CHANGELOG.md)

## Latest stable release — Better Default 1.9.0 (Revision 12)

**New in 1.9.0:** Revision 12 compatibility for the December 16 PokeMMO interface rework, updated HUD styling, new colour and opacity options, restored Bag/PC/Trainer Card layouts, and recoloured mobile controls. The 13 Better Default presets remain, plus four game-derived presets. See [What's new in 1.9.0](#whats-new-in-190). Desktop dev07 was owner-tested on Linux; the updated Mobile Beta has passed static checks but has not yet been tested on a device.

![Better Default – trainer card with the header band and the Type Chart](screenshots/1.8.0/pc-1-trainer-card-header-typechart.png)

## Download

Get the latest `.mod` files from the [GitHub Releases page](https://github.com/haqzo/better-default/releases/latest):

| File | For |
|---|---|
| `Better-Default-1.9.0.mod` | **PC** |
| `Better-Default-1.9.0-Mobile-Beta.zip` | **Phones and tablets, Android and iPhone / iPad — BETA**. The `.zip` is the mod itself: import it as it is, don't unzip it. |

Enable only **one** Better Default mod at a time.

## Install / update (PC)

1. Close PokeMMO.
2. Place the downloaded `.mod` file in `<PokeMMO>/data/mods/`. **Do not unzip it.**
3. Start PokeMMO and open **Mod Management**. Enable Better Default.
4. Go to **Settings → Interface → Theme** and select **Better Default**.
5. Open **Settings → Interface → Theme Settings** to customize the theme and choose a preset.
6. Press **Apply Theme Preset** after updating, so the new settings receive the selected preset's values.
7. Restart PokeMMO if prompted.

When updating, remove older Better Default `.mod` files from the mods folder first so you don't accidentally enable an outdated copy.

## Theme settings

There is just **one theme: Better Default**. Its appearance is controlled through **Settings → Interface → Theme Settings**, so you can customize the look without switching between separate theme versions.

- **Battle backdrop:** choose **Battle band** (the dark band behind battle buttons and messages) or **No backdrop**.
- **Login screen:** choose **Better Default backdrop**, **Better Default backdrop (no sparkles)**, or **Game login scene** (PokeMMO's own animated login scene).
- **Type Chart:** show the integrated Type Chart when hovering over your Trainer Card name, **always show** it under the card, or turn it off.
- **Bag pocket style:** choose from seven selection styles — Pill, Underline, Underline with faint buttons, Underline only, Pill + underline, Accent ring, or Accent ring + underline.
- **Window borders:** choose No border, Faint, Medium, or Strong, with Thin or Thick width and a customizable border colour.
- **Trainer card header:** Header band (the top of the card in the date band colour) or Plain card.
- **Stat bars:** the Pokédex Base Stats bars in their stat colours, in soft colours, or all in your Accent colour.

### Customization

Better Default has **83 options in total**:

- **67 colour options** for the theme's interface colours.
- **16 additional settings** for elements such as the battle backdrop, login screen, Type Chart, Bag pocket style, window borders, trainer card header, stat bars, encounter counter, Bag and Pokédex heights, selection ring, selected highlight, and window/panel edges.

The **13 Better Default presets** and four game-derived presets set the theme options, so you can start with a preset and customize from there.

### Presets

The four additional game-derived presets are Standard, Colour-blind safe, High contrast, and High contrast + colour-blind safe.

- Better Default
- PokeMMO Gold
- Amethyst
- Emerald
- Sakura
- Ember
- Arctic
- Crimson
- Graphite
- OLED Black
- Catppuccin Mocha
- Tokyo Night
- Better Default + high-contrast bars

Existing presets have also been refined. PokeMMO Gold now uses the game's own gold, Amethyst is deeper purple, Emerald is greener, Sakura is softer pink, Ember is more orange, Crimson is deeper red, and OLED Black now uses true black windows.

## Mobile Beta

Better Default has a version for **phones and tablets**. It is still a **beta**, so it comes as its own file: `Better-Default-1.9.0-Mobile-Beta.zip` (one file for Android and iPhone / iPad).

It uses the game's own phone layout (big touch buttons, full-screen windows), drawn in the Better Default style with the same colours and the same 13 Better Default presets and four game-derived presets as on PC.

![Mobile Beta – battle move buttons and effectiveness labels](screenshots/1.7.5-mobile/10-battle-moves.jpg)

### Install (phone / tablet)

1. Download `Better-Default-1.9.0-Mobile-Beta.zip` to your phone. **Do not unzip it** (on iPhone, don't tap it in the Files app — Files would unpack it). It's about 10 MB; a much smaller file means the download went wrong.
2. In PokeMMO open **Mod Management → Import Mod** and pick the `.zip`. Remove or disable other Better Default mods.
3. Enable **Better Default**.
4. Go to **Settings → Interface → Theme**, select **Better Default (Mobile Beta)** and restart.
5. Press **Apply Theme Preset** once.

### What's drawn for the phone

- **Full-screen windows** also fill the strip under the game area, so there's no black band at the bottom of the screen.
- **Rounder corners** made for touch, and the new HUD's **line icons** on the phone buttons.
- **Pokémon Summary:** tab buttons with icons (the open page is a bright tile with an Accent border, the others are faint), dark patterned move cards with an Accent stripe, and a small gap between the value boxes.
- **Battle:** move buttons as big type tags (type colour, soft gradient, type symbol); sharp effectiveness labels (Super effective, Effective, Not very effective, Immune, Status) that fit inside their pill; round battle buttons with the HUD's icons; an item description panel in the battle Bag.
- Smoothly scaled type and move tags, rounded checkboxes, the chat window in the Chat background colour, more padding on Gift Shop cards, and the Fancy berry water drops like on PC.

![Mobile Beta – Pokémon Summary moves](screenshots/1.7.5-mobile/04-summary-moves.jpg)

### Mobile settings

**78 options: 63 colours + 15 settings**, and all 13 Better Default presets plus four game-derived presets. The following describes the mobile options inherited from 1.8.0; the PC-only ones (Bag height, Pokédex height, Encounter counter style and its colours, Type chart, Summary item bar) are left out. Battle backdrop, Trainer card header and Stat bars work on phones too. Window border and Window border width are called *(popups)* on phones, because they only show on popups and NPC dialogue there.

Phone-only settings:

- **Summary tabs: open page border:** Tab border accent / Tab border soft / Tab border off.
- **Summary tabs: other pages:** Other tabs faint / Other tabs solid / Other tabs icons only.
- **Battle move buttons:** Moves bright / Moves deeper / Moves dark.

### Known beta limits

- Revision 12 Mobile Beta: static audits passed; Android and iPhone / iPad runtime testing is still outstanding. Earlier versions were tested on Android. Feedback welcome.
- The A/B and D-pad graphics have been recoloured; the actual position and input behavior remain controlled by the game.
- Type and move tags can only be smoothed, not made sharper: the game draws them at their own pixel size on phones.

Feedback and phone screenshots are very welcome.

## Better Items

**Better Items**, my separate item-icon mod, works great alongside Better Default. The two mods complement each other visually, but they also work independently — you can use Better Items with other themes too.

- [Better Items on GitHub](https://github.com/haqzo/better-items-)
- [Better Items forum thread](https://forums.pokemmo.com/index.php?/topic/201627/)

## What's new in 1.9.0

- Revision 12 compatibility with the December 16 interface rework.
- Six new colour options: friend, team and whisper text, premium highlight, and battle stat increase/decrease backgrounds.
- Location HUD and chat preview opacity settings.
- Updated shared HUD colors, native encounter pinning and Donator countdown surfaces.
- Restored desktop Bag header, PC preview spacing, Trainer Card accent, Type Chart anchor, Pokémon Summary spacing and fading HUD backdrop.
- Recoloured mobile A/B buttons and D-pad at all three resolutions.
- Existing screenshots below and above this section are earlier-version design references, not fresh 1.9.0 captures.

**Testing:** Desktop dev07 successfully tested by the owner on Linux. Mobile Beta passed static package and reference audits, but Android/iOS runtime is not yet verified for Revision 12. Windows-specific runtime and all individual settings have not been independently tested. Separate packages retained; no stacked-theme migration yet.

## What's new in 1.8.0

![Status icons in battle: sleep and badly poisoned](screenshots/1.8.0/pc-4-status-icons-battle.png)

- **Status icons** (frozen, paralysis, burn, poison, sleep, badly poisoned) are small tags in the type-tag style.
- **Gender, season and time-of-day icons** are cleaner, with soft shading — same shapes and sizes.
- **Gift Shop:** NEW / LIMITED / ON SALE / SEASONAL are type-tag style labels instead of hanging ribbons, in all 8 Gift Shop languages.
- **Better Default cursors** on PC, inspired by Bibata Modern Ice: rounded, white with a blue border and a soft shadow.
- **New settings:** Trainer card header (Header band / Plain card) and Stat bars (Stat colours / Soft colours / Accent bars), on PC and phones.
- **Type Chart:** new choice *Always show* (PC).
- **Better Default preset:** No backdrop and "Underline, faint buttons" pockets by default (PC also Bag 658 / Pokédex 530). Press **Apply Theme Preset** to get them.
- **Mobile Beta:** one `.zip` for Android and iPhone / iPad, only the phone theme inside (no more "not a mobile theme" message), and Battle backdrop is a phone setting too.

![Pokédex Base Stats with Soft colours](screenshots/1.8.0/pc-2-base-stats-soft.png)

![Better Default cursors](screenshots/1.8.0/pc-6-cursors.png)

Full details: [CHANGELOG.md](CHANGELOG.md).

## 1.7.5

- **New: Better Default Mobile (Beta)** for phones and tablets, as a separate download.
- **PC:** no changes — the PC theme is the same as in 1.7.0.

## 1.7.0

### Redesigned Type & Move Tags

- Completely redrawn Type, Move, and Damage Class tags (Physical, Special, and Status).
- Updated in all seven supported languages: English, German, Spanish, French, Italian, Korean, and Chinese.
- Official type colours, soft gradients, modern symbols, and improved readability.
- In Pokémon Summary, move tags are now as tall as the move boxes and sit directly beside them, with move names centered.

### New customization options

- Added seven Bag pocket selection styles.
- Added customizable Window Borders with four styles: No border, Faint, Medium, and Strong.
- Added Thin and Thick border widths, plus a new Window border colour option.
- Added an option to show the integrated Type Chart when hovering over your Trainer Card name, or turn it off.

### Presets

- Added two new presets: **Catppuccin Mocha** and **Tokyo Night**.
- Refined the colours of existing presets, including true black windows for OLED Black.

### Icon and interface improvements

- Redrawn small interface icons such as settings, trash, lock, pin, and sort icons.
- Updated pixel icons — including BP, coins, clock, seasons, shiny stars, Alpha, hordes, and status icons — to match the cleaner Better Items look.
- Updated the Login Screen logo with the same bold, condensed typography used by the tags.
- Made the Bag pocket row taller and centered its icons.
- Widened Pokémon Summary by 4px to better fit shiny star, Alpha, and Hidden Ability badges.
- Improved the alignment of the Item Held tile and bar.
- Updated GTL item icons to use the same tile style as Bag slots.
- Poké Mart item names now stop before the item icon instead of running underneath it.

## Previous updates

### 1.6.5

- **One theme instead of separate versions:** Battle backdrop and Login screen are now dropdowns in Theme Settings, so "(no backdrop)", "(game login)" and "(no backdrop, game login)" are gone.
- Added Encounter counter style, Bag height, Pokédex height, Selection ring, Selected highlight and Edges settings, plus a new **Encounter accent** colour.
- One-window Bag, an accent line on the encounter counter, rounded login announcement buttons and outlined battle stat labels.
- Spacing fixes for − value + rows, dropdown lists, the GTL Item Market and purchase confirm, and the PC preview corners.
- Expanded customization to 68 options: 60 colours and 8 settings.

### 1.6.0

Updated Better Default for **PokeMMO theme revision 11**, restoring compatibility with the game update and incorporating its refreshed fonts, HUD fonts, HUD atlas, widgets, and mail reward slot.

- Improved Pokémon Summary styling and layout.
- Refined PC Deposit Box positioning and window styling.
- Fixed Gift Shop Buy button sizing.
- Improved login menu button spacing.
- Adjusted Settings → Other column widths.
- Added spacing between Battle Bag item rows.
- Enlarged GTL page buttons.

### 1.5.5

- Moved Bag pockets into one top tab bar and added separate **Bag header** and **Bag window** colour options.
- Updated battle effectiveness labels with white text, softer colours, and a new **Effectiveness text** option.
- Polished spacing and alignment in the Pokédex, Mail, Egg Incubators, and PC.

### 1.5.0

Version 1.5.0 introduced 20 new colour options (36 → 56), redesigned tab bars and progress bars, a restyled Trainer Card and Pokémon Summary, login sparkles, a themed Contest screen, and the integrated Type Chart.

## Credits

- **Better Water Levels (Fancy)** by Pancho412 — included and recoloured to match the theme; the layout is unchanged.
- Theme foundation: **PokeMMO Default Theme**.
- **Poke-Manager** support by TheMatthew562. [Poke-Manager forum thread](https://forums.pokemmo.com/index.php?/topic/174159-ryukotsukis-poke-manager/).
- [Better Water Levels forum thread](https://forums.pokemmo.com/index.php?/topic/187702-pc-mobile-better-water-levels/).

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for the full version history.
