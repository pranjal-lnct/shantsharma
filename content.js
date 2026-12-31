/* ---------- EDIT HERE: photos and contact links ---------- */
const PAGE = {
  // Full pictures go in images/, small copies with the same name in images/thumbs/
  photos: [
    { group: "Shant", perRow: 3, items: [
      { file: "shant-on-horseback.webp", w: 1600, h: 1200, caption: "Shant on horseback", alt: "Shant Kumar Sharma riding a brown and white horse past trees" },
      { file: "shant-wildlife-week.webp", w: 2048, h: 1238, caption: "Wildlife Week, Madhya Pradesh Forest Department", alt: "Officials in white shirts on a decorated stage looking at a blue folder, with a Hindi Wildlife Week banner behind them" },
      { file: "shant-elephant-calf.webp", w: 960, h: 720, caption: "With an elephant calf", alt: "Shant in a felt hat and scarf holding the trunk of an elephant calf in a misty forest, with three men looking on" },
      { file: "shant-snow-mountains.webp", w: 835, h: 1280, caption: "Among snow-covered mountains", alt: "Shant sitting on a rock in snow boots, a red coat over his knee and white mountains behind" },
      { file: "shant-by-the-river.webp", w: 1280, h: 960, caption: "Beside a mountain river", alt: "Shant sitting on driftwood beside a fast blue-green river, with a flag-hung bridge above" },
      { file: "shant-portrait.webp", w: 550, h: 677, caption: "Shant Kumar Sharma", alt: "Portrait of Shant in glasses and a light blue shirt, beside a tree painted red and white" },
      { file: "shant-bamboo.webp", w: 960, h: 1280, caption: "In front of a bamboo grove", alt: "Shant in a patterned red cap standing before tall green bamboo" },
      { file: "shant-turban.webp", w: 717, h: 856, caption: "In a festive turban", alt: "Close portrait of Shant in glasses and a magenta turban" },
      { file: "shant-walking-in-snow.webp", w: 1280, h: 1212, caption: "A walk in the snow", alt: "Shant in a long red coat and boots standing on a snowy slope" },
      { file: "shant-rose-petals.webp", w: 1600, h: 1200, caption: "Beside a pool of rose petals, April 2012", alt: "Shant sitting on the stone edge of a pool covered with pink rose petals" },
      { file: "shant-exhibition.webp", w: 1280, h: 960, caption: "At an exhibition on India’s prime ministers", alt: "Shant standing in a hall lined with lit portraits of former prime ministers" },
      { file: "shant-cue-sports.webp", w: 960, h: 1280, caption: "Lining up a shot", alt: "Shant leaning over a green table with a cue, eyes on the white ball" }
    ] },
    { group: "Tigers and lions", perRow: 2, items: [
      { file: "tiger-resting.webp", w: 1600, h: 965, caption: "Tiger resting beside its meal", alt: "Tiger lying in dry grass under trees with meat between its front paws" },
      { file: "tiger-feeding.webp", w: 1600, h: 1200, caption: "Tiger feeding", alt: "Tiger lying in the shade and eating, looking towards the camera" },
      { file: "lion-portrait.webp", w: 1600, h: 1200, caption: "Young lion resting in the undergrowth", alt: "Close view of a young lion's face looking up, surrounded by green plants" },
      { file: "lions-pair.webp", w: 1600, h: 1200, caption: "Two young lions, one behind the other", alt: "Two young lions facing the camera, partly hidden by leaves" },
      { file: "lionesses.webp", w: 1600, h: 1200, caption: "Three lionesses at the forest edge", alt: "Three lionesses walking through dry golden grass beside trees" },
      { file: "lion-walking.webp", w: 1600, h: 1200, caption: "Young lion on the move", alt: "Young lion striding through dry grass in front of dark trees" }
    ] },
    { group: "Birds", perRow: 3, items: [
      { file: "sarus-crane-calling.webp", w: 1600, h: 1200, caption: "Sarus crane, bill open", alt: "Grey crane with a red head standing in tall grass with its bill open" },
      { file: "sarus-crane.webp", w: 1600, h: 1200, caption: "Sarus crane in tall grass", alt: "Grey crane with a red head standing in tall green grass" },
      { file: "indian-robin.webp", w: 1600, h: 1200, caption: "Indian robin in evening light", alt: "Small brown bird with a raised tail perched on a rock in orange light" },
      { file: "woolly-necked-storks.webp", w: 1600, h: 1200, caption: "Woolly-necked storks", alt: "Three dark storks with white necks standing on green grass" },
      { file: "woolly-necked-storks-feeding.webp", w: 1600, h: 1200, caption: "Woolly-necked storks feeding", alt: "Three dark storks with white necks, two with their heads lowered" },
      { file: "barn-owl-chicks.webp", w: 1600, h: 1200, caption: "Barn owl chicks", alt: "Three downy white owl chicks huddled together in a basket" }
    ] },
    { group: "Vultures", perRow: 4, items: [
      { file: "vulture-wings-spread.webp", w: 960, h: 720, caption: "Vulture with wings spread", alt: "Vulture standing on dry grass with both wings held open" },
      { file: "vultures-facing.webp", w: 960, h: 736, caption: "Vultures facing each other", alt: "Vultures standing apart on dry ground, facing each other" },
      { file: "vulture-on-ridge.webp", w: 960, h: 720, caption: "Vulture on a ridge", alt: "Single vulture standing upright on a grassy ridge against a pale sky" },
      { file: "vultures-in-tree.webp", w: 1600, h: 1200, caption: "Pair of vultures in a bare tree", alt: "Two vultures perched side by side on a leafless tree" },
      { file: "three-vultures.webp", w: 960, h: 710, caption: "Three vultures on open grassland", alt: "Three vultures spaced along a dry grassy ridge, one preening" },
      { file: "vulture-sunning.webp", w: 960, h: 720, caption: "Vulture opening its wings on a slope", alt: "Vulture with open wings on a dry slope, another at the edge of the picture" },
      { file: "vultures-below-hill.webp", w: 960, h: 720, caption: "Vultures resting below a hill", alt: "Four vultures resting on dry ground below a scrubby hill" }
    ] },
    { group: "Deer, mongoose and crocodile", perRow: 3, items: [
      { file: "spotted-deer.webp", w: 1600, h: 1200, caption: "Spotted deer with fawn", alt: "Spotted deer standing over its fawn among leafy branches" },
      { file: "mongoose.webp", w: 1600, h: 1200, caption: "Mongoose among fallen leaves", alt: "Mongoose lying on a roof covered with dry leaves" },
      { file: "mugger-crocodile.webp", w: 1600, h: 874, caption: "Mugger crocodile", alt: "Crocodile on dry ground with its jaws wide open" }
    ] },
    { group: "Sundews, plants that catch insects", perRow: 4, items: [
      { file: "sundew-cluster.webp", w: 1600, h: 1200, caption: "Sundews growing in a cluster", alt: "Several small red and green sundew rosettes on sandy soil, set on a large leaf" },
      { file: "sundew-close-up.webp", w: 1530, h: 1194, caption: "Sundew with sticky droplets", alt: "Sundew rosette with red hairs, each tipped with a clear droplet" },
      { file: "sundew-red.webp", w: 1024, h: 768, caption: "Bright red sundew", alt: "Bright red sundew rosette on sandy ground" },
      { file: "sundew-flower-stem.webp", w: 1600, h: 1200, caption: "Sundew with a curled flower stem", alt: "Sundew on a block of soil with a tall curled stem carrying red buds" }
    ] },
    { group: "Butterflies, flowers and caves", perRow: 4, items: [
      { file: "eggfly-butterfly.webp", w: 960, h: 720, caption: "Eggfly butterfly", alt: "Black butterfly with blue and white patches, wings spread" },
      { file: "eggfly-butterfly-stem.webp", w: 720, h: 960, caption: "Eggfly butterfly on a flowering stem", alt: "Black butterfly with blue and white patches on a thin green stem" },
      { file: "flame-lily.webp", w: 1600, h: 1200, caption: "Flame lily", alt: "Red and yellow flame lily flowers with a hill behind" },
      { file: "cave.webp", w: 720, h: 960, caption: "Rock formations inside a cave", alt: "Folded brown and cream rock formations on a cave wall" }
    ] },
    { group: "Trees and places", perRow: 2, items: [
      { file: "many-stemmed-tree.webp", w: 1200, h: 1600, caption: "An old tree with many trunks", alt: "Mossy conifer whose thick trunk divides into many tall upright stems" },
      { file: "red-bungalow.webp", w: 1600, h: 780, caption: "A red bungalow under a great tree", alt: "Red and white bungalow with a tiled roof, shaded by a large dark tree, with a white car outside" }
    ] }
  ],
  email: "",        // a public address only
  links: [{ label: "LinkedIn", url: "https://www.linkedin.com/in/shant-kumar-sharma-a0b09144/" }]
};
