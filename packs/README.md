# Managing and building the packs

How to add your own planets, build the add-on and make a release. To install and play, see the [main README](../README.md).

You need [uv](https://docs.astral.sh/uv/getting-started/installation/). Run the commands on this page from the `packs/` folder:

```bash
cd packs
```

## Add, change or remove planets

### With the menu (easiest)

```bash
uv run tui.py
```

| Key | Action |
|---|---|
| `a` | Add a planet |
| `e` | Edit the selected planet |
| `d` | Delete the selected planet |
| `q` | Quit |

### With commands

```bash
uv run add_planet.py --list
uv run add_planet.py "Nibiru" --radius 20 --block purple_concrete --ring-block cyan_wool
uv run add_planet.py "Earth"  --edit --block blue_concrete
uv run add_planet.py "Nibiru" --delete
```

Add `--color c8d8ff` to choose the icon color yourself.

### Good to know

- Keep the radius between 1 and 150. The game rejects anything else.
- Don't use quotes, commas or braces `{ }` in planet names.
- Editing a planet draws a new icon, replacing the original artwork.
- Rings can be added or changed, but not removed. To remove them, delete the planet and add it again.

### See your changes

- **Docker server:** run `docker compose restart`.
- **Windows, mobile or Realm:** run `uv run build.py`, delete the old packs in Minecraft, then import the new `.mcaddon` file from the repo's top folder.

## Tests

```bash
uv run --with pytest pytest tests    # version handling
node --test tests/blocks.test.mjs    # block list (needs Node.js)
```

Nothing tests the game itself, so try changes in Minecraft too.

## Make a release

```bash
uv run version.py patch              # or: minor, major, or a number like 1.3.0
git push origin main vX.Y.Z          # the command above prints this line
```

**Pre-release:** a tag with a hyphen, such as `v1.3.0-beta.1`, is published as a pre-release. `version.py` only makes plain `X.Y.Z` tags, so run it, then rename the tag before pushing:

```bash
uv run version.py 1.3.0
git tag v1.3.0-beta.1 && git tag -d v1.3.0
git push origin main v1.3.0-beta.1
```

`version.py` raises the version, gives the packs new IDs, commits and tags. It won't run if you have uncommitted or untracked files. Pushing a tag makes GitHub build the `.mcaddon` and publish it on the Releases page.

## What's in here

| File or folder | What it does |
|---|---|
| `planet_generator/scripts/main.js` | Builds spheres and rings, shows the form, adds `/space:planet` |
| `planet_generator/scripts/blocks.js` | The blocks offered in the form's dropdown |
| `planet_generator/items/` | One file per planet item |
| `planet_generator_rp/` | Planet icons |
| `tui.py` | The menu for managing planets |
| `add_planet.py` | The command-line version, also used by the menu |
| `gen_planet_textures.py` | Redraws the original icons, Sun to Neptune |
| `build.py` | Builds the `.mcaddon` file |
| `version.py` | Makes a release |
| `main.py` | Turns on Beta APIs in a server world's `level.dat` |
| `world_*_packs.json` | Tells the Docker server's world to load the packs |

---

🤖 Generated with [Claude Code](https://claude.com/claude-code)
