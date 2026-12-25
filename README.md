<p align="center"><img src="icon-192.png" width="96" alt="VI Ultimate icon"></p>

# GTA VI Ultimate

**Explore. Experience. Complete.**

[**Launch the app →**](https://themetaltuga.github.io/gta-vi-ultimate-companion/) · [Release notes](CHANGELOG.md) · [Credits](LICENSES.md)

Unofficial second-screen playthrough companion for Grand Theft Auto VI on PS5, designed for iPhone and mobile browsers. One continuous journey through the story, optional experiences, world discoveries and post-story completion.

**Current release:** v0.8.1 preview · Chapter 1 opening content revision 003 (19 released objectives). Full chapter and official 100% coverage remain in development.

<img src="preview.png" alt="Illustrative mobile Home screen showing example progress" width="300">

*Illustrative screenshot from an automated test, not a player's private progress.*

## Features

- Chronological walkthrough with five objective statuses and time-sensitive opportunities.
- Native interactive World Map, live upstream data, day/night display, category filters and discovery counters.
- Shared objective and map progress when a verified discovery is equivalent; ordinary visits never complete a mission.
- Released chapter content updates from this repository, with version and integrity checks.
- Separate official game completion, verified requirements and optional discoveries.
- Local private progress, exportable backups, dark/light themes and spoiler-aware navigation.
- New Game under More → Playthroughs, with local archiving and explicit restoration of previous playthroughs.

## Use on iPhone

1. Open the permanent [app address](https://themetaltuga.github.io/gta-vi-ultimate-companion/) in Safari.
2. If you have existing progress, use More → Playthrough backups → Download full playthrough backup before installing or changing browsers.
3. Use Safari's Share menu → Add to Home Screen; enable Open as Web App if offered.
4. Open the new Home Screen icon. If the installed app starts with an empty workspace, restore the private JSON backup from its initial screen rather than initializing a new playthrough.

To start another game, open More → Playthroughs → New Game. This resets only companion progress; it does not change a PS5 save. Previous playthroughs are archived locally and can be resumed or downloaded separately. Export each important archive before removing browser data.

No account is required. The installed web app may have separate browser storage; check your existing progress before continuing. Never upload a personal backup to this public repository.

## Updates

The permanent URL serves the published app. Released gameplay corrections and additions are checked when the playthrough opens; More → Content updates also provides a manual check. New story windows require explicit reveal and are published only once approved. The map uses the original provider's independent update feed. Failed content validation leaves saved progress and the previous catalog intact.

The installable app shell has an experimental network-first offline fallback. Actual Safari installation and offline behavior are pending device validation. The world map requires network access for uncached assets. Private state is local and can be lost when browser data is removed: keep backups.

## Repository

`index.html` is the self-contained app. `version.json` identifies approved content updates and their digests; `content-rev003.json` contains the cumulative released Chapter 1 opening content. `manifest.webmanifest`, `sw.js` and the icons support installation and the experimental cached shell. `validate-release.cjs` performs basic local package integrity checks (`node validate-release.cjs`, Node 22+). GitHub Pages serves these files from the repository root. No paid API or backend is required.

## Status and scope

The project aims to cover every chapter and post-story play, progressively released to protect spoilers. It does not currently contain a complete game walkthrough, exhaustive requirement catalog or verified full-game route. No PS5 save reading or real-time character position is supported. Game and map information may change; uncertain gameplay conditions remain labeled.

Unofficial fan project, not affiliated with or endorsed by Rockstar Games or the original map developer. See [credits and attribution](LICENSES.md).
