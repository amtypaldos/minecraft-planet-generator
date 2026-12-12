# AGENTS.md

Guidance for AI agents working in this repo.

## What this is

A Minecraft Bedrock add-on ("Planet Generator"). Each planet is an item; using it opens a block-picker form and generates a hollow sphere (plus rings, if configured) in front of the player. Operators can also run `/space:planet <radius> <block>`. It ships two ways: as a `.mcaddon` for local play, and onto a Bedrock Dedicated Server (Docker Compose or an existing install).

## Layout

| Path | Role |
|------|------|
| `packs/planet_generator/` | Behavior pack: `manifest.json`, `scripts/main.js`, `items/space_*.json` |
| `packs/planet_generator_rp/` | Resource pack: icons and `textures/item_texture.json` |
| `packs/world_{behavior,resource}_packs.json` | Pack registration, mounted read-only into the Docker world |
| `packs/add_planet.py` | Planet CRUD: CLI and the library the TUI imports |
| `packs/tui.py` | Textual TUI over `add_planet.py` |
| `packs/gen_planet_textures.py` | Hand-tuned icons, Sun to Neptune only |
| `packs/main.py` | Sets the Beta APIs experiment in a world's `level.dat` (writes a backup first) |
| `packs/build.py` | Builds `planet-generator-X.Y.Z.mcaddon` in the repo root |
| `packs/version.py` | Release: bump version, rotate UUIDs, commit, tag |
| `install.sh`, `docker-compose.yaml` | Server install |
| `.github/workflows/release.yml` | On a `v*` tag: build and attach the `.mcaddon` to a GitHub release |

`data/` (server state and worlds) and `*.mcaddon` are gitignored.

## Commands

Python is managed with `uv` (3.10+). Run scripts **from `packs/`**, where `pyproject.toml` lives.

```bash
cd packs
uv sync
uv run add_planet.py --list
uv run add_planet.py "Name" --radius 5 --block white_wool [--ring-block B] [--color hex] [--id slug]
uv run add_planet.py "Name" --edit --block blue_concrete
uv run add_planet.py "Name" --delete
uv run tui.py
uv run build.py
docker compose restart          # apply pack changes (works from packs/ or root)
```

There are no tests, linter or type checker. To verify a change, build or restart the server and try it in game; `docker logs bedrock-planets` shows script errors.

## How a planet is stored

One planet lives in four places, which must stay in step:

1. `PLANETS` in `scripts/main.js`
2. `items/space_<slug>.json`
3. `texture_data.space_<slug>` in `item_texture.json`
4. `textures/items/space_<slug>.png` (32x32 RGBA)

Use `add_planet.py` rather than editing these by hand. It also bumps the resource pack version and `world_resource_packs.json`.

`add_planet.py` parses and rewrites `main.js` with regexes. Keep each `PLANETS` entry on **one line**, single-quoted, inside `const PLANETS = { ... \n};`. Names are not escaped: avoid `'`, `"`, `,`, `{` and `}`.

## Script API

- `@minecraft/server` 2.6.0 and `@minecraft/server-ui` 2.0.0, pinned in the behavior pack manifest.
- The **Beta APIs** experiment must be on. On mobile it can only be set at world creation.
- Register commands in `system.beforeEvents.startup`; handle item use in `world.afterEvents.itemUse`.
- Generation runs through `system.runJob()` generators. Keep large block loops yielding.
- Shell thickness is 2; maximum radius is 150, enforced in `main.js` and the TUI but not the CLI.

## Releases

`uv run version.py patch|minor|major|X.Y.Z`, then `git push origin main vX.Y.Z`.

- It commits and tags by itself. Do not run it unless asked to release.
- It refuses to run if anything but the manifests and world JSON files shows in `git status`, untracked files included.
- Header UUIDs rotate on every release so mobile accepts the update. Do not hardcode them elsewhere. Module UUIDs stay fixed.

## Known issues

Found by reading the code (the first was also reproduced). Remove entries as they are fixed.

- `install.sh` runs `uv run packs/main.py` from the root, where `nbtlib` is not resolved, so the Beta APIs step fails. In Docker mode the script exits with the server stopped. The restore steps in `README.md` have the same command.
- `install.sh` says it reads `.env`, but only Docker Compose does. Export `LEVEL_NAME` when running the script.
- The behavior pack's dependency on the resource pack stays at version `[1, 0, 0]`; neither `version.py` nor `add_planet.py` updates it.
- `--edit` (CLI or TUI) always regenerates the icon with the generic renderer, replacing a hand-tuned one even for a radius-only change.
- Clearing "Ring block" in the TUI edit form keeps the old rings; there is no way to remove them.
- Re-running `install.sh --server-dir` after a release leaves the old UUID entries in the world pack lists.
- The READMEs say there are ten planets; there are 16.

---

🤖 Generated with [Claude Code](https://claude.com/claude-code)
