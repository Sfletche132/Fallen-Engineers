# mc_mod_pack

**Version 0.1.0** ([changelog](CHANGELOG.md)). Minecraft 1.21.1, NeoForge 21.1.268, 234 mods. Epic Fight combat, Iron's Spells, bosses and dungeons, Create, AE2, Mekanism, ReTerraForged terrain, and a 282-quest book with a story chapter.

## Requirements
Java 21, about 8 GB of RAM for the game, a 64-bit PC. Voice chat uses Simple Voice Chat.

## Quick start
Download `mc_mod_pack-0.1.0.mrpack` from the [Releases page](https://github.com/Sfletche132/mc_mod_pack/releases) and import it into Prism Launcher (Add Instance > Import). Or use the auto-updating setup below.

Pack URL (works once the repo is public on GitHub):
`https://raw.githubusercontent.com/Sfletche132/mc_mod_pack/main/pack.toml`

## Player setup (Prism Launcher)
1. New instance: Minecraft 1.21.1, NeoForge 21.1.268.
2. Put [packwiz-installer-bootstrap.jar](https://github.com/packwiz/packwiz-installer-bootstrap/releases/latest) in the instance's `minecraft` folder.
3. Instance settings: Java 21, 8192 MB maximum memory.
4. Instance settings > Custom commands > Pre-launch:
   `"$INST_JAVA" -jar packwiz-installer-bootstrap.jar <pack URL>`

Mods update on every launch.

## Story
"The Fallen Engineers": the quest book's Story chapter, plus five log books handed out as quest rewards (read in Scholar's two-page view). Quest and book text lives in `tools/quests.py`.

## Server setup
Needs Java 21 and about 8 GB of RAM. Open TCP 25565 (game) and UDP 24454 (voice chat).
1. Download the [NeoForge 21.1.268 installer](https://maven.neoforged.net/releases/net/neoforged/neoforge/21.1.268/neoforge-21.1.268-installer.jar) and run `java -jar neoforge-21.1.268-installer.jar --installServer` in an empty folder.
2. Put the bootstrap jar there and, before each start, run:
   `java -jar packwiz-installer-bootstrap.jar -g -s server <pack URL>`
3. Set `-Xmx8G` in `user_jvm_args.txt`, then start with `run.sh` or `run.bat`.
4. Read the Minecraft EULA and, if you accept it, set `eula=true` in `eula.txt`.

Terrain comes from ReTerraForged. Before the first start of a new server world, put `reterraforged-preset-1.21.1.zip` (from its [GitHub releases](https://github.com/Vladeezyy/reterraforged/releases)) in `world/datapacks/`.

A NeoForge version change in the pack does not update the server; rerun step 1.

## Troubleshooting
- Crash on start: check Java 21 is selected and memory is 8192 MB.
- Slow world loading: lower render distance, or turn off Distant Horizons.
- Shaders are optional; pick one in Video Settings > Shader Packs.

## Releasing
1. Bump `version` in `pack.toml` and add a section to `CHANGELOG.md`.
2. `packwiz refresh`, then `packwiz mr export`.
3. Commit, `git tag v<version>`, push, and attach the `.mrpack` to a GitHub release.

## Editing the pack
`packwiz mr add <slug>`, `packwiz update --all`, `packwiz refresh` after hand edits, then commit and push.
Test-launch after adding a mod: Modrinth's dependency list can be incomplete.
