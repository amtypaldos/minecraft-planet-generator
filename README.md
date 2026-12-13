# Planet Generator

A Minecraft Bedrock add-on that builds hollow planets for you. Hold a planet item, use it, pick a block, and a giant sphere appears in front of you.

It comes with 16 planets: the Sun, the eight planets, and seven dwarf planets and other small worlds. You can add your own.

## Which setup do I need?

| You want to play on... | Follow |
|---|---|
| A Windows PC, phone or tablet | [Play on Windows or mobile](#play-on-windows-or-mobile) |
| A Nintendo Switch | [Play on Nintendo Switch](#play-on-nintendo-switch) |
| Your own Bedrock server | [Run your own server](#run-your-own-server) |

## Play on Windows or mobile

1. Download the `.mcaddon` file from the [Releases page](../../releases).
2. Open it with Minecraft:
   - **Windows:** double-click the file.
   - **Phone or tablet:** tap the file and choose **Open with Minecraft**.
3. In Minecraft, choose **Create New World** and set it to **Creative**.
4. Under **Experiments**, turn on **Beta APIs**. You can't add this later on mobile, so do it now.
5. Activate **Planet Generator** under both **Resource Packs** and **Behavior Packs**.
6. Create the world.

**Updating?** Delete the old Planet Generator packs in Minecraft's storage settings before you import the new file.

## Play on Nintendo Switch

> **Pre-release, not tested yet.** Switch support is in [1.3.0-beta.1](https://github.com/amtypaldos/minecraft-planet-generator/releases/tag/v1.3.0-beta.1). These steps are based on Minecraft's documentation and haven't been tried on a Switch.

A Switch can't open `.mcaddon` files. Instead, you set up the world on another device, put it on a Realm, and join from the Switch.

**You need:** a Windows PC, phone or tablet; a Minecraft Realm; and, for each Switch player, a Microsoft account and Nintendo Switch Online.

**Realm owner, on the PC or phone:**

1. Download `planet-generator-1.3.0.mcaddon` from [the 1.3.0-beta.1 pre-release](https://github.com/amtypaldos/minecraft-planet-generator/releases/tag/v1.3.0-beta.1), then follow steps 2–3 and 5–6 of [Play on Windows or mobile](#play-on-windows-or-mobile). Leave **Beta APIs off**, because Realms don't support experimental features.
2. In the new world, try one planet to check it works.
3. **Download a backup of your Realm's current world.** The next step replaces it.
4. In the Realm settings, replace the Realm world with your new world.
5. Invite the Switch players.

**Switch players:** join the Realm and accept the resource pack when asked.

## How to play

**Get a planet.** Planets are in the creative inventory under **Items**. Search by name, or type:

```
/give @s space:earth
```

**Build it.** Look where you want the planet, then use the item:

| Device | Control |
|---|---|
| Windows | Right-click |
| Phone or tablet | Long-press |
| Nintendo Switch | `ZL` |

A form opens. Pick a block, or keep the one already chosen, and confirm. In 1.3.0 you pick from a dropdown; in 1.2.2 you type the block name.

**Custom sizes.** Operators with cheats on can build any sphere with a command:

```
/space:planet <radius> <block>
/space:planet 30 glowstone
```

The radius can be 1 to 150. Very large spheres may come out with gaps where the world isn't loaded.

## The planets

| Planet | Radius | Block |
|---|---|---|
| Sun | 30 | `glowstone` |
| Mercury | 4 | `gray_wool` |
| Venus | 7 | `sandstone` |
| Earth | 8 | `light_blue_wool` |
| Mars | 6 | `red_sandstone` |
| Jupiter | 18 | `orange_wool` |
| Saturn | 14 | `yellow_wool`, with `white_wool` rings |
| Uranus | 11 | `cyan_wool` |
| Neptune | 10 | `blue_wool` |
| Pluto | 2 | `blue_ice` |
| Haumea | 3 | `gray_wool` |
| Eris | 3 | `white_wool` |
| Makemake | 2 | `red_wool` |
| Ceres | 1 | `gray_wool` |
| Sedna | 2 | `red_wool` |
| Quaoar | 2 | `purple_wool` |

To add or change planets, see [packs/README.md](packs/README.md).

## Run your own server

You need [uv](https://docs.astral.sh/uv/getting-started/installation/). Get the code first:

```bash
git clone https://github.com/amtypaldos/minecraft-planet-generator.git
cd minecraft-planet-generator
```

> **Known problem:** `install.sh` currently stops with an error at the "Beta APIs" step. After it does, run the "finish" command shown under your option.

### Option A: a new server with Docker

You also need Docker with Compose. The server gets its own address on your network, so create that network once. Replace `X` with your subnet and `eth0` with your network interface (`ip link` lists them):

```bash
docker network create -d macvlan \
  --subnet=192.168.X.0/24 --gateway=192.168.X.1 \
  -o parent=eth0 mc-macvlan
```

Prefer not to? In `docker-compose.yaml`, replace the service's `networks` block with `networks: [default]`.

To change the server's address, put `SERVER_IP=192.168.1.50` in a file named `.env`. Then install:

```bash
bash install.sh
```

Finish:

```bash
uv run --project packs packs/main.py "data/worlds/Minecraft/level.dat"
docker compose start
```

For a different world name, set `LEVEL_NAME=My World` in `.env`, run `LEVEL_NAME="My World" bash install.sh`, and use that name in the finish command.

### Option B: a server you already have

```bash
bash install.sh --server-dir /path/to/bedrock-server
```

This copies the packs in and adds them to your world. Your other packs are kept.

Finish, then restart your server:

```bash
uv run --project packs packs/main.py "/path/to/bedrock-server/worlds/Minecraft/level.dat"
```

If your world folder isn't called `Minecraft`, put `LEVEL_NAME="My World"` before `bash install.sh` and use that name in the path.

### Restore a world backup (Docker)

If you have a copy of the world folder, swap it back in:

```bash
docker compose stop
rm -rf "data/worlds/Minecraft"
cp -r "/path/to/your/backup" "data/worlds/Minecraft"
uv run --project packs packs/main.py "data/worlds/Minecraft/level.dat"
docker compose start
```

The last two steps turn Beta APIs back on and start the server.

## License

MIT. See [LICENSE](LICENSE).

---

🤖 Generated with [Claude Code](https://claude.com/claude-code)
