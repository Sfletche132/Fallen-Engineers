# mc_mod_pack

Minecraft 1.21.1, NeoForge 21.1.268. Epic Fight combat, Iron's Spells, bosses and dungeons, Create, AE2, Mekanism.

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

A NeoForge version change in the pack does not update the server; rerun step 1.

## Editing the pack
`packwiz mr add <slug>`, `packwiz update --all`, `packwiz refresh` after hand edits, then commit and push.
Test-launch after adding a mod: Modrinth's dependency list can be incomplete.
