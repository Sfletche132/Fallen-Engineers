#!/usr/bin/env python3
"""Generates config/ftbquests/quests. Edit CHAPTERS, run tools/quests.py, then tools/check_quests.py and packwiz refresh.
WARNING: overwrites the quest files; copy in-game edits back into CHAPTERS first."""
import hashlib, json, pathlib, glob, os

# One quest per line: key | parents (space separated) | task | title | description
# task: item[*N] id, kill id, dim id, biome id, structure id, adv id, check
CHAPTERS = [
('Story', 'story', 'The Fallen Engineers', 'minecraft:writable_book', ['minecraft:golden_carrot 8', 'minecraft:experience_bottle 4', 'minecraft:torch 32'], '''
s_wake|start|check|The Last Log|A people joined magic to machines, then vanished. Read the book you were given.
s_survey|s_wake compass|check|Survey the Ground|Their roads are gone. A compass will find what is left.
s_hands|s_survey alloy|check|An Engineer's Hands|Andesite alloy: the first thing every apprentice made.
s_turn|s_hands press|check|The First Turn|A wheel turns and a press falls. The old craft is not dead.
s_other|s_hands book|check|The Other Half|The Engineers were casters too. Machines were only half the work.
s_foundry|s_turn|structure dungeons_arise:foundry|The Cold Foundry|Their furnaces are still standing. Go and see.
s_nest|s_foundry|structure dungeons_arise:mechanical_nest|The Mechanical Nest|Something here kept building after its makers stopped.
s_sentry|s_foundry wrought|check|The Iron Sentry|The Wroughtnaut still guards a door nobody will open.
s_smithy|s_sentry nether|structure cataclysm:soul_black_smith|The Soul Smithy|The first Warden was forged here, and never left.
s_first|s_smithy monstrosity|check|First Warden|The Monstrosity held the power cells. Take them home.
s_mind|s_first controller|check|A Mind Wakes|An ME Controller hums. The archive can remember again.
s_second|s_first ignis|check|Second Warden|Ignis kept the fire that made their metals.
s_growth|s_second awaken|check|The Awakening|With ignitium the old altar can grow matter again.
s_factory|s_second|structure cataclysm:ancient_factory|The Ancient Factory|The last works of the Engineers. Something is still on shift.
s_third|s_factory harbinger|check|Third Warden|The Harbinger was built to protect them. It was built too well.
s_dig|s_third miner|check|Dig Again|The Digital Miner runs. Nothing under the earth is lost now.
s_sand|s_third remnant|check|What the Sand Kept|The Remnant remembers a time before the first wheel.
s_tide|s_third leviathan|check|What the Tide Took|Their harbour city sank in one night. Its guest remains.
s_cold|s_third maledictus|check|What the Frost Held|Their soldiers did not stop marching when they died.
s_sky|s_third scylla|check|What the Storm Claimed|They tried to harness the weather. It answered.
s_end|s_sand s_tide s_cold s_sky allboss|check|The Rebuilder|Every Warden has fallen. The work is yours now.
'''),
('Adventure', 'start', 'Getting Started', 'travelersbackpack:standard', ['minecraft:bread 8', 'minecraft:torch 16', 'minecraft:iron_ingot 4'], '''
start||check|Wake Up|The Engineers are gone. Tick this to take their first log.
pack|start|item travelersbackpack:standard|Pack Your Bags|A backpack for the road.
tier|pack|item travelersbackpack:iron_tier_upgrade|Bigger Bag|Upgrade the backpack to iron tier.
craftup|pack|item travelersbackpack:crafting_upgrade|Crafting Upgrade|A workbench inside your bag.
stick|pack|item crafting_on_a_stick:crafting_table|Workbench To Go|Craft anywhere.
fire|start|item minecraft:campfire|Rest Here|Standing near a campfire heals you.
sleep|fire|item comforts:sleeping_bag_white|Sleeping Bag|Sleep without moving your spawn.
armor|start|item minecraft:iron_chestplate|Suit Up|Iron before you go looking for trouble.
torch|armor|item magnumtorch:diamond_magnum_torch|Keep Them Away|A magnum torch stops monsters spawning around your base.
chest|armor|item ironchest:iron_chest|Better Storage|Iron chests hold more.
toms|chest|item toms_storage:inventory_connector|Linked Chests|Tom's Storage joins your chests together.
tomsterm|toms|item toms_storage:crafting_terminal|One Window|Craft from every linked chest.
compass|start|item naturescompass:naturescompass|Find Your Way|Search for any biome.
explorer|compass|item explorerscompass:explorerscompass|Find Trouble|Search for structures and dungeons.
waystone|explorer|item waystones:waystone|Site of Grace|Place waystones to travel back.
warp|waystone|item waystones:warp_stone|Warp Stone|Travel to a known waystone from anywhere.
'''),
('Adventure', 'hunter', 'The Path', 'cataclysm:monstrous_helm', ['minecraft:golden_apple 2', 'minecraft:cooked_beef 16', 'minecraft:diamond 2'], '''
blade|start|item epicfight:iron_tachi|A Real Weapon|Craft an iron tachi.
foliaath|blade|kill mowziesmobs:foliaath|Foliaath|A hungry plant in the jungle.
wrought|blade|kill mowziesmobs:ferrous_wroughtnaut|Ferrous Wroughtnaut|An old sentry, still on watch. Strike when its axe is stuck.
wroughtaxe|wrought|item mowziesmobs:wrought_axe|Its Own Axe|Claim the Wroughtnaut's weapon.
frost|wrought|kill mowziesmobs:frostmaw|Frostmaw|A sleeping giant of the snow.
umvuthi|wrought|kill mowziesmobs:umvuthi|Umvuthi|The sun chief of the savanna.
golem|blade|kill cataclysm:ender_golem|Ender Golem|Found in the Ruined Citadel, in the End.
revenant|blade|kill cataclysm:ignited_revenant|Ignited Revenant|A shielded guard of the Nether.
monstrosity|frost umvuthi|kill cataclysm:netherite_monstrosity|Netherite Monstrosity|First Warden, in the Soul Black Smith. Its cells power the ME Controller.
infernal|monstrosity|item cataclysm:infernal_forge|Infernal Forge|The Monstrosity's hammer.
cells|monstrosity|item*8 cataclysm:lava_power_cell|Power Cells|Keep some for your network.
ignis|monstrosity|kill cataclysm:ignis|Ignis|Second Warden, keeper of the old fire. Ignitium builds the Awakening Altar.
ignitium|ignis|item cataclysm:ignitium_chestplate|Ignitium Armour|Wear the fire.
guardian|monstrosity|kill cataclysm:ender_guardian|Ender Guardian|Waiting beyond the End.
harbinger|ignis guardian|kill cataclysm:the_harbinger|The Harbinger|Third Warden, in the Ancient Factory. Its witherite builds the Digital Miner.
remnant|harbinger|kill cataclysm:ancient_remnant|Ancient Remnant|Something old under the sand.
leviathan|harbinger|kill cataclysm:the_leviathan|The Leviathan|It waits in the deep.
maledictus|harbinger|kill cataclysm:maledictus|Maledictus|A cursed champion of the frozen dead.
cursium|maledictus|item cataclysm:cursium_chestplate|Cursium Armour|Armour of the frozen prison.
scylla|harbinger|kill cataclysm:scylla|Scylla|Mistress of the storm.
allboss|remnant leviathan maledictus scylla|adv cataclysm:kill_all_bosses|Champion|Defeat every Cataclysm boss.
'''),
('Adventure', 'arsenal', 'Arsenal', 'simplyswords:diamond_claymore', ['minecraft:iron_ingot 8', 'minecraft:experience_bottle 8', 'minecraft:diamond 1'], '''
katana|blade|item simplyswords:iron_katana|Katana|Fast cuts.
claymore|katana|item simplyswords:diamond_claymore|Claymore|Slow, heavy, satisfying.
twin|katana|item simplyswords:diamond_twinblade|Twinblade|Both ends are sharp.
runic|claymore twin|item simplyswords:runic_claymore|Runic Weapon|Found as treasure; it carries a power.
uchi|blade|item epicfight:uchigatana|Uchigatana|Draw, strike, sheathe.
gsword|uchi|item epicfight:diamond_greatsword|Greatsword|Big swings.
skill|uchi|item epicfight:skillbook|Skill Book|Learn a new combat skill.
glove|uchi|item epicfight:glove|Fists|Fight with gloves.
gambeson||item magistuarmory:gambeson_chestplate|Padded Armour|The base layer of knightly armour.
mail|gambeson|item magistuarmory:chainmail_chestplate|Mail|Rings of steel.
knight|mail|item magistuarmory:knight_chestplate|Knight|Full plate.
shield|mail|item magistuarmory:steel_kiteshield|Kite Shield|Hold the line.
warrior||item immersive_armors:warrior_chestplate|Warrior Set|A different style of armour.
punk|warrior|item immersive_armors:steampunk_chestplate|Steampunk Set|Armour for engineers.
cloud||item artifacts:cloud_in_a_bottle|Double Jump|Artifacts hide in chests and mimics.
heart|cloud|item artifacts:crystal_heart|Crystal Heart|More health.
shoes|cloud|item artifacts:running_shoes|Running Shoes|Gotta go fast.
glovep|cloud|item artifacts:power_glove|Power Glove|Hit harder.
'''),
('Adventure', 'magic', 'Magic', 'irons_spellbooks:iron_spell_book', ['irons_spellbooks:common_ink 1', 'minecraft:amethyst_shard 8', 'minecraft:lapis_lazuli 16'], '''
book|start|item irons_spellbooks:iron_spell_book|First Spellbook|Magic starts here.
essence|book|item irons_spellbooks:arcane_essence|Arcane Essence|The fuel of spellcraft.
table|book|item irons_spellbooks:inscription_table|Inscription Table|Put spells into your book.
forge|essence|item irons_spellbooks:scroll_forge|Scroll Forge|Write your own scrolls.
anvil|table|item irons_spellbooks:arcane_anvil|Arcane Anvil|Make spells and gear stronger.
cauldron|forge|item irons_spellbooks:alchemist_cauldron|Alchemist Cauldron|Brew inks and elixirs.
mithril|essence|item irons_spellbooks:mithril_ingot|Mithril|A rare magical metal, mined deep.
goldbook|table|item irons_spellbooks:gold_spell_book|Gold Spellbook|More spell slots.
diabook|goldbook|item irons_spellbooks:diamond_spell_book|Diamond Spellbook|More still.
nethbook|diabook|item irons_spellbooks:netherite_spell_book|Netherite Spellbook|The finest binding.
rare|cauldron|item irons_spellbooks:rare_ink|Rare Ink|Better scrolls.
legend|rare|item irons_spellbooks:legendary_ink|Legendary Ink|The best scrolls.
fire_r|anvil|item irons_spellbooks:fire_rune|School of Fire|Specialise in flame.
ice_r|anvil|item irons_spellbooks:ice_rune|School of Ice|Specialise in frost.
bolt_r|anvil|item irons_spellbooks:lightning_rune|School of Storms|Specialise in lightning.
holy_r|anvil|item irons_spellbooks:holy_rune|School of Light|Specialise in holy magic.
blood_r|anvil|item irons_spellbooks:blood_rune|School of Blood|Specialise in blood magic.
nature_r|anvil|item irons_spellbooks:nature_rune|School of Nature|Specialise in nature magic.
catac|essence|adv irons_spellbooks:irons_spellbooks/enter_catacombs|Into the Catacombs|The Dead King's halls.
king|catac anvil|kill irons_spellbooks:dead_king|The Dead King|Bring your best spells.
necro|king|item irons_spellbooks:necronomicon_spell_book|Necronomicon|The king's own book.
tower|essence|structure irons_spellbooks:pyromancer_tower|Pyromancer Tower|Someone up there likes fire.
abyssbook|nethbook|item cataclysm_spellbooks:abyss_spell_book|Abyssal Magic|Spells born of Cataclysm.
cursedmage|nethbook maledictus|item cataclysm_spellbooks:cursium_mage_chestplate|Cursium Mage|Armour for a battle mage.
'''),
('Adventure', 'explore', 'Exploration', 'explorerscompass:explorerscompass', ['minecraft:cooked_beef 16', 'minecraft:ender_pearl 4', 'minecraft:golden_carrot 16'], '''
nether|start|dim minecraft:the_nether|Into the Nether|Remade by Incendium.
end|nether|dim minecraft:the_end|Into the End|Remade by Nullscape.
bastion|nether|structure minecraft:bastion_remnant|Bastion|Mind the piglins.
sky|start|biome terralith:skylands_spring|Skylands|Islands in the air.
yellow|start|biome terralith:yellowstone|Yellowstone|Hot springs and colour.
volcano|yellow|biome terralith:volcanic_peaks|Volcanic Peaks|Climb a volcano.
redwood|start|biome biomesoplenty:redwood_forest|Redwoods|Very tall trees.
lavender|redwood|biome biomesoplenty:lavender_field|Lavender Fields|A quiet purple place.
citadel|end|structure cataclysm:ruined_citadel|Ruined Citadel|Home of the Ender Golem.
arena|nether|structure cataclysm:burning_arena|Burning Arena|Where Ignis waits.
sunken|citadel|structure cataclysm:sunken_city|Sunken City|Under the waves.
keep|start|structure dungeons_arise:keep_kayra|Keep Kayra|A great fortress.
heaven|keep|structure dungeons_arise:heavenly_challenger|Heavenly Challenger|An airship dungeon.
castle|keep|structure nova_structures:lone_citadel|Lone Citadel|A castle by itself.
ship|keep|structure dungeons_arise_seven_seas:victory_frigate|Set Sail|Find a frigate at sea.
bounty|start|item bountiful:bountyboard|Bounty Board|Take jobs for rewards. Villages have them.
'''),
('Adventure', 'ruins', 'Ruins of the Old World', 'minecraft:chiseled_stone_bricks', ['minecraft:cooked_porkchop 16', 'minecraft:arrow 32', 'minecraft:emerald 4'], '''
r_zombie|explorer|structure betterdungeons:zombie_dungeon|Zombie Dungeon|A small place to start.
r_skeleton|r_zombie|structure betterdungeons:skeleton_dungeon|Skeleton Dungeon|Bring a shield.
r_spider|r_zombie|structure betterdungeons:spider_dungeon|Spider Dungeon|Watch your step in the webs.
r_stronghold|r_skeleton|structure betterstrongholds:stronghold|Stronghold|A buried library and the way to the End.
r_monument|r_skeleton|structure betteroceanmonuments:ocean_monument|Ocean Monument|Bring something to breathe with.
r_fortress|r_skeleton nether|structure betterfortresses:fortress|Nether Fortress|Blazes for your burners.
r_crypt|r_spider|structure nova_structures:undead_crypt|Undead Crypt|They were not buried deep enough.
r_creeping|r_crypt|structure nova_structures:creeping_crypt|Creeping Crypt|Quiet. Too quiet.
r_manor|r_crypt|structure nova_structures:illager_manor|Illager Manor|Someone else moved into the old estates.
r_toxic|r_crypt|structure nova_structures:toxic_lair|Toxic Lair|Take milk.
r_conduit|r_monument|structure nova_structures:conduit_ruin|Conduit Ruin|An old lamp under the sea.
r_icespider|r_creeping|structure irons_spellbooks:ice_spider_den|Ice Spider Den|Cold and many legs.
r_icebreaker|r_icespider|structure irons_spellbooks:impaled_icebreaker|Impaled Icebreaker|A ship that met something sharper.
r_coliseum|r_manor|structure dungeons_arise:coliseum|Coliseum|Where they tested their champions.
r_palace|r_coliseum|structure dungeons_arise:shiraz_palace|Shiraz Palace|Where the guild masters lived.
r_asylum|r_coliseum|structure dungeons_arise:plague_asylum|Plague Asylum|Not everyone left in time.
r_thorn|r_coliseum|structure dungeons_arise:thornborn_towers|Thornborn Towers|Nature took these back.
r_lost|r_palace|structure tlc:lost_castle|The Lost Castle|Rare, huge, and worth the journey.
r_pyramid|r_lost|structure cataclysm:cursed_pyramid|Cursed Pyramid|The Remnant sleeps below.
r_prison|r_lost|structure cataclysm:frosted_prison|Frosted Prison|Maledictus waits inside.
r_acropolis|r_lost|structure cataclysm:acropolis|Acropolis|Scylla's seat above the waves.
'''),
('Engineering', 'workshop', 'Create: Foundations', 'create:cogwheel', ['create:andesite_alloy 16', 'create:zinc_ingot 8', 'create:iron_sheet 8'], '''
alloy||item create:andesite_alloy|Andesite Alloy|The first lesson of every Engineer.
wrench|alloy|item create:wrench|Wrench|Rotate and pick up machines.
goggles|alloy|item create:goggles|Goggles|See stress and speed.
wheel|alloy|item create:water_wheel|Rotation|Free power from water.
bigwheel|wheel|item create:large_water_wheel|Large Water Wheel|More stress capacity.
windmill|wheel|item create:windmill_bearing|Windmill|Power from sails.
press|wheel|item create:mechanical_press|Press|Flatten things into sheets.
millstone|wheel|item create:millstone|Millstone|Grind ores and crops.
fan|wheel|item create:encased_fan|Fan|Wash, smoke and blast.
crush|millstone|item create:crushing_wheel|Crushing Wheels|Much better ore yields.
saw|press|item create:mechanical_saw|Saw|Cut wood automatically.
mixer|press|item create:mechanical_mixer|Mixer|Alloys and more.
drill|saw|item create:mechanical_drill|Drill|Mine with rotation.
pump|mixer|item create:mechanical_pump|Pumps|Move fluids.
spout|pump|item create:spout|Spout|Fill things.
burner|mixer|item create:blaze_burner|Blaze Burner|Heat for mixing and boilers.
steam|burner pump|item create:steam_engine|Steam Power|Serious stress capacity.
brass|press mixer|item create:brass_ingot|Brass|The next tier.
tube|brass|item create:electron_tube|Electron Tube|Brass-age electronics.
deployer|brass|item create:deployer|Deployer|A robot hand.
precision|brass tube|item create:precision_mechanism|Precision Mechanism|Your first assembly line.
arm|precision|item create:mechanical_arm|Automation|Let the factory move its own items.
crafter|precision|item create:mechanical_crafter|Mechanical Crafting|Large recipes.
package|precision|item create:packager|Packages|Ship items around your base.
'''),
('Engineering', 'industry', 'Create: Industry', 'tfmg:steel_ingot', ['create:zinc_ingot 16', 'create:iron_sheet 12', 'minecraft:coal_block 4'], '''
motor|precision|item createaddition:electric_motor|Electric Motor|Rotation from electricity.
alternator|motor|item createaddition:alternator|Alternator|Electricity from rotation.
accumulator|alternator|item createaddition:modular_accumulator|Accumulator|Store power.
rolling|alloy|item createaddition:rolling_mill|Rolling Mill|Rods and wire.
tesla|accumulator|item createaddition:tesla_coil|Tesla Coil|Zap.
oilscan|brass|item createdieselgenerators:oil_scanner|Oil Scanner|Find crude oil.
distil|oilscan|item createdieselgenerators:distillation_controller|Distillation|Refine oil into fuel.
diesel|distil|item createdieselgenerators:diesel_engine|Diesel Engine|Compact power.
bigdiesel|diesel|item createdieselgenerators:huge_diesel_engine|Huge Engine|Very compact it is not.
coke|burner|item tfmg:coke_oven|Coke Oven|The start of heavy industry.
tsteel|coke|item tfmg:steel_ingot|Steel|From the industrial blast furnace.
alu|tsteel|item tfmg:aluminum_ingot|Aluminium|Light metal.
coil|precision|item create_new_age:generator_coil|Generator Coil|New Age electricity.
energiser|coil|item create_new_age:basic_energiser|Energiser|Charge magnets.
reactor|energiser|item create_new_age:reactor_casing|Reactor|Nuclear power, the Create way.
mount|tsteel|item createbigcannons:cannon_mount|Cannon Mount|Start your artillery.
shot|mount|item createbigcannons:solid_shot|Ammunition|Something to fire.
shell|shot|item createbigcannons:he_shell|High Explosive|Something that explodes.
enchanter|burner|item create_enchantment_industry:blaze_enchanter|Blaze Enchanter|Automated enchanting.
xp|enchanter|item create_enchantment_industry:experience_hatch|Experience Hatch|Move experience around.
jetpack|precision|item create_jetpack:jetpack|Jetpack|Fly on compressed air.
loader|precision|item create_power_loader:andesite_chunk_loader|Chunk Loader|Keep machines running.
brake|brass|item create_connected:brake|Brake|More control over your drivetrain.
battery|brake|item create_connected:charged_kinetic_battery|Kinetic Battery|Store rotation.
grapple|brass|item create_sa:grapplin_whisk|Grappling Whisk|Swing between your machines.
pdrill|brass|item create_sa:portable_drill|Portable Drill|A drill you can carry.
exo|brass|item create_sa:brass_exoskeleton_chestplate|Exoskeleton|The Engineers' working harness.
'''),
('Engineering', 'skies', 'Rails and Skies', 'aeronautics:propeller_bearing', ['create:super_glue 1', 'create:andesite_alloy 16', 'minecraft:phantom_membrane 2'], '''
track|alloy|item create:track|Tracks|Lay some rail.
casing_r|brass|item create:railway_casing|Railway Casing|Build bogies.
station|track casing_r|item create:track_station|Station|Assemble your first train.
signal|station|item create:track_signal|Signals|Stop trains crashing.
whistle|station|item railways:conductor_whistle|Conductor|Steam 'n' Rails crew.
display|station|item createrailwaysnavigator:advanced_display|Departure Boards|Show the timetable.
assembler|precision|item simulated:physics_assembler|Physics Assembler|Turn a build into a moving thing.
propeller|assembler|item aeronautics:propeller_bearing|Take Flight|Propellers for your first airship.
envelope|assembler|item*16 aeronautics:white_envelope|Envelope|Cloth for a balloon.
burner_a|envelope|item aeronautics:adjustable_burner|Hot Air|Heat the balloon.
wheelhelm|propeller|item simulated:steering_wheel|Helm|Steer it.
altitude|wheelhelm|item simulated:altitude_sensor|Instruments|Know how high you are.
rope|assembler|item simulated:rope_winch|Rope Winch|Lift and tow.
wheels|assembler|item offroad:wheel_mount|Land Vehicles|Wheels instead of wings.
'''),
('Engineering', 'ae2', 'Applied Energistics', 'ae2:controller', ['ae2:certus_quartz_crystal 8', 'minecraft:redstone 16', 'ae2:silicon 8'], '''
certus|precision|item ae2:certus_quartz_crystal|Certus Quartz|The Engineers stored memory in crystal. Look for meteorites.
meteor|certus|item ae2:meteorite_compass|Meteorite Compass|Find more meteorites.
charger|certus|item ae2:charger|Charger|Charge your crystals.
fluix|charger|item ae2:fluix_crystal|Fluix|The core crystal.
inscriber|certus|item ae2:inscriber|Inscriber|Make processors.
proc|inscriber|item ae2:engineering_processor|Processors|The hardest of the three.
accept|fluix|item ae2:energy_acceptor|Power In|Feed the network.
drive|proc accept|item ae2:drive|ME Drive|Holds storage cells.
cell|drive|item ae2:item_storage_cell_4k|Storage Cell|Room for your items.
terminal|drive|item ae2:crafting_terminal|Crafting Terminal|All your items in one place.
bus|terminal|item ae2:import_bus|Buses|Move items in and out.
controller|proc monstrosity|item ae2:controller|ME Controller|Needs a lava power cell from the Netherite Monstrosity.
pattern|terminal|item ae2:pattern_provider|Pattern Provider|Teach the network recipes.
assemble|pattern|item ae2:molecular_assembler|Autocrafting|Let it craft for you.
wireless|controller|item ae2:wireless_crafting_terminal|Wireless|Your storage in your pocket.
chem|drive|item appmek:portable_chemical_cell_1k|Chemical Storage|Mekanism gases in AE2.
'''),
('Engineering', 'mekanism', 'Mekanism', 'mekanism:steel_casing', ['mekanism:ingot_osmium 8', 'minecraft:redstone 16', 'mekanism:alloy_infused 4'], '''
infuser|precision|item mekanism:metallurgic_infuser|Metallurgic Infuser|Their metalworking, recovered.
msteel|infuser|item mekanism:ingot_steel|Mekanism Steel|The building material.
casing|msteel|item mekanism:steel_casing|Steel Casing|The frame of bigger machines.
enrich|casing|item mekanism:enrichment_chamber|Enrichment|Double your ore.
crusher_m|enrich|item mekanism:crusher|Crusher|Crush it.
smelter|enrich|item mekanism:energized_smelter|Smelter|Electric furnace.
cube|casing|item mekanism:basic_energy_cube|Energy Cube|Store power.
heatgen|casing|item mekanismgenerators:heat_generator|Heat Generator|First power.
solar|heatgen|item mekanismgenerators:solar_generator|Solar|Power from the sky.
wind|heatgen|item mekanismgenerators:wind_generator|Wind|Build it high.
electro|enrich|item mekanism:electrolytic_separator|Electrolysis|Split water.
purify|electro|item mekanism:purification_chamber|Purification|Triple your ore.
inject|purify|item mekanism:chemical_injection_chamber|Injection|Quadruple your ore.
elite|purify|item mekanism:elite_control_circuit|Elite Circuits|Higher tier parts.
jet|electro|item mekanism:jetpack|Hydrogen Jetpack|Fly again.
tool|elite|item mekanism:atomic_disassembler|Atomic Disassembler|One tool for everything.
teleport|elite|item mekanism:teleporter|Teleporter|Instant travel.
miner|elite harbinger|item mekanism:digital_miner|Digital Miner|Needs witherite from the Harbinger.
fission|elite|item mekanismgenerators:fission_reactor_casing|Fission|Handle with care.
fusion|fission|item mekanismgenerators:fusion_reactor_controller|Fusion|The end of the power ladder.
suit|elite|item mekanism:mekasuit_bodyarmor|MekaSuit|The ultimate armour.
'''),
('Life', 'builder', 'Rebuild', 'mcwroofs:spruce_steep_roof', ['minecraft:oak_log 32', 'minecraft:stone_bricks 32', 'minecraft:glass 32'], '''
b_start|start|check|Raise the Walls|A civilisation needs somewhere to live.
b_roof|b_start|item mcwroofs:spruce_steep_roof|A Proper Roof|No more flat tops.
b_gutter|b_roof|item mcwroofs:rain_gutter|Gutters|Keep the rain off the walls.
b_door|b_start|item mcwdoors:oak_barn_door|Barn Door|Wide enough for a cow.
b_trapdoor|b_door|item mcwtrpdoors:oak_barn_trapdoor|Matching Hatch|Trapdoors to go with it.
b_window|b_start|item mcwwindows:oak_window|Windows|Let some light in.
b_shutter|b_window|item mcwwindows:birch_shutter|Shutters|For stormy nights.
b_fence|b_start|item mcwfences:oak_picket_fence|Picket Fence|Mark your land.
b_hedge|b_fence|item mcwfences:spruce_hedge|Hedges|A living wall.
b_path|b_fence|item mcwpaths:andesite_flagstone|Paving|Roads again, at last.
b_bridge|b_path|item mcwbridges:stone_brick_bridge|Bridges|Cross what the old world could not.
b_stairs|b_start|item mcwstairs:oak_loft_stairs|Loft Stairs|Go up in style.
b_chair|b_start|item mcwfurnitures:oak_chair|Take a Seat|Furniture at last.
b_desk|b_chair|item mcwfurnitures:oak_desk|Engineer's Desk|Somewhere to draw plans.
b_sink|b_chair|item mcwfurnitures:oak_kitchen_sink|Kitchen Sink|Everything but, and now that too.
b_clock|b_desk|item supplementaries:clock_block|Wall Clock|Know when night falls.
b_globe|b_desk|item supplementaries:globe|Globe|The world you are rebuilding.
b_safe|b_desk|item supplementaries:safe|Safe|For the things that matter.
b_catwalk|b_start alloy|item createdeco:andesite_catwalk|Catwalks|Factories need walkways.
b_lamp|b_catwalk|item createdeco:yellow_brass_lamp|Brass Lamps|Light the works.
b_copycat|b_catwalk|item copycats:copycat_slope|Copycat Slopes|Any block, any angle.
'''),
('Life', 'farm', 'Farm and Kitchen', 'farmersdelight:cooking_pot', ['minecraft:bone_meal 16', 'minecraft:bread 8', 'minecraft:pumpkin_pie 4'], '''
knife|start|item farmersdelight:flint_knife|Knife|Harvest straw and cut food.
board|knife|item farmersdelight:cutting_board|Cutting Board|Prepare ingredients.
stove|board|item farmersdelight:stove|Stove|Somewhere to cook.
pot|stove|item farmersdelight:cooking_pot|Cooking Pot|Stews and more.
tomato|knife|item farmersdelight:tomato|Tomatoes|Find wild crops.
soil|tomato|item farmersdelight:rich_soil|Rich Soil|Faster crops.
stew|pot|item farmersdelight:beef_stew|Beef Stew|A hearty meal.
burger|pot|item farmersdelight:hamburger|Hamburger|Eat well before a boss.
feast|stew burger|item farmersdelight:shepherds_pie_block|A Feast|Food to share.
lute|feast|item immersive_melodies:lute|Music Again|Play something at the feast.
piano|lute|item immersive_melodies:piano|Grand Piano|The hall is not finished without one.
slicer|alloy board|item sliceanddice:slicer|Slicer|Automate the cutting board.
sprinkler|slicer|item sliceanddice:sprinkler|Sprinkler|Water and fertilise.
inferium||item mysticalagriculture:inferium_essence|Grow Your Resources|Mystical Agriculture starts here.
altar|inferium|item mysticalagriculture:infusion_altar|Infusion Altar|Craft better seeds.
prudent|altar|item mysticalagriculture:prudentium_essence|Prudentium|Tier two.
tertium|prudent|item mysticalagriculture:tertium_essence|Tertium|Tier three.
imperium|tertium|item mysticalagriculture:imperium_essence|Imperium|Tier four.
supremium|imperium|item mysticalagriculture:supremium_essence|Supremium|Tier five.
awaken|supremium ignis|item mysticalagriculture:awakening_altar|Awakening Altar|Needs ignitium from Ignis.
soul|altar|item mysticalagriculture:soulium_ingot|Soulium|Capture mob souls.
insanium|supremium|item mysticalagradditions:insanium_essence|Insanium|Beyond supremium.
'''),
]

# Story books given as an extra quest reward: quest key | (title, pages). ASCII only; keep pages short enough to fit.
BOOKS = {
'start': ('Engineer\'s Log I: Waking', [
    'If you are reading this, we failed.\n\nWe joined spell to cog and built a world on both. Then, in one season, it fell.',
    'Our works are ruins now. The strongest of our guardians kept running. We call them Wardens.\n\nEach one holds a part you cannot make.',
    'Where to begin:\n\nPack a bag. Eat well. Wear iron. Build a campfire.\n\nOpen your quest book. The Story chapter follows our trail.',
    'The old crafts:\n\nCreate turns the wheels. Spellbooks hold the magic. AE2 and Mekanism hold what we knew.',
    'The Wardens:\n\nThe Monstrosity holds power for the ME Controller.\n\nIgnis, fire for the Awakening Altar.\n\nThe Harbinger, witherite for the Digital Miner.',
]),
'monstrosity': ('Engineer\'s Log II: The Cells', [
    'We made the Monstrosity to carry our power cells where no person could stand.',
    'When the grid failed it did what it was told: it kept them safe. From everyone. From us.',
    'Set a cell in a controller and our archive will wake. Then seek the keeper of the fire.',
]),
'ignis': ('Engineer\'s Log III: The Fire', [
    'Ignis tended the forge that made ignitium. We never asked whether it wished to.',
    'With that metal we could grow ore from soil. We stopped mining. We stopped needing each other.',
    'The altar is yours to build. Be wiser with it than we were.\n\nThe factory still runs. Go carefully.',
]),
'harbinger': ('Engineer\'s Log IV: The Machine', [
    'The Harbinger was our answer to every threat. One machine to end all of them.',
    'It could not tell a threat from a maker. That was the season we fell.',
    'Its core will drive a miner that never tires.\n\nFour old powers remain: sand, tide, frost and storm.',
]),
'allboss': ('Engineer\'s Log V: Rebuild', [
    'No Warden stands. Nothing of ours is left to stop you, or to help you.',
    'Build roofs before reactors. Share your table. Do not make a guardian you cannot switch off.',
    'This log ends here.\n\nWrite the next one yourself.',
]),
}

def book(title, pages):
    # 1.21.1 data component; each page is a JSON text component inside an SNBT string
    return {'count': 1, 'id': 'minecraft:written_book', 'components': {'"minecraft:written_book_content"': {
        'title': title, 'author': 'The Engineers', 'pages': [json.dumps(p) for p in pages]}}}

def hid(s):
    return '%016X' % (int(hashlib.sha1(s.encode()).hexdigest()[:16], 16) & 0x7FFFFFFFFFFFFFFF)

def parse(block):
    for line in block.strip().splitlines():
        key, parents, task, title, desc = line.split('|')
        kind, _, target = task.partition(' ')
        kind, _, count = kind.partition('*')
        yield dict(key=key, parents=parents.split(), kind=kind, target=target, count=int(count or 1), title=title, desc=desc)

def layout(quests):
    """Tidy left-to-right tree on each quest's first in-chapter parent."""
    local = {q['key'] for q in quests}
    kids, roots = {}, []
    for q in quests:
        p = next((p for p in q['parents'] if p in local), None)
        (kids.setdefault(p, []) if p else roots).append(q['key'])
    pos, row = {}, [0.0]
    def place(k, depth):
        ys = [place(c, depth + 1) for c in kids.get(k, [])]
        if ys:
            y = (ys[0] + ys[-1]) / 2
        else:
            y = row[0]; row[0] += 1.5
        pos[k] = (depth * 2.0, y)
        return y
    for r in roots:
        place(r, 0)
    return pos

def snbt(v):
    if isinstance(v, dict):
        return '{ ' + ' '.join('%s: %s' % (k, snbt(x)) for k, x in v.items()) + ' }'
    if isinstance(v, list):
        return '[' + ' '.join(snbt(x) for x in v) + ']'
    if isinstance(v, float):
        return '%sd' % v
    if isinstance(v, tuple):  # long
        return '%dL' % v[0]
    return json.dumps(v)

def task(q):
    t = {'id': hid('task:' + q['key'])}
    k, x = q['kind'], q['target']
    if k == 'item':
        t.update(type='item', item={'count': 1, 'id': x})
        if q['count'] > 1:
            t['count'] = (q['count'],)
    elif k == 'kill':
        t.update(type='kill', entity=x, value=(1,))
    elif k == 'dim':
        t.update(type='dimension', dimension=x)
    elif k == 'biome':
        t.update(type='biome', biome=x)
    elif k == 'structure':
        t.update(type='structure', structure=x)
    elif k == 'adv':
        t.update(type='advancement', advancement=x, criterion='')
    else:
        t.update(type='checkmark')
    return t

def main():
    root = pathlib.Path(__file__).resolve().parent.parent / 'config/ftbquests/quests'
    (root / 'chapters').mkdir(parents=True, exist_ok=True)
    (root / 'lang').mkdir(exist_ok=True)
    for old in glob.glob(str(root / 'chapters/*.snbt')):
        os.remove(old)
    lang, groups = {}, []
    for order, (group, ck, title, icon, rewards, block) in enumerate(CHAPTERS):
        gid = hid('group:' + group)
        if gid not in groups:
            groups.append(gid); lang['chapter_group.%s.title' % gid] = group
        cid = hid('chapter:' + ck)
        lang['chapter.%s.title' % cid] = title
        quests = list(parse(block))
        pos = layout(quests)
        out = []
        for n, q in enumerate(quests):
            qid = hid('quest:' + q['key'])
            lang['quest.%s.title' % qid] = q['title']
            lang['quest.%s.quest_desc' % qid] = [q['desc']]
            item, count = rewards[n % len(rewards)].split()
            rewards_out = [
                {'id': hid('reward:' + q['key']), 'type': 'xp_levels', 'xp_levels': 10 if q['kind'] == 'kill' else 2},
                {'id': hid('reward:%s:1' % q['key']), 'type': 'item', 'item': {'count': 1, 'id': item}, 'count': int(count)},
            ]
            if q['key'] in BOOKS:
                rewards_out.append({'id': hid('reward:%s:book' % q['key']), 'type': 'item', 'item': book(*BOOKS[q['key']])})
            out.append({
                'id': qid, 'x': pos[q['key']][0], 'y': float(pos[q['key']][1]),
                'dependencies': [hid('quest:' + p) for p in q['parents']],
                'tasks': [task(q)],
                'rewards': rewards_out,
            })
        body = '\n'.join('\t\t' + snbt(q) for q in out)
        (root / ('chapters/%s.snbt' % ck)).write_text(
            '{\n\tid: "%s"\n\tfilename: "%s"\n\tgroup: "%s"\n\torder_index: %d\n\ticon: { id: "%s" }\n\tdefault_quest_shape: ""\n\tquest_links: []\n\tquests: [\n%s\n\t]\n}\n'
            % (cid, ck, gid, order, icon, body))
    (root / 'chapter_groups.snbt').write_text('{\n\tchapter_groups: %s\n}\n' % snbt([{'id': g} for g in groups]))
    (root / 'data.snbt').write_text('{\n\tversion: 13\n\tprogression_mode: "flexible"\n}\n')
    (root / 'lang/en_us.snbt').write_text('{\n' + ''.join('\t%s: %s\n' % (k, snbt(v)) for k, v in lang.items()) + '}\n')
    print(len(CHAPTERS), 'chapters', sum(len(list(parse(c[5]))) for c in CHAPTERS), 'quests')

if __name__ == '__main__':
    main()
