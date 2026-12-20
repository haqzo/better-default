# Better Default development archive — 2026-12-20

Stable release: 1.9.0. Active candidate: 2.0 Pretest 20 R9o. This is a development checkpoint, not a released update.

- [PC test and settings guide](pretest20-r9o/PC-TEST-GUIDE.md)
- [Mobile test and settings guide](pretest20-r9o/MOBILE-TEST-GUIDE.md)
- [Mapping and audit methodology](pretest20-r9o/ATLAS.md)
- [Static verification evidence](pretest20-r9o/VERIFICATION.json)
- [Reusable verification scripts](pretest20-r9o/tools/verify.py)
- [Separate extension project](https://github.com/haqzo/Haqzos-Theme-Extension/tree/develop)

## Candidate scope

Preserve PokeMMO's familiar layout and bring legacy windows into the newer interface style. Keep shared styling and grouped appearance controls, with optional per-surface advanced settings. Preserve native header/button geometry rather than indiscriminately adding panel bars. Light, Dark and Grey have independent palettes; Grey is monochrome, Tokyo Night has a green accent, and other presets need not share the default blue accent. Keep native-inspired HP/EXP and separate dropdowns; progress bars retain semantic independence. Flow and experimental retro/frost themes are excluded.

The recorded R9o audit has 16 complete presets and 118 referenced visible settings per platform. All 2,139 PC and 3,631 mobile stock file/path entries were retained; actual live rendering remains pending. Earlier R9o candidate comparison includes 416 opaque contrast pairs, 1,008 estimated GTL pairs, and 16,664 atlas rectangle checks across both scales. Three pre-existing wildcard reference patterns are noted in the raw evidence. The audit is not a runtime guarantee.

## Packaged test artifacts (private)

```
c47d4194693e73b51734f0fce79bd24b0f877480603ee851e546aba255b781ff  Better-Default-2.0-Pretest20-r9o-Mobile-Test-Bundle.zip
2ade98baad67afd040f09ce8810ffb7eed42f82467bcf5211046f7ae51f8eb39  Better-Default-2.0-Pretest20-r9o-PC-Test-Bundle.zip
2b4ad37d79a793ca06cc6e964f0a8148f43cbfb3da882bdace1c81f0644a4ef6  Better-Default-P20-R9o-Theme-Atlas.zip
```

Previous R9 revisions and research continuations are historical references, not latest candidates. Retain the full atlas and original test sources privately; no client or third-party assets are embedded in these public research records. Manual qualification is pending on PC and mobile.

## Detailed mappings

| Research | PC | Mobile |
|---|---|---|
| Settings → surfaces | [CSV](pretest20-r9o/PC/SETTING-SURFACE-MAP.csv) | [CSV](pretest20-r9o/Mobile/SETTING-SURFACE-MAP.csv) |
| Progress bar candidates | [CSV](pretest20-r9o/PC/PROGRESS-BAR-MAP.csv) | [CSV](pretest20-r9o/Mobile/PROGRESS-BAR-MAP.csv) |
| Complete preset values | [JSON](pretest20-r9o/PC/PRESET-PALETTES.json) | [JSON](pretest20-r9o/Mobile/PRESET-PALETTES.json) |

- [Historical mobile compatibility](2026-11-mobile-theme-compatibility.md)
- [Deferred standalone theme concepts](FUTURE-THEME-ROADMAP.md)

Full raw client comparisons and the interactive atlas are kept in the private research kit. Do not equate static mappings with an actual run of every screen.

## Branch workflow

- `main`: approved, published code, documentation and releases.
- `develop`: ongoing development, research, testing, and candidate preparation. Publicly visible; not a private branch.
- Use additional branches only for isolated work that requires them. Preserve existing historical branches.
- Never treat a development commit as a release. Record the exact candidate and verification evidence; obtain owner approval before merging or publishing.
- Preserve stable README, release versions and downloads on main. Use project-specific instructions when stricter.
- Keep raw client dumps, ROMs, personal recordings, credentials and unpublished binary candidates out of public commits. The owner retains private build archives. Record filenames, checksums and test status here.

## Test record format

| Field | Record |
|---|---|
| Candidate | Exact version / commit |
| Platform | OS, client revision, UI scale |
| Package | Filename, SHA-256 |
| Changes | Scope and relevant files |
| Static validation | Checks performed, result, limitations |
| Runtime validation | Steps, screenshots or approved evidence, pass/fail |
| Regression | Expected vs actual and affected scope |
| Publication | Pending owner approval / approved exact candidate |

Do not label unrun tests as passed.