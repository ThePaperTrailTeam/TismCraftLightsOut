<div align="center">

<img src="assets/brand/banner.png" alt="TC's Lights Out, a large voxel moon with torn clouds in a starry sky, above dark pine trees in fog" width="760">

### Keep the torch lit

_A Fabric modpack for Minecraft 1.21.1, built on Fabulously Optimized_

**A survival horror pack for a group of friends.**
The night lasts 40 minutes and the day lasts 2. There are few monsters,
but the dark is never quiet. Five stalkers hunt you, a sanity meter
watches your mind, and only the death of the Ender Dragon breaks the
curse. Fabulously Optimized keeps it fast.

| 117 | 174 | 5 | 40 min | 2 min | 20 |
|:---:|:---:|:---:|:---:|:---:|:---:|
| mods | quests | stalkers | night | day | monster cap |

![Minecraft](https://img.shields.io/badge/minecraft-1.21.1-5b8c32?style=for-the-badge)
![Fabric](https://img.shields.io/badge/fabric-0.20.1-dbd0b4?style=for-the-badge)
![Java](https://img.shields.io/badge/java-21-e76f00?style=for-the-badge&logo=openjdk&logoColor=ffffff)
![Fabulously Optimized](https://img.shields.io/badge/base-fabulously_optimized_6.5.0-3c8de6?style=for-the-badge)
[![Release](https://img.shields.io/github/v/release/ThePaperTrailTeam/TismCraftLightsOut?style=for-the-badge&label=release&color=16181c)](https://github.com/ThePaperTrailTeam/TismCraftLightsOut/releases/latest)
[![GPL-3.0 licence](https://img.shields.io/badge/gpl--3.0_licence-3a3f47?style=for-the-badge)](LICENSE)

<p align="center">
  <a href="#overview"><b>Overview</b></a> |
  <a href="#install"><b>Install</b></a> |
  <a href="#quests"><b>Quests</b></a> |
  <a href="#mods"><b>Mods</b></a> |
  <a href="#keys"><b>Keys</b></a> |
  <a href="#server"><b>Server</b></a> |
  <a href="#build"><b>Build</b></a>
</p>

</div>

---

> [!NOTE]
> **Release 1.4 is out.** The pack has new sound: footsteps, ambience for
> each biome, the Enhanced Audio resource pack and dust in caves. Simple
> Radio adds walkie-talkies, and Server Side Horror adds fake players,
> strange signs and other tricks of the server. The questline grows from
> 91 to 174 quests. Release 1.3 changed the shader to Hysteria.

---

## Overview

TC's Lights Out has four parts:

1. **The night.** Better Days makes a day of 2 minutes and a night of 40
   minutes. A bed sets your spawn point, but it does not skip the night.
   True Darkness makes nights and caves really dark. Enhanced Celestials
   adds blood moons and other moon events.
2. **The stalkers.** Herobrine, Kenny, Hollow Steve, the Corner Entity and
   the faces of Face of Horror. Each one hunts in its own way.
3. **The mind.** Sanity Renewed adds a sanity meter. The dark, the rain and
   the monsters lower it. Pets, food, fire and music raise it. Murk hurts
   you if you stay in full darkness.
4. **Few monsters, many sounds.** The server lets only 20 monsters spawn
   near a player, not 70. Tense Ambience and Sound Physics Remastered fill
   the quiet with sound.

There is no map, and the debug screen (F3) does not show your
coordinates. Learn the land, and mark your way home with torches.

## Install

1. Download `lightsout.tismcraft.<release>.mrpack` from the
   [latest release](https://github.com/ThePaperTrailTeam/TismCraftLightsOut/releases/latest).
2. Open it in the [Modrinth App](https://modrinth.com/app) (+, Open file)
   or in [Prism Launcher](https://prismlauncher.org) (Add Instance, Import).
3. Give the instance 6 GB of memory.
4. Start the game.

Play with sound. Headphones are better.

The Hysteria shader is in the pack but off. It is a horror shader, the
successor of Insanity. Turn it on in Options, Video Settings, Shader Packs.

## Quests

Open the quest book from the inventory (the Odyssey Quests button). The
questline has 174 quests in 14 chapters. Kenny's curse is the main path:
each chapter takes you one step nearer to the End.

| Chapter | What you do |
|---|---|
| Read Me | The rules of the pack: the night, sanity, the dark, graves, loot, sound, voice chat, radios and the tricks of the server |
| The First Night | Wood, torches, a campfire, a door, tools, iron, armor, a lantern and food before the dark |
| Keep Your Mind | A pet, good music, carpets, fishing, Farmer's Delight cooking, a feast and a garland to keep your sanity |
| Hold the Fort | A storage network, backpack upgrades and loot chests |
| Static | Copper wire, walkie-talkies, a radio at home and a radio station |
| The Wilds | Villages, a graveyard, a chapel, manors, crypts, taverns, ruins, temples, a monument, trial chambers and the Spider Queen |
| Something in the Fog | The signs of Herobrine: a figure, cut trees, tunnels, gifts, a shrine, a nightmare, and 200 days of survival |
| The Hollow One | Defeat Hollow Steve 1, 3, 5, 7 and 10 times for better gear |
| Kenny's Curse | Armor, the Nether, a fight with Kenny, his totem, the eyes, the stronghold and the End |
| The Burning Dark | Piglin towns, castles, a keep, a bastion, a port, the reactor, netherite, the Wither and the Inferno |
| Below | YUNG's dungeons and mineshafts, the ancient city, the Warden, the Otherside, its temple, resonarium and Warden armor |
| Trust No One | The faces in the dark, the monsters of your own mind, and the players that nobody invited |
| Dawn | Kill the Ender Dragon and break the curse |
| Beyond | The outer End: cities, a castle, a lighthouse, a lost ship, the Nullscape biomes and the bones of an old dragon |

`pack/quests.py` holds the questline. The build writes it to
`config/heracles` in the pack. The server reads the quests from its own
`config/heracles` folder, so install the same release on the server.

## Mods

### The horror

| Mod | What it does |
|---|---|
| From The Fog | Herobrine. He watches, leaves signs, digs tunnels and builds structures |
| Kenny | A curse that grows from far sightings into a hunt. Only the death of the Ender Dragon stops it |
| Hollow Steve | A stalker boss. Defeat him ten times to end his hunt |
| Corner Entity | Watches from dark corners, freezes when you look, and comes nearer when you look away |
| Face of Horror | Faces in dark corners, whispers, and jumpscares that freeze you for a moment |
| Sanity Renewed | A sanity meter. At zero, your mind makes monsters |
| Murk | Blindness and damage when you stay in full darkness |
| Server Side Horror | After three days: fake players join, signs appear, torches go out, and you hear steps and digging when you are alone |

### The night and the sound

| Mod | What it does |
|---|---|
| Better Days | A day of 2 minutes and a night of 40 minutes |
| True Darkness Refabricated | Dark nights and caves. The moon phase changes the light |
| Enhanced Celestials | Blood moons, blue moons and other moon events |
| Preferred Gamerules | Sets the gamerules of a new world: no bed skip, no phantoms, no coordinates on F3 |
| Tense Ambience | Tense sounds in each biome |
| Sound Physics Remastered | Echo and muffled sound in caves |
| Presence Footsteps | Footsteps for players and mobs |
| AmbientSounds | Sound for each biome, cave and time of day |
| Enhanced Audio | A resource pack with more real sounds. It is on by default |
| Cave Dust | Dust in the air of caves |

### The world

| Mod | What it does |
|---|---|
| Tectonic | Big mountains and deep valleys |
| Terralith | About 95 new biomes, made from vanilla blocks |
| Incendium | New Nether biomes, castles and bosses |
| Nullscape | New End islands and terrain |
| YUNG's Better Dungeons, Mineshafts, Strongholds, Desert Temples, Ocean Monuments, Nether Fortresses, Witch Huts, Bridges, Extras | Better versions of the vanilla structures |
| Dungeons and Taverns, Structory | Ruins, dungeons and small structures |
| Deeper and Darker | The Otherside, a dark world below the ancient city |

### Survival and multiplayer

| Mod | What it does |
|---|---|
| Odyssey Quests | The quest book with the questline |
| Simple Modpack Update Checker | Tells you on the title screen when a new release is out |
| HailWall | The server checks the mods of each player. It blocks cheat mods and packs of another release |
| Farmer's Delight | Cooking and crops |
| Travelers Backpack | A backpack with tanks and tools |
| Tom's Simple Storage | A storage network in vanilla style |
| Lootr and Shared Lootr | Loot chests that all players share |
| Universal Graves | Your items stay in a grave when you die |
| Just Player Heads | Players drop their head |
| EMI, Mouse Tweaks | Recipes and faster inventory work |
| Simple Voice Chat | Talk to players near you |
| Simple Radio | Walkie-talkies, radios and radio stations for a long distance |
| No Chat Restrictions | Turns chat on for restricted accounts |

### Optimization

| Mod | What it does |
|---|---|
| Fabulously Optimized 6.5.0 | The base pack: Sodium, Lithium, ModernFix, FerriteCore, Entity Culling, ImmediatelyFast, Iris, LambDynamicLights |
| ServerCore | Sets the mob caps, and lowers the load when the server is busy |
| Chunky | Pregenerates the world on the server |
| Noisium, VMP, ScalableLux, Alternate Current | Faster terrain, players, lighting and redstone |

### Not in the pack

| Mod | Why |
|---|---|
| Cosmic Horror | It sends the IP address of the player to ip-api.com and opens the camera app on Windows |
| Simple Mimics | Version 1.5.0 crashes the server after it spawns a mimic, and keeps the server process alive after `stop` |
| Complementary Reimagined | Too bright and vivid for a horror pack. Hysteria replaces it |
| Mob Spawn Control | Its mixin stops Minecraft 1.21.1 from starting. ServerCore sets the mob caps |
| Dynamic Flashlight 3.0.0 beta | Its spawner mixin stops the server from starting |
| Distant Horizons | The fog and the dark do not work when you can see to the horizon |
| Xaero's Minimap and World Map, Jade | A map makes the world small, and a radar or a tooltip shows the stalkers |
| VeinMiner, Tree Harvester, AppleSkin | They make survival too easy and put numbers on the screen |

## Keys

The pack moves the keys that two mods share. These are the defaults on
the first start. Change them in Options, Controls.

| Key | Action |
|---|---|
| U | Quest book |
| C | Zoom |
| B | Open the backpack that you wear |
| Z | Change the tool in the hands of the backpack |
| K | Tom's Storage terminal (moved from B) |
| R | Talk into the radio in your hand (moved from Z) |
| V | Voice chat menu |
| M | Mute your microphone |
| N | Turn voice chat off |
| G | Voice chat groups |
| H | Hide the voice chat icons |

## Server

- Voice chat uses UDP port 24454.
- HailWall kicks a player whose pack is of another release. The pack
  holds a small marker mod, `tclightsout_<release>`, and the server
  requires it. The install script copies `config/hailwall.json` to the
  server, so install the same release on the server.
- `pack/server-icon.png` is the server icon. Copy it into the server folder.
- Start a new world with the pack installed. Preferred Gamerules sets the
  gamerules only when the server makes the world. For an old world, use these
  commands:
  `/gamerule playersSleepingPercentage 101`, `/gamerule doInsomnia false`
  and `/gamerule reducedDebugInfo true`.
- `config/serversidehorror.json` turns off two events of Server Side Horror:
  the long night (Better Days already makes the night long) and the join
  in a dungeon far from home.
- The pack keeps Deeper and Darker at 1.3.3-plus-b. Version 2.0.0s-beta.2
  logs "has no attributes" for each of its mobs.

## Build

The pack is a script, not a list of files. It starts from Fabulously
Optimized, adds the mods in `MODS` with their libraries from Modrinth, and
writes the pack:

```bash
python3 pack/build-pack.py mrpack
```

The server file list, and the install of it in a server folder:

```bash
python3 pack/build-pack.py server
```

```bash
python3 tools/install-mrpack-server.py dist/lightsout.server.json dist/lightsout.tismcraft.<release>.mrpack <server folder>
```

Check that each item, mob, structure and advancement in the questline is
in the pack:

```bash
python3 tools/check-quest-ids.py dist/lightsout.tismcraft.<release>.mrpack <cache folder>
```

`version.toml` holds the newest release. The update checker in the pack
reads it from GitHub. Change it in the same commit as `RELEASE`.

`tools/draw-art.py` draws the icon and the banner. It uses only the Python
standard library.

## Credits

Each mod belongs to its author. The pack downloads each mod from Modrinth
and holds no mod files. The art, the scripts and the configs in this
repository are by Stiven Gjekaj.

## Licence

The scripts, the configs, the art, the text, and the documentation of TC's Lights Out are under GPL-3.0-or-later. See [LICENSE](LICENSE). The licence does not apply to the mods in the pack. Each mod belongs to its author and has its own licence. The pack downloads each mod from Modrinth.
