// Boss-drop gates: a few late tech recipes need something from a boss.
ServerEvents.recipes(event => {
  event.remove({ id: 'ae2:network/blocks/controller' })
  event.shaped('ae2:controller', ['dba', 'bcb', 'aba'], {
    a: 'ae2:smooth_sky_stone_block',
    b: 'ae2:fluix_crystal',
    c: 'ae2:engineering_processor',
    d: 'cataclysm:lava_power_cell' // Netherite Monstrosity
  }).id('kubejs:ae2_controller')

  event.remove({ id: 'mysticalagriculture:awakening_altar' })
  event.shaped('mysticalagriculture:awakening_altar', ['GCG', ' S ', 'SSS'], {
    G: '#c:ingots/gold',
    C: 'cataclysm:ignitium_ingot', // Ignis
    S: 'mysticalagriculture:soulstone'
  }).id('kubejs:awakening_altar')

  // custom recipe type, so it is re-added as full JSON
  event.remove({ id: 'mekanism:digital_miner' })
  event.custom({
    type: 'mekanism:mek_data',
    category: 'misc',
    pattern: ['ACA', 'SRS', 'TXW'],
    key: {
      A: { tag: 'mekanism:alloys/atomic' },
      C: { tag: 'c:circuits/basic' },
      R: { item: 'mekanism:robit' },
      S: { item: 'mekanism:logistical_sorter' },
      T: { item: 'mekanism:teleportation_core' },
      X: { item: 'mekanism:steel_casing' },
      W: { item: 'cataclysm:witherite_ingot' } // The Harbinger
    },
    result: { count: 1, id: 'mekanism:digital_miner' }
  }).id('kubejs:digital_miner')
})
