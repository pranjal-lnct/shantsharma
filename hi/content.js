/* Hindi text for the photo gallery. The photo list itself is in ../content.js */
PAGE.photos.forEach(g=>{ g.name=({
  "Shant": "शांत जी",
  "Tigers and lions": "बाघ और सिंह",
  "Birds": "पक्षी",
  "Vultures": "गिद्ध",
  "Deer, mongoose and crocodile": "चीतल, नेवला और मगर",
  "Sundews, plants that catch insects": "ड्रोसेरा, कीट पकड़ने वाले पौधे",
  "Butterflies, flowers and caves": "तितलियाँ, फूल और गुफाएँ"
})[g.group]||g.group; });
const CAPTIONS={
  "shant-on-horseback.webp": "घोड़े पर सवार शांत जी",
  "shant-wildlife-week.webp": "वन्यप्राणी सप्ताह, मध्य प्रदेश वन विभाग",
  "tiger-resting.webp": "अपने भोजन के पास विश्राम करता बाघ",
  "tiger-feeding.webp": "भोजन करता बाघ",
  "lion-portrait.webp": "झाड़ियों में विश्राम करता युवा सिंह",
  "lions-pair.webp": "दो युवा सिंह, एक के पीछे एक",
  "lionesses.webp": "वन के किनारे तीन सिंहनियाँ",
  "lion-walking.webp": "चलता हुआ युवा सिंह",
  "sarus-crane-calling.webp": "चोंच खोले सारस",
  "sarus-crane.webp": "लंबी घास में सारस",
  "indian-robin.webp": "शाम की रोशनी में कलचुरी (इंडियन रॉबिन)",
  "woolly-necked-storks.webp": "लगलग पक्षी",
  "woolly-necked-storks-feeding.webp": "भोजन खोजते लगलग",
  "barn-owl-chicks.webp": "उल्लू के बच्चे (बार्न आउल)",
  "vulture-wings-spread.webp": "पंख फैलाए गिद्ध",
  "vultures-facing.webp": "आमने-सामने खड़े गिद्ध",
  "vulture-on-ridge.webp": "टीले पर गिद्ध",
  "vultures-in-tree.webp": "सूखे पेड़ पर गिद्धों की जोड़ी",
  "three-vultures.webp": "खुले मैदान में तीन गिद्ध",
  "vulture-sunning.webp": "ढलान पर पंख खोलता गिद्ध",
  "vultures-below-hill.webp": "पहाड़ी के नीचे विश्राम करते गिद्ध",
  "spotted-deer.webp": "अपने बच्चे के साथ चीतल",
  "mongoose.webp": "सूखे पत्तों के बीच नेवला",
  "mugger-crocodile.webp": "मगर",
  "sundew-cluster.webp": "समूह में उगे ड्रोसेरा",
  "sundew-close-up.webp": "चिपचिपी बूँदों वाला ड्रोसेरा",
  "sundew-red.webp": "चटख लाल ड्रोसेरा",
  "sundew-flower-stem.webp": "मुड़े हुए पुष्प-तने वाला ड्रोसेरा",
  "eggfly-butterfly.webp": "एगफ्लाई तितली",
  "eggfly-butterfly-stem.webp": "फूलों की डंडी पर एगफ्लाई तितली",
  "flame-lily.webp": "कलिहारी",
  "cave.webp": "गुफा के भीतर चट्टानी आकृतियाँ"
};
PAGE.photos.forEach(g=>g.items.forEach(p=>{ if(CAPTIONS[p.file]) p.caption=p.alt=CAPTIONS[p.file]; }));
/* A story may carry titleHi, textHi and placeHi beside its English text */
PAGE.stories.forEach(s=>{ s.title=s.titleHi||s.title; s.text=s.textHi||s.text; s.place=s.placeHi||s.place; });
