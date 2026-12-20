# Better Default 2.0 • Pretest 20 R9o • PC

Extract the outer ZIP. Disable the previous pretest and import only **Better-Default-2.0-Pretest20-r9o-PC.mod** for the first pass. Restart. Record any custom values before reselecting Better Default, as a preset resets overrides. Test the unchanged optional extensions separately.

## R9o changes since R9n
- Restored shared mobile font bindings. GTL prices, warning values and headers now use preset-aware text. See the separate audit kit for the widget and extension comparisons.

## Earlier R9n changes since R9m
- Better Default opens with both HP and EXP set to Default. The targets are green #5CCB6B, yellow #F0C440, red #E8584E and blue #79A8FF. Use palette colours enables advanced tints. High visibility remains a separate choice for each bar.
- Base stats now use independent green, red, orange, violet, yellow and blue fills in HP through Speed order. The total follows title ink. Try the single accent override as well. Grey uses neutral steps and Light uses darker fills.
- Pokédex completion follows title, caught, original trainer, Alpha, shiny and costume colours. Mobile now shares those roles and its red Summary HP state references red. Contest colours follow PC order on both platforms.
- GTL purchase, login, event, matchmaking, incubator and countdown meters have dedicated progress colours. The thin stack indicator retains its size. Mobile GTL keeps its five graded indicators. Simplified redundant single-layer track definitions. No new window geometry or artwork.

## In-game review
Use the modern ESC menu as the reference for padding, focus, selection and readability. Screenshots and selected older recording frames informed these checks. All are pending in this build.

|Surface|Check|
|---|---|
|Battle and party|Compare high, injured and critical HP, EXP gain, horde and solo. Change only HP then only EXP. Check Summary, stats, Dex totals and GTL stay independent.|
|GTL|Search, Advanced Search, Clear, Refresh, sort, filter pills, long rows, paging, stack quantities, buy preview and cancel. Check hover, focus and disabled states.|
|Gift Shop|Balance and Featured should align below tabs. Scroll to the last card and ensure Get More Reward Points clears Buy.|
|Bag and battle Bag|Keep pocket tabs and search aligned. Check arrows, selected item, Confirm, Register and Back.|
|Pokédex and Summary|Check one and two-line form labels, Venusaur edges, Play Cry, optional Next Form and Toggle Shiny. Compare minimum and full stat bars.|
|Opacity|Compare Bag, Matchmaking, ESC, logout, toolbar pop-outs and Trainer Card at two window opacities. Then change only buttons.|
|Location and buffs|Add and expire Repel, lure, donator, Safari, ability and Amulet Coin effects where available. Check height, text clipping and empty space.|
|HUD and dialogue|Check tracker expanded and compact, hotbar, party, chat, tooltips, dialogue choices and confirmation buttons over light and dark scenes.|
|Other windows|Check PC storage, Mail, Team, Friends, PvP, breeding, incubators, Mart, customization, login and settings Save/Cancel.|
|Presets|Compare Grey, Light, Dark and Tokyo Night. Check restart persistence, UI scaling and landscape touch controls on mobile.|

## Reading the maps
SURFACE-INVENTORY.csv records widget definitions in reachable files, including inherited references. PROGRESS-BAR-MAP.csv is a broad candidate filter. The last column shows prior direct images when changed. Changes inside shared aliases can affect rows with blank last columns. SETTING-SURFACE-MAP.json gives direct references and estimated downstream use by name. Shared names can overcount and runtime overrides can differ. PRESET-AUDIT.json covers selected opaque pairs only. VERIFICATION.json lists modified files and package checks. R9e notes are historical.

## Settings in display order

### APPEARANCE

|Control|Classic|Light|Dark|Grey|
|---|---|---|---|---|
|Window opacity|Windows 100%|Windows 100%|Windows 100%|Windows 100%|
|Button opacity|Buttons 100%|Buttons 100%|Buttons 100%|Buttons 100%|
|Accent colour|#7aa2f7|#505050|#909090|#D0D0D0|
|Window colour|#171a26|#E9E9E9|#181818|#343434|
|Panel colour|#1f2334|#F3F3F3|#222222|#414141|
|Primary button colour|#3c4a6c|#C2C2C2|#363636|#575757|
|Secondary button colour|#282c3d|#D2D2D2|#292929|#484848|
|Window border|No window border|No window border|No window border|No window border|

### TEXT & CONTROLS

|Control|Classic|Light|Dark|Grey|
|---|---|---|---|---|
|Primary text colour|#f3f1ea|#262626|#F0F0F0|#F5F5F5|
|Secondary text colour|#9a9eb2|#555555|#B0B0B0|#D0D0D0|
|Window title colour|#ffffff|#262626|#F0F0F0|#F5F5F5|
|Selected tab style|Soft accent fill|Soft accent fill|Soft accent fill|Soft accent fill|

### MENUS & HUD

|Control|Classic|Light|Dark|Grey|
|---|---|---|---|---|
|Main menu colour|#171a26|#E9E9E9|#181818|#3C3C3C|
|HUD background colour|#131621|#E1E1E1|#1B1B1B|#303030|
|HUD text colour|#ffffff|#262626|#F0F0F0|#F5F5F5|
|Boost & timer style|bd6.buff.follow|bd6.buff.follow|bd6.buff.follow|bd6.buff.follow|
|Boost & timer colour|#131621|#E1E1E1|#1B1B1B|#303030|
|Chat background colour|#131621|#E1E1E1|#1B1B1B|#303030|

### POKÉMON & BATTLE

|Control|Classic|Light|Dark|Grey|
|---|---|---|---|---|
|HP bar colours|Default|Use palette colours|Use palette colours|Use palette colours|
|EXP bar colours|Default|Use palette colours|Use palette colours|Use palette colours|
|Battle backdrop|No backdrop|No backdrop|No backdrop|No backdrop|
|Pokédex stat colours|Stat colours|Stat colours|Stat colours|Stat colours|
|Move card pattern|Move texture - Dots|Move texture - Dots|Move texture - Dots|Move texture - Dots|
|Pokémon summary colour|#171a26|#E9E9E9|#181818|#3C3C3C|

### TRAINER & ENCOUNTER TRACKER

|Control|Classic|Light|Dark|Grey|
|---|---|---|---|---|
|Trainer Card style|Trainer - Rounded gallery|Trainer - Rounded gallery|Trainer - Rounded gallery|Trainer - Rounded gallery|
|Trainer Card colour|#171a26|#E9E9E9|#181818|#3C3C3C|
|Type chart display|Show when hovering your name|Show when hovering your name|Show when hovering your name|Show when hovering your name|
|Encounter tracker style|Plain panel|Plain panel|Plain panel|Plain panel|
|Tracker background colour|#131621|#E1E1E1|#1B1B1B|#303030|
|Tracker number colour|#ffffff|#262626|#F0F0F0|#F5F5F5|

### LOGIN

|Control|Classic|Light|Dark|Grey|
|---|---|---|---|---|
|Login background colour|#151826|#E9E9E9|#181818|#3C3C3C|

### ===== ADVANCED SETTINGS ===== / WINDOWS

|Control|Classic|Light|Dark|Grey|
|---|---|---|---|---|
|Settings background|Settings - Aurora|Settings - Aurora|Settings - Aurora|Settings - Aurora|
|Pokédex background|Pokedex - Aurora|Pokedex - Aurora|Pokedex - Aurora|Pokedex - Aurora|
|GTL background|GTL - Aurora|GTL - Aurora|GTL - Aurora|GTL - Aurora|
|PC storage background|PC storage - Aurora|PC storage - Aurora|PC storage - Aurora|PC storage - Aurora|
|Friends, Team and Mail background|Community - Aurora|Community - Aurora|Community - Aurora|Community - Aurora|
|Gift Shop background|Gift Shop - Aurora|Gift Shop - Aurora|Gift Shop - Aurora|Gift Shop - Aurora|
|PvP background|PvP - Aurora|PvP - Aurora|PvP - Aurora|PvP - Aurora|
|Bag background colour|#171a26|#E9E9E9|#181818|#3C3C3C|
|Window border colour|#7aa2f7|#606060|#909090|#B6B6B6|
|Settings custom colour|#171a26|#E9E9E9|#181818|#3C3C3C|
|Pokédex custom colour|#171a26|#E9E9E9|#181818|#3C3C3C|
|GTL custom colour|#171a26|#E9E9E9|#181818|#3C3C3C|
|PC storage custom colour|#171a26|#E9E9E9|#181818|#3C3C3C|
|Friends, Team and Mail custom colour|#171a26|#E9E9E9|#181818|#3C3C3C|
|Gift Shop custom colour|#171a26|#E9E9E9|#181818|#3C3C3C|
|PvP custom colour|#171a26|#E9E9E9|#181818|#3C3C3C|

### MENUS & DIALOGS

|Control|Classic|Light|Dark|Grey|
|---|---|---|---|---|
|Context menu and popup background colour|#1a1d2a|#F5F5F5|#202020|#383838|

### BUTTONS & CONTROLS

|Control|Classic|Light|Dark|Grey|
|---|---|---|---|---|
|Dropdown button border style|Dropdown - Borderless|Dropdown - Borderless|Dropdown - Borderless|Dropdown - Borderless|
|Dropdown list border style|Dropdown popup - Borderless|Dropdown popup - Borderless|Dropdown popup - Borderless|Dropdown popup - Borderless|
|Control border strength|Edges normal|Edges normal|Edges normal|Edges normal|
|Keyboard focus ring strength|Ring normal|Ring normal|Ring normal|Ring normal|
|Selected control highlight strength|Highlight normal|Highlight normal|Highlight normal|Highlight normal|
|Control border colour|#ffffff|#333333|#ffffff|#FFFFFF|
|Keyboard focus ring colour|#7aa2f7|#525252|#909090|#BDBDBD|
|Selected tab background colour|#282c3d|#D2D2D2|#292929|#505050|
|Bag pocket and segmented tab base colour|#0b0c13|#FAFAFA|#151515|#292929|
|Text and search field background colour|#0b0c13|#FAFAFA|#151515|#292929|
|Scrollbar colour|#5c6073|#757575|#707070|#858585|
|Close button colour|#f25c54|#AD2A32|#f25c54|#7B7B7B|

### TEXT & TOOLTIPS

|Control|Classic|Light|Dark|Grey|
|---|---|---|---|---|
|Tooltip border visibility|Tooltip border on|Tooltip border on|Tooltip border on|Tooltip border on|
|HUD tooltip style (including boost details)|Tooltip - Classic|Tooltip - Classic|Tooltip - Classic|Tooltip - Classic|
|Link text colour|#9bb9f9|#405673|#C4C4C4|#D8D8D8|
|Text on solid accent fills|#171717|#FFFFFF|#171717|#171717|
|HUD tooltip background colour|#1a1d2a|#F5F5F5|#202020|#383838|
|Tooltip outline colour|#7aa2f7|#525252|#909090|#B6B6B6|
|General tooltip and chat bubble background colour|#1d212f|#EFEFEF|#242424|#424242|
|Tooltip and chat bubble text colour|#f3f1ea|#262626|#F0F0F0|#F5F5F5|

### OVERWORLD & HUD

|Control|Classic|Light|Dark|Grey|
|---|---|---|---|---|
|Party slot hover highlight style|Party Slot - Ring|Party Slot - Ring|Party Slot - Ring|Party Slot - Ring|
|Active hotbar item highlight style|Hotbar active - Ring|Hotbar active - Ring|Hotbar active - Ring|Hotbar active - Ring|
|Hotbar item hover highlight style|Hotbar Slot - Ring|Hotbar Slot - Ring|Hotbar Slot - Ring|Hotbar Slot - Ring|
|Party slot background colour|#1f2334|#F3F3F3|#222222|#484848|
|Item hotbar slot background colour|#1f2334|#F3F3F3|#222222|#484848|
|Party pop-out background colour|#1f2334|#F3F3F3|#222222|#484848|
|HUD tile background colour|#1f2334|#F3F3F3|#222222|#484848|
|Location and world outline text colour|#FFFFFF|#FFFFFF|#FFFFFF|#FFFFFF|
|Incubator tile background colour|#0b0c13|#FAFAFA|#151515|#292929|
|Overworld friend name colour|#58FF64|#216C36|#58FF64|#D0D0D0|
|Overworld team name colour|#00FFFF|#006B73|#00FFFF|#C9C9C9|

### BOOSTS & TIMERS

|Control|Classic|Light|Dark|Grey|
|---|---|---|---|---|
|Timer panel opacity|BD19 Header 100|BD19 Header 100|BD19 Header 100|BD19 Header 100|
|Boost count and time text|#ffffff|#262626|#F0F0F0|#F5F5F5|
|Expiring timer and clock colour|#ffb454|#925100|#ffb454|#BDBDBD|

### CHAT & DIALOGUE

|Control|Classic|Light|Dark|Grey|
|---|---|---|---|---|
|Overworld chat bubble opacity|Near opaque (95%)|Near opaque (95%)|Near opaque (95%)|Near opaque (95%)|
|NPC dialogue background colour|#1d212f|#EFEFEF|#242424|#424242|
|NPC dialogue text colour|#f3f1ea|#262626|#F0F0F0|#F5F5F5|

### POKÉMON SUMMARY

|Control|Classic|Light|Dark|Grey|
|---|---|---|---|---|
|Pokédex caught indicator colour|#79A8FF|#246F9C|#7dcfff|#C1C1C1|
|Pokédex original trainer indicator colour|#5ccb6b|#28713B|#5ccb6b|#ACACAC|
|Pokédex Alpha indicator colour|#e8584e|#A82C35|#e8584e|#767676|
|Pokédex shiny indicator colour|#f2c14e|#8C6400|#f2c14e|#C3C3C3|
|Pokédex costume indicator colour|#ff9e64|#A24F15|#ff9e64|#AEAEAE|
|Summary name and header background colour|#1f2334|#F3F3F3|#222222|#484848|
|Summary Pokémon portrait background colour|#10121b|#FAFAFA|#151515|#292929|
|Summary held item bar background colour|#10121b|#FAFAFA|#151515|#292929|

### TRAINER CARD

|Control|Classic|Light|Dark|Grey|
|---|---|---|---|---|
|Trainer Card logo accent colour|#7aa2f7|#565656|#909090|#B6B6B6|
|Custom gym badge gallery colour|#3f507a|#BEBEBE|#505050|#636363|

### ENCOUNTER COUNTER

|Control|Classic|Light|Dark|Grey|
|---|---|---|---|---|
|Encounter counter background opacity|Counter fill 100%|Counter fill 100%|Counter fill 100%|Counter fill 100%|
|Encounter counter accent colour|#7aa2f7|#505050|#909090|#B6B6B6|
|Encounter counter menu background colour|#191c2a|#F5F5F5|#202020|#383838|
|Encounter counter label text colour|#9a9eb2|#555555|#B0B0B0|#D0D0D0|

### BATTLE & STATUS

|Control|Classic|Light|Dark|Grey|
|---|---|---|---|---|
|Battle narration text colour|#ffffff|#FFFFFF|#F0F0F0|#F5F5F5|
|Battle action selection highlight colour|#7aa2f7|#626262|#909090|#B6B6B6|
|Battle panels and HP backgrounds|#1f2334|#F3F3F3|#222222|#484848|
|Super effective move indicator colour|#367c39|#C3E0C8|#367c39|#686868|
|Not very effective move indicator colour|#be443c|#F0C3C3|#be443c|#5D5D5D|
|No effect move indicator colour|#454b60|#D7D7D7|#454545|#5B5B5B|
|Move effectiveness label text colour|#f3f1ea|#262626|#F0F0F0|#F5F5F5|
|Positive battle stat change colour|#4E925E|#B5D9BD|#4E925E|#808080|
|Negative battle stat change colour|#B35C52|#E3B7B1|#B35C52|#6E6E6E|
|Healthy HP colour|#5ccb6b|#276A36|#5ccb6b|#E0E0E0|
|Low HP colour|#f0c440|#805700|#f0c440|#A0A0A0|
|Critical HP colour|#e8584e|#A02A35|#e8584e|#727272|
|EXP bar & ability colour|#79a8ff|#355EAA|#79a8ff|#BEBEBE|
|Empty bar colour|#000000|#D9D9D9|#000000|#181818|
|Happiness progress bar colour|#b18cf0|#7644A0|#b18cf0|#9B9B9B|
|Berry watering progress bar colour|#4aa8ff|#276CA3|#4aa8ff|#9A9A9A|
|Positive status and Safari icon colour|#56d245|#276F38|#56d245|#ADADAD|
|Negative status indicator colour|#fc6a78|#A52636|#fc6a78|#8A8A8A|

### LOGIN

|Control|Classic|Light|Dark|Grey|
|---|---|---|---|---|
|Login panel background colour|#131621|#E1E1E1|#1B1B1B|#303030|
