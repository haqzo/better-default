# Better Default 2.0.0 · Revision 13 research

[Download the offline atlas and 34 data tables](https://raw.githubusercontent.com/haqzo/better-default/main/docs/research/revision-13/BD-R13-Research.zip) · [Test checklist](field-tests.csv) · [Palette comparison](palette.csv) · [Preset behaviour](preset-resets.csv)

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

## Follow-up checks

### Battle HUD

Only 64 of 972 setting combinations on stock PC and 128 of 972 on Better Default PC have complete selected image alias chains. The default configuration has unresolved names on both. The client may resolve every alias at startup, so these counts cannot establish a working configuration.

The five stock HP regions and the stock action background are pixel-identical in the two hosts. They are candidates for an explicit Stock style. Restoring a player's current skin requires returning control to the active theme.

[Trace the choices](battle-choices.csv) · [Configuration counts](battle-combinations.csv) · [Compare RGBA regions](battle-image-regions.csv)

### Android layout

Of 520 parameters supplied by an earlier declaration of a redeclared widget, 51 differ from the stock parameter map. Inheritance needs client confirmation. Comparing only the last direct declarations found [18 changes across selected layout keys](android-layout.csv). Check the 76-unit battle ability panels, 44-unit minimum Gift Shop add-on button height and tighter encounter header on a device. Shared Bag title offsets are overridden by the mobile frame.

### Preset switching

The archive compares all 544 ordered pairs of distinct presets across the two platforms. Switching from Better Default 2.0 to Better Default Light changes 59 visible assignments on PC and 60 on Android. Switching from Better Default Dark to Dark Mode changes 21 and 25 respectively. Set custom Location HUD opacity and battle backdrop values first, then check them after each switch and restart. The XML alone cannot establish persistence.

## Scope

This snapshot compares the [released themes](https://github.com/haqzo/better-default/releases/tag/v2.0.0), released Encounter Counter and four Revision 13 Test 1 builds with the Christmas stock archive. The History table compares original and migrated extension files. The audit checks package contents and literal XML references. Client rendering, inherited styles, simultaneous activation and settings persistence need in-game verification.

Archive SHA-256 `f97be65c8632d21c983df20762c31b31196ae124e58b20fee83d6072c8b3b53e`
