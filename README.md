<p align="center">
  <img src="docs/logo.svg" alt="Fallen Engineers" width="560">
</p>

<p align="center">
  A Minecraft 1.21.1 NeoForge modpack about tech, spellcraft and the ruins of a lost civilisation.
</p>

<p align="center">
  <img alt="Version" src="https://img.shields.io/badge/version-0.1.0-orange">
  <img alt="Minecraft" src="https://img.shields.io/badge/Minecraft-1.21.1-green">
  <img alt="NeoForge" src="https://img.shields.io/badge/NeoForge-21.1.268-blue">
  <img alt="Mods" src="https://img.shields.io/badge/mods-234-lightgrey">
</p>

## What is it?
Fallen Engineers mixes Create-style engineering with Epic Fight combat and Iron's Spells magic. You explore a new world, fight bosses, raid dungeons and follow a quest book that unravels what happened to the engineers who came before you.

- **Combat:** Epic Fight, Iron's Spells 'n Spellbooks, Simply Swords, Epic Knights.
- **Bosses and creatures:** L_Ender's Cataclysm, Mowzie's Mobs, Elder Bosses, Siegeworks.
- **Engineering:** Create with many addons (Aeronautics, Coasters, Big Cannons), Applied Energistics 2, Mekanism.
- **Exploration:** ReTerraForged terrain, Terralith and Biomes O' Plenty, dozens of structure mods, The Aether, The Undergarden, Tropicraft and more.
- **Story and quests:** 282 FTB Quests with recipe gates behind boss drops, and a Story chapter with five log books ("The Fallen Engineers").
- **Performance:** Sodium, Iris (shaders optional), Lithium, FerriteCore, ModernFix, C2ME.

See the [changelog](CHANGELOG.md) for what's in each version.

## Requirements
- Java 21
- About 8 GB of RAM for the game
- A 64-bit computer

## Install

### Option A: import the file (easiest)
1. Download `Fallen-Engineers-0.1.0.mrpack` from the [latest release](https://github.com/Sfletche132/Fallen-Engineers/releases/latest).
2. In [Prism Launcher](https://prismlauncher.org/): Add Instance > Import, pick the file.
3. Instance settings: Java 21, 8192 MB maximum memory.

### Option B: auto-updating (Prism Launcher)
Mods update on every launch.
1. New instance: Minecraft 1.21.1, NeoForge 21.1.268.
2. Put [packwiz-installer-bootstrap.jar](https://github.com/packwiz/packwiz-installer-bootstrap/releases/latest) in the instance's `minecraft` folder.
3. Instance settings: Java 21, 8192 MB maximum memory.
4. Instance settings > Custom commands > Pre-launch:
   `"$INST_JAVA" -jar packwiz-installer-bootstrap.jar https://raw.githubusercontent.com/Sfletche132/Fallen-Engineers/main/pack.toml`

## Playing on a server
Needs Java 21 and about 8 GB of RAM. Open TCP 25565 (game) and UDP 24454 (voice chat).
1. Download the [NeoForge 21.1.268 installer](https://maven.neoforged.net/releases/net/neoforged/neoforge/21.1.268/neoforge-21.1.268-installer.jar) and run `java -jar neoforge-21.1.268-installer.jar --installServer` in an empty folder.
2. Put the bootstrap jar there and, before each start, run:
   `java -jar packwiz-installer-bootstrap.jar -g -s server https://raw.githubusercontent.com/Sfletche132/Fallen-Engineers/main/pack.toml`
3. Set `-Xmx8G` in `user_jvm_args.txt`, then start with `run.sh` or `run.bat`.
4. Read the Minecraft EULA and, if you accept it, set `eula=true` in `eula.txt`.

Terrain comes from ReTerraForged. Before the first start of a new server world, put `reterraforged-preset-1.21.1.zip` (from its [GitHub releases](https://github.com/Vladeezyy/reterraforged/releases)) in `world/datapacks/`.

A NeoForge version change in the pack does not update the server; rerun step 1.

## Troubleshooting
- **Crash on start:** check Java 21 is selected and memory is 8192 MB.
- **Slow world loading:** lower render distance, or turn off Distant Horizons.
- **Shaders:** optional. Pick one in Video Settings > Shader Packs.
- **Still stuck:** [open an issue](https://github.com/Sfletche132/Fallen-Engineers/issues) with your `latest.log`.

## For contributors
This is a [packwiz](https://packwiz.infra.link/) pack. Quest and book text is generated from `tools/quests.py`.
- Add a mod: `packwiz mr add <slug>`. Update all: `packwiz update --all`. After hand edits: `packwiz refresh`.
- Test-launch after adding a mod: Modrinth's dependency list can be incomplete.
- Release: bump `version` in `pack.toml`, add a `CHANGELOG.md` section, `packwiz refresh`, `packwiz mr export`, tag, and attach the `.mrpack` to a GitHub release.

## Credits
Every mod belongs to its authors; this repo only contains pack metadata, configs and quests, and downloads mods from Modrinth and CurseForge. Not affiliated with Mojang or Microsoft.
