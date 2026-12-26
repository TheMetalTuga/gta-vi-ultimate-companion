<p align="center"><img src="brand-v0911.png" width="96" alt="VI Companion icon"></p>

# GTA VI Companion

**Explore. Experience. Complete.**

[**Launch the app →**](https://themetaltuga.github.io/gta-vi-ultimate-companion/) · [Release notes](CHANGELOG.md) · [Credits](LICENSES.md)

Unofficial second-screen playthrough companion for Grand Theft Auto VI on PS5 Standard Edition, designed for iPhone and mobile browsers. One continuous journey through the story, optional experiences, world discoveries and post-story completion.

**Current release:** v0.9.23 Welcome & Home · Chapter 1 opening content revision 003 (19 released objectives). Full chapter and official 100% coverage remain in development.

<img src="preview.png" alt="Illustrative mobile Home screen showing example progress" width="300">

*Illustrative screenshot from an automated test, not a player's private progress.*

The same original peach VI emblem is used by the iPhone app icon, cold-launch splash, Welcome, header and About page. Welcome offers New Game, Continue My Game, Explore Leonida and one validated backup chooser. Home warnings follow the confirmed current chapter; the four progress metrics remain independent and playthrough-wide. The Home header is compact, search results are grouped by category, safe-house art enlarges locally, the next action previews an existing instruction and its precaution without duplication, and recent history can be cleared per playthrough. Home uses embedded original safe-house artwork for Chapter 1 (illustrative, not a game screenshot), a released-chapter progress bar, scoped global search and contextual shortcuts. The neutral artwork remains available for exploration or unreleased chapter imagery. No external photo or new network dependency. Chapter artwork is supplied with the companion; no personal screenshot is needed. A single cinematic opening (2.5 seconds on a ready cold start) uses the shared emblem; returning from the background is immediate. Reduced-motion preferences are respected automatically. See [Credits](LICENSES.md).

## Features

- Chronological walkthrough with five objective statuses and time-sensitive opportunities.
- Immersive native interactive map with floating search and controls, Map/List views, searchable category sheets and location details. Day by default, optional Night, rotation with north-reset compass, zoom-aware markers, and geographical labels from the provider, separately supplied licensed fallback labels, approximate district outlines, highway identifiers and optional rail overlays when source data validates. Roads and terrain remain in the base tiles. All map data and discovery records remain available.
- Shared objective and map progress when a verified discovery is equivalent; ordinary visits never complete a mission.
- Released chapter content updates from this repository, with version and integrity checks.
- Separate official game completion, verified requirements and optional discoveries.
- Local private progress, exportable backups, dark/light themes and spoiler-aware navigation.
- New Game, rename, delete, resume and independent PS5 Standard Edition playthroughs under More → Playthroughs. Complete library backup and restore.

- Saved locations, private notes, nearby undiscovered locations and regional discovery breakdowns. World is the only Map view; one-time spoiler consent, position, style, orientation and filters are remembered per playthrough.
- Reference images where supplied by the map provider, with an in-app zoom viewer and retry.
- Dedicated searchable Wiki: browse every populated Standard-eligible atlas category directly, with subject sections, type filters, named-area pages and discovery status. World Wiki opens from its tab after shared World consent; Field Manual remains available, with exact Map links, shared notes and bookmarks. The Field Manual and approved reference topics retain favorites, recents, subcategories, typed facts and comparisons. Full Completion Center from Home includes independent official percentage, verified requirement quotas, chapter/category breakdowns, meaningful and exclusive objectives, released collections, encounters and backlog.
- Branded local launch screen, adaptive Home, quick playthrough switching, named deadline warnings, interactive progress cards and private per-playthrough recent items.

More groups Playthroughs, inline Theme and Text size, Backup & Restore, Updates, Help, Privacy and About. One update check covers the app, walkthrough and Wiki. Backup filenames are dated; the last-export indicator records a download request, not a confirmed saved file. Saved locations remain in Map.

## Connected Exploration

Select a map pin and use Save location or Personal note. The floating Saved control filters the current eligible scope to bookmarks and notes. Tap Set in-game position, then tap the map; Nearby ranks up to 20 eligible undiscovered points from that chosen point, the map center or a selected pin, within active filters. The manual position is temporary. Journey destinations are highlighted in the World atlas without restricting the map; upstream 100% tags are not verified requirement credits. This is straight-line proximity in game map coordinates, not road routing or GPS. Map settings contains regional progress by recorded district or named area; select an area to filter. Where available, the optional place metadata enriches exact existing marker IDs or explicit provider aliases. Region totals can overlap and are not additive. World requires one-time spoiler consent per playthrough; Map has no chapter or walkthrough scope selector. Planning actions never record a discovery or advance story. Notes and bookmarks are private playthrough data included in full backups. Retired IDs remain in backup, even when absent from the current map.

## Use on iPhone

1. Open the permanent [app address](https://themetaltuga.github.io/gta-vi-ultimate-companion/) in Safari.
2. If you have existing progress, use More → Backup & Restore → Create Backup before installing or changing browsers.
3. Use Safari's Share menu → Add to Home Screen; enable Open as Web App if offered.
4. Open the new Home Screen icon. If the installed app starts with an empty workspace, restore the private JSON backup from its initial screen rather than initializing a new playthrough.

To start another game, open More → Playthroughs → New Game. This creates a separate playthrough; it does not change a PS5 save. Previous playthroughs are archived locally and can be resumed, renamed, exported or deleted. Export a complete app backup before removing browser data. v0.9 migrates older saves to one local library; do not downgrade to older builds or edit from an old tab.

No account is required. The installed web app may have separate browser storage; check your existing progress before continuing. Never upload a personal backup to this public repository.

## Updates

The permanent URL serves the published app. Released gameplay corrections and additions are checked when a playthrough opens, when the app returns to the foreground or reconnects, and periodically while open. A newer published app version presents an Update now / Later notice; no forced reload. Update now requests a fresh, version-targeted navigation and checks the running build on return. A stale response is reported rather than silently treated as success. More → Updates is a manual fallback. New story windows require explicit reveal and are published only once approved. The map uses the original provider's independent update feed. Explore Leonida opens directly into World after spoiler consent and returns there on reopening. Discovery tracking is independent of story objectives in map-only playthroughs. If the feed fails, the app retains its last validated dataset when available, offers retry and links to the original map. Failed content validation leaves saved progress and the previous catalog intact.

More → Help repeats the iPhone installation steps. The installable app shell has an experimental network-first offline fallback. Actual Safari installation and offline behavior are pending device validation. The world map requires network access for uncached assets. Private state is local and can be lost when browser data is removed: keep backups.

## Repository and development

The full repository bundle contains the deployed root files, editable `src/`, regression `tests/`, `scripts/`, and `.github/workflows/validate.yml`. The flat release bundle contains only the 17 root deployment files; use it for an easy mobile upload. Keep the existing GitHub Pages branch/root settings. The Actions workflow runs checks (including a real localhost service-worker smoke test) on pushes and pull requests but does not replace Pages publishing or gate branch-based deployment. Install the full tree once (including hidden `.github`) to enable it. No secrets or personal files required.

From the repository root, with Python 3 and Node.js 22:

```sh
python scripts/check.py --build-only
python scripts/check.py
# optional browser regression suite:
python -m pip install -r tests/requirements.txt
python -m playwright install chromium
python scripts/check.py --browser
# real localhost service-worker smoke test:
python scripts/check-pwa.py
```

`python scripts/build.py` regenerates `index.html` from the checked-in source. The validation command checks byte-for-byte build consistency, published payload integrity, and regression tests in an isolated temporary directory. If changing app code, regenerate and commit the generated app with its source. Use `CHROMIUM_PATH` to select an installed Chromium binary, if needed. No private progress, private project documents or unreleased authored data belongs in GitHub.

Large private libraries now deduplicate identical catalog snapshots inside local storage without changing exported backup schema. Existing schema-1 libraries remain readable; the compact on-device schema is created only when useful. Do not downgrade after migration. Keep a complete backup and close old tabs before upgrading. This reduces catalog duplication but is not a full IndexedDB migration or a guarantee against browser storage quotas. Worker caching uses a bounded fetch and rejects stale shell versions; the actual installed Safari lifecycle remains unverified.


`index.html` is the self-contained app. `version.json` identifies approved content updates and their digests; `content-rev003.json` contains the cumulative released Chapter 1 opening content. `guide-manifest.json` and `guide-rev001.json` retain the approved starter reference feed; `wiki-manifest.json` lists independently versioned, approved encyclopedia category packages. It is empty in this release. `manifest.webmanifest`, `sw.js` and the icons support installation and the experimental cached shell. `validate-release.cjs` performs basic local package integrity checks (`node validate-release.cjs`, Node 22+). GitHub Pages serves these files from the repository root. No paid API or backend is required.

## Research references

[Open GTA 6 Map](https://github.com/fbritoferreira/gta6) supplies both the interactive map and the consented World Wiki. Wiki reuses the same validated dataset, cache, stable IDs, notes, bookmarks and discovery evidence. The curated Field Manual and approved modular reference packages remain independent. World entries describe mapped locations, not verified story availability or official completion eligibility. No second external encyclopedia provider is used.

## Status and scope

The project aims to cover every chapter and post-story play, progressively released to protect spoilers. It does not currently contain a complete game walkthrough, exhaustive requirement catalog or verified full-game route. The active scope is PS5 Standard Edition only. Legacy unsupported game profiles remain archived and exportable; they cannot be resumed. The atlas excludes unverified or Ultimate-only entries from eligible totals. Continue My Game supports only published opening checkpoints; earlier history is unconfirmed. No console save reading or real-time character position is supported. Game and map information may change; uncertain gameplay conditions remain labeled.

Unofficial fan project, not affiliated with or endorsed by Rockstar Games or the original map developer. See [credits and attribution](LICENSES.md).

## Recovery from unreadable local records

If the initial screen reports unreadable saved progress, export private recovery records before restoring a valid complete app backup. Recovery records are raw diagnostic data, not a regular importable backup. Replacement is explicit, validated and rejected if records changed since the app opened. Do not upload these files. The iPhone-first Home, Welcome and Launch designs are refined in this release; this is not a certified stable v1.0. Installed Safari update lifecycle and broader device acceptance still require verification.


### Desktop contribution workflow
Clone the existing repository using GitHub Desktop, copy the complete release tree into the cloned folder (keep `.git`), review changes, commit and push. Root files remain the published application; `src/` is editable source, `tests/` is synthetic regression coverage, `scripts/` builds and validates, `.github/workflows/` runs validation. Keep private backups and project records outside this tree. Branch-based Pages publication is not gated by validation yet.
