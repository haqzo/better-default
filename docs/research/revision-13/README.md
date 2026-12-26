# Better Default 2.0.0 · Revision 13 research

[Download the offline atlas and 28 data tables](https://raw.githubusercontent.com/haqzo/better-default/main/docs/research/revision-13/BD-R13-Research.zip) · [Test checklist](field-tests.csv) · [Palette comparison](palette.csv) · [Preset behaviour](preset-resets.csv)

Extract the ZIP and open **BD-R13-Atlas.html** in a browser. The search runs locally. The archive includes the audit script, template, CSV files and reproduction notes. It contains no installable mods.

## What changed from the Christmas stock themes?

| Interface | Stock widget paths | Release paths | Modified | Added | Missing | Visible settings |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| PC | 2,152 | 2,200 | 1,123 | 48 | 0 | 100 |
| Android | 2,772 | 2,772 | 1,125 | 0 | 0 | 71 |

A path counts as modified if its XML subtree changes, including changes to child widgets. Shared controls and matchmaking account for many changes on both platforms.

- All 17 preset pairs match on seven core colours. Across all presets, 39 visible PC controls and 11 Android controls have a fixed default assignment. To check whether manual settings survive a preset switch, try Location HUD opacity first. Its default is 85% on PC and 62% on Android.
- The 20 scale-specific PC bar identifiers per density match after normalizing the scale marker. No opposite-scale references were detected. Android controls retain nine identifiers at all three packaged densities.
- All 72 localized image files in the two releases fit the checked rectangles for their own theme directories. Shared and mobile effectiveness sheets use different coordinate scales. Locale fallback still needs a client check.

## Independent extensions

| Extension | Status | What to verify |
| --- | --- | --- |
| [Encounter Counter Artwork](https://github.com/haqzo/Haqzos-Theme-Extension/releases/tag/encounter-counter-v1.0.0) | Released for PC | Initial tests on both PC themes succeeded. Check the 21 compact and 31 expanded choices, including reduced motion. |
| Transparent Battle HUD | Unreleased · hold | Five original HP aliases target setting names without matching image definitions. Stock PC also lacks the matched fade. Verify in isolation before combining. |
| Window Size Customizer | Unreleased | Check Bag, Pokédex list, matchmaking and PvP statistics at the smallest supported window size. |
| Login Backgrounds | Unreleased | Check the 71 artwork options for clipping on narrow screens and persistence of custom tints. |
| Location HUD | Unreleased | Test all four styles with long place names, status effects and palette changes. |

The scan checked all 31 nonempty combinations against stock and Better Default on both platforms. No extensions directly wrote the same widget parameter. The 16 combinations containing Battle HUD on each PC host inherit its dependency risk. All five manifests target PC. Android rows are for port research only.

## Scope

This snapshot compares the [released themes](https://github.com/haqzo/better-default/releases/tag/v2.0.0), released Encounter Counter and four Revision 13 Test 1 builds with the Christmas stock archive. The History table compares original and migrated extension files. The audit checks package contents and literal XML references. Client rendering, inherited styles, simultaneous activation and settings persistence need in-game verification.

Archive SHA-256 `b2dd253f717239c175bc95d61c82345101677e5bbff763d13d6fe30c6be6dcc6`
