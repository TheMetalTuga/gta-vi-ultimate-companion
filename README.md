<p align="center"><img src="icon-192.png" width="96" alt="VI Companion icon"></p>

# GTA VI Companion

**Explore. Experience. Complete.**

[**Launch the app →**](https://themetaltuga.github.io/gta-vi-ultimate-companion/) · [Release notes](CHANGELOG.md) · [Credits](LICENSES.md)

Unofficial second-screen playthrough companion for Grand Theft Auto VI on PS5 Standard Edition, designed for iPhone and mobile browsers. One continuous journey through the story, optional experiences, world discoveries and post-story completion.

**Current release:** v0.9.4 Connected Exploration · Chapter 1 opening content revision 003 (19 released objectives). Full chapter and official 100% coverage remain in development.

<img src="preview.png" alt="Illustrative mobile Home screen showing example progress" width="300">

*Illustrative screenshot from an automated test, not a player's private progress.*

## Features

- Chronological walkthrough with five objective statuses and time-sensitive opportunities.
- Native interactive World Map, live upstream data, day/night display, category filters and discovery counters.
- Shared objective and map progress when a verified discovery is equivalent; ordinary visits never complete a mission.
- Released chapter content updates from this repository, with version and integrity checks.
- Separate official game completion, verified requirements and optional discoveries.
- Local private progress, exportable backups, dark/light themes and spoiler-aware navigation.
- New Game, rename, delete, resume and independent PS5 Standard Edition playthroughs under More → Playthroughs. Complete library backup and restore.

- Saved locations, private notes, nearby undiscovered locations and regional discovery breakdowns. Map scope, view and filters are remembered per playthrough.
- Reference images where supplied by the map provider, with an in-app zoom viewer and retry.
- Searchable Game Guide, contextual Journey links, independently versioned approved reference updates and compact More pages.

## Connected Exploration

Select a map pin and use Save location or Personal note. More → Saved locations and the map toolbar filter the current eligible scope to saved locations and notes. Nearby discoveries ranks up to 20 undiscovered eligible points from the current map center or a selected pin, within active filters. This is straight-line proximity in game map coordinates, not road routing or GPS. Regional progress in World shows eligible found/total by district; select a district to filter. World requires spoiler consent. Planning actions never record a discovery or advance story. Notes and bookmarks are private playthrough data included in full backups. Retired IDs remain in backup, even when absent from the current map.

## Use on iPhone

1. Open the permanent [app address](https://themetaltuga.github.io/gta-vi-ultimate-companion/) in Safari.
2. If you have existing progress, use More → Backup & Restore → Export complete app backup before installing or changing browsers.
3. Use Safari's Share menu → Add to Home Screen; enable Open as Web App if offered.
4. Open the new Home Screen icon. If the installed app starts with an empty workspace, restore the private JSON backup from its initial screen rather than initializing a new playthrough.

To start another game, open More → Playthroughs → New Game. This resets only companion progress; it does not change a PS5 save. Previous playthroughs are archived locally and can be resumed, renamed, exported or deleted. Export a complete app backup before removing browser data. v0.9 migrates older saves to one local library; do not downgrade to older builds or edit from an old tab.

No account is required. The installed web app may have separate browser storage; check your existing progress before continuing. Never upload a personal backup to this public repository.

## Updates

The permanent URL serves the published app. Released gameplay corrections and additions are checked when a playthrough opens, when the app returns to the foreground or reconnects, and periodically while open. A newer published app version presents an Update now / Later notice; no forced reload. Update now requests a fresh, version-targeted navigation and checks the running build on return. A stale response is reported rather than silently treated as success. More → Updates is a manual fallback. New story windows require explicit reveal and are published only once approved. The map uses the original provider's independent update feed. Explore World Map opens directly into World after spoiler consent and returns there on reopening. Discovery tracking is independent of story objectives in map-only playthroughs. If the feed fails, the app retains its last validated dataset when available, offers retry and links to the original map. Failed content validation leaves saved progress and the previous catalog intact.

More → Install App repeats the iPhone installation steps. The installable app shell has an experimental network-first offline fallback. Actual Safari installation and offline behavior are pending device validation. The world map requires network access for uncached assets. Private state is local and can be lost when browser data is removed: keep backups.

## Repository

`index.html` is the self-contained app. `version.json` identifies approved content updates and their digests; `content-rev003.json` contains the cumulative released Chapter 1 opening content. `guide-manifest.json` and `guide-rev001.json` deliver approved reference updates separately from story content. `manifest.webmanifest`, `sw.js` and the icons support installation and the experimental cached shell. `validate-release.cjs` performs basic local package integrity checks (`node validate-release.cjs`, Node 22+). GitHub Pages serves these files from the repository root. No paid API or backend is required.

## Research references

[Open GTA 6 Map](https://github.com/fbritoferreira/gta6) supplies the dynamic map. [GTA 6 HQ](https://github.com/xpbeats00-sudo/gta6-hq) is an additional research reference; no wiki data or artwork is copied. A curated Game Guide is available with six spoiler-safe starter topics, sourced independently; its approved reference entries are updated through this repository. The upstream wiki remains a research reference, not a bulk live import.

## Status and scope

The project aims to cover every chapter and post-story play, progressively released to protect spoilers. It does not currently contain a complete game walkthrough, exhaustive requirement catalog or verified full-game route. The active scope is PS5 Standard Edition only. Legacy unsupported game profiles remain archived and exportable; they cannot be resumed. The atlas excludes unverified or Ultimate-only entries from eligible totals. Continue Existing Game supports only published opening checkpoints; earlier history is unconfirmed. No console save reading or real-time character position is supported. Game and map information may change; uncertain gameplay conditions remain labeled.

Unofficial fan project, not affiliated with or endorsed by Rockstar Games or the original map developer. See [credits and attribution](LICENSES.md).
