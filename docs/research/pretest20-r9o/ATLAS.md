# Better Default • Theme development atlas
Research methodology; the full interactive atlas is retained privately · 20 December 2026 · Pretest 20 R9o

Open Theme-Atlas.html locally. No network or installation needed. Set the platform first. Filter by widget name, image, colour key, file or extension. Select a row and change preset to inspect possible colour values. The XML picker can choose one of several images. The atlas lists the possible dependencies, including inactive choices. It does not emulate the renderer. The search, selection, filtering and palette logic ran against a lightweight Node DOM stub. Full browser rendering remains unverified.

## How to read the comparison
The stock reference is the Dec 16 client theme archive, SHA-256 e96d472294806207c54b03ca95bd103935be43f15b4300542769430def6c430e. Both fragments matched the reassembled archive manifest. PC has 2,139 stock file/path pairs. R9o changes 789 directly, retains 1,350 direct definitions and adds 39. Mobile includes base and touch layers. Of 3,631 stock entries, 1,324 change directly and 2,307 keep their direct values. R9o adds 27. No stock file/path pair was missing.

CLIENT-DIFF compares each local ref and parameter value in declaration order. Reordering parameters can appear as a change. Same direct values can still look different through parents, fonts or images. Repeated paths use the last record for the atlas. SURFACE-INVENTORY keeps every occurrence, including four repeated paths on PC and ten on mobile. Stock repeats these as well. Inspect all occurrences before editing battle-item-usage-panel/dialoglayout or mobile gameshop-item/button.

SETTING-SURFACE-MAP.json tracks direct uses and estimates downstream matches by name. Reverse matches can overcount shared names. The atlas traces forward from direct widget bindings through images, fonts and option sets. Neither resolves all runtime parent lookups. PROGRESS-BAR-MAP includes candidates, with the old image column relative to R9m. VERIFICATION modified files are cumulative since R9m. VALIDATION records 1× and 2× checks. Three tree-control wildcard prefixes have no explicit image family in either client or build. Check these in-game before replacing them. gameshop_lang and effectivity_buttons_lang are client lookups.

## Priority paths for visual tests
|Screen|Search|What to compare|
|---|---|---|
|GTL|broker-table, broker-window, advanced-search|Header sort arrows, normal and warning prices, disabled rows, focus, filter reset, stack meter, buy confirmation. Check Light and Grey first.|
|Gift Shop|gameshop, gameshop-item|Balance and Featured should share a row clear of tabs. Scroll to the bottom. Check Reward Points does not cover Buy. Check mobile's repeated button definitions.|
|Overworld Bag|inventory-tabbedframe|Preserve pocket tabs, header and search. Check selected and unfocused states.|
|Battle Bag|battle-item-usage-panel|Inspect both layout definitions, item rows, paging, Confirm, Register and Back. Check horde and solo HUD.|
|Dex and Summary|monsterdex, monsterframe, stat-widget|Short and long names, costume subtitle, Venusaur edge, Next Form, HP states, EXP and stat mode. Compare tiny, half and full amounts.|
|Location|hud-info, hud-info-status|Observe which rows the client creates with lure, repel, donator, Safari and abilities. Confirm the shared background grows and collapses.|
|Boosts|hud-buff, buff-bar|Check Amulet Coin timing, warning, hover, expiry and simultaneous boosts separately from location status. The exact effect-to-widget dispatch requires a live client.|
|Menus|esc.xml, confirm.xml, dock.xml, trainercard|Use ESC as the reference. Vary window opacity then button opacity separately. Compare the trainer card, logout and pop-outs.|
|Tracker and chat|encounter, chatframe, tooltip|Compact and expanded tracker, links, whispers, tooltip clipping, chat scroll and overlays.|
|Storage and social|pc-frame, guild, social, trade, mail|Box labels and selection, held items, long names, unread, trade confirmation, disabled actions.|
|Other|incubator, matchmaking, event, customization, settings, logingui|Scroll limits, timers, loading, text overflow, Save and Cancel. Repeat in landscape touch and at both UI scales.|

The original annotated screenshots informed this matrix. Selected frames of the earlier testing recording covered GTL search, horde and dialogue. Twelve frames sampled at five-second intervals from the archived 1.9.0 comparison showed login and overlapping PC, Bag, GTL and Dex windows. No full audio review or R9o game capture was available. Nothing here certifies performance, text shaping, alpha blending, extension precedence or hitboxes.

## Designing the next extension
1. Compare stock and base in CLIENT-DIFF. Record target path, direct parent, parameter, stock value and platform. Check repeated paths and narrower touch overrides.
2. Start from the smallest working extension and namespace constants, images and assets. Keep parent references when changing one parameter. Use extension-local resources when the add-on should work without Better Default.
3. Inspect EXTENSION-MAP before changing a shared field. Each of the 21 desktop and 16 mobile parameter targets exists on stock and R9o. No exact cross-extension target collisions appeared. Parent and child overrides can still interact. Window Size Customizer is PC only.
4. Test stock alone, base alone, each extension on both, then the combined set and reversed order. Disable and restart to check persistence. Preserve the source snapshot and the test recording with the result.

## Running the reusable checks
Use Python 3.10+ and install lxml and Pillow. Use trusted extracted archives. CLIENT contains themes/default and themes/android. THEME contains info.xml and the extracted main theme. EXT contains individual extension archives. Use an empty folder for a base-only test.

    python tools/verify.py CLIENT THEME EXT report.json
    python tools/verify.py CLIENT THEME EXT mobile.json --mobile

The checker targets the desktop and Android Revision 12 directory conventions. It examines the first matching platform entry and the 1x and 2x include trees. A nonzero result needs review. A deliberately broken font and duplicate extension were detected in a separate test copy. For multi-variant or older themes, adjust the entry selection and include resolver. PNG checks cover numeric nonnegative xywh rectangles. Generated lookups, dynamic layout and compiled game logic require separate tests.

## Reference notes
- GitHub github.com/haqzo/better-default and github.com/haqzo/Haqzos-Theme-Extension READMEs describe scope. The Better Default README advertises 13 presets. The saved 1.9.0 release kit has 17 preset XML entries on each platform. R9o has 16 complete presets. Reconcile public counts when preparing release notes.
- PokeMMO documentation at github.com/PokeMMO/PokeMMO_Mods/blob/master/THEMES.md explains widget-level theme structure. Current client XML was used for actual paths.
- Saved Rotom OS 1.0.53 manifests use Revision 11 with three platform entries and 31 preset entries per archive. Treat its native HUD and dark variants as packaging references. BW2 declares Revision 10. Dark Theme declares two controls and no explicit theme revision. Suicune Aurora registers one desktop extension at login_extension/login_slideshow.xml. These were structural references only. No third-party theme assets are included.
- For future theme work, keep colour changes in one preset when the layout is shared. Use separate theme entries when geometry or imagery substantially diverges. Keep Flow, Frost and retro experiments out of this release.
