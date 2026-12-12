# better-default — contributor and assistant instructions

Read README.md and existing changelog/release notes before editing. Better Default 1.8.0 is the documented PC theme and Mobile Beta; preserve its 13 presets and 75 customization options unless the owner approves changes. Use version-matched private client dumps for compatibility checks. Keep PC and mobile test results distinct. Save reusable theme compatibility research, settings decisions and QA evidence in `docs/research/`; do not publish raw client dumps or unrelated theme-editor prototypes.

Work in a separate branch for changes; owner approves merges and release decisions. Verify current repository state before work. Keep changes scoped to this project.

## Owner workstation and research continuity

- On the owner's CachyOS workstation, the permanent development HDD is mounted at `/mnt/development`. Canonical active repositories belong under `Projects/`; project assets under `Workspace/`; private ROMs, client dumps and tools under `Resources/`; historical outputs under `Archives/`; unsorted inputs under `00-Inbox/`. Existing compatibility links may point there. These are owner-local conventions, not installation requirements; discover actual paths on other systems. Verify the intended drive is mounted before writing, and do not write into its unmounted mountpoint.
- Use `~/Development-Scratch/` on the owner's NVMe for fast disposable builds, tests and temporary asset editing. Record the canonical checkout, branch, revision and any local changes before starting. Never overwrite another checkout, discard uncommitted changes, or create conflicting permanent copies. Return valuable results to the canonical project and clean only verified disposable build products; do not delete unsorted or unidentified files.
- At the start of a task, read the current project handoff, relevant research and existing agent instructions. Compare recovered research against the current branch by content, not filenames alone. Put genuinely new, publishable research, source references, decisions, limitations, and QA findings in the corresponding repository's documentation, with status (idea, experimental, approved, verified or superseded). Do not overwrite newer decisions with archived notes. Preserve conflicting or private material locally for review.
- Do not commit raw ROMs, client dumps, personal data, credentials, signing keys, private collaborator assets, generated caches or large temporary builds. Review research and permissions before publication. No unapproved implementation, version bumps, release changes, deployment or merge. Follow the repository's existing branch and testing rules.
- End substantive work with a concise handoff: changes, tests, known limitations, source references, pending decisions and locations of preserved artifacts. Keep ChatGPT, Codex and Claude aligned through the same repository documentation rather than relying on a chat session.

Owner ROM preservation rule: never delete or deduplicate any of the owner's ROM files or ROM archives, including exact duplicates, all languages, editions, revisions, clean, modified and experimental ROMs. Do not include ROM collections in automated cleanup. Keep them private.

## Standing BW2 release reminder (owner request, 12 December 2026)

**Pending until PokeMMO officially releases Black 2 / White 2 (BW2) to the live client.** At the start of future development sessions, check whether this release has occurred using official PokeMMO announcements and changelogs. An announcement, teaser or test client is not sufficient. Once confirmed live, remind Haqzo to collect these inputs before compatibility work:

- [ ] Fresh, version-matched PokeMMO client/reference-data and asset dumps from the released client.
- [ ] Fresh untouched default PC theme and default Android theme, kept separate.
- [ ] Clean legally obtained Pokémon Black and White ROMs; clean Black 2 and White 2 ROMs as applicable. Record language, revision and checksums locally.
- [ ] Official release notes and a complete inventory of every repository owned by Haqzo: https://github.com/haqzo?tab=repositories (include new repositories and document why any are unaffected).

Keep raw ROMs, dumps and private assets outside GitHub; never delete existing ROM archives. Better Default and Better Items implementation waits until the live release. Do not treat this reminder as approval to implement, merge, deploy, publish or bump versions. Once updates are approved and verified, synchronize GitHub, PokeMMO forums and PokeMMO Manager where applicable.

**This repository:** Wait until live release before changing the theme. Diff untouched PC and Android defaults separately against Better Default; preserve presets, customization and mobile behavior; test both platforms.
