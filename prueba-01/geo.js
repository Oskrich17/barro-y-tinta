const V=process.argv[2],t=require(V+'/topojson-client'),fs=require('fs');
const a=require(V+'/world-atlas/countries-10m.json'),b=require(V+'/world-atlas/land-110m.json');
const ids=new Set(['724','620','250','504','012','020','826','372','380','056','442','756','276']);
const f=t.feature(a,a.objects.countries).features.filter(x=>ids.has(x.id));
fs.writeFileSync('lib/geo.js','const GEO='+JSON.stringify({iberia:{type:'FeatureCollection',features:f},land:t.feature(b,b.objects.land)}));
