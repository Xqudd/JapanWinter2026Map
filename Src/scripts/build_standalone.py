from pathlib import Path
import json,sys
root=Path(__file__).resolve().parents[1]/'web'
html=(root/'index.html').read_text()
css=(root/'styles/shell.css').read_text()
js=(root/'js/app.js').read_text()
data={f:json.loads((root/'data'/f).read_text()) for f in ['itinerary.json','locations.json','routes.geojson','optional_spots.json']}
js=js.replace("await Promise.all(['itinerary.json','locations.json','routes.geojson','optional_spots.json'].map(f=>fetch('./data/'+f).then(r=>{if(!r.ok)throw Error(f);return r.json()})))","['itinerary.json','locations.json','routes.geojson','optional_spots.json'].map(f=>embedded[f])")
html=html.replace('<link rel="stylesheet" href="./styles/shell.css">','<style>'+css+'</style>').replace('<script defer src="./js/app.js"></script>','').replace('</body>','<script>const embedded='+json.dumps(data,ensure_ascii=False).replace('</','<\\/')+';'+js+'</script></body>')
for line in ['<link rel="manifest" href="./manifest.webmanifest">','<link rel="icon" href="./assets/icons/icon.svg">','<link rel="apple-touch-icon" href="./assets/icons/apple-touch-icon.png">']:html=html.replace(line,'')
html=html.replace('<script defer src="https://unpkg.com/maplibre-gl@4.7.1/dist/maplibre-gl.js"></script>','<script src="https://unpkg.com/maplibre-gl@4.7.1/dist/maplibre-gl.js"></script>')
Path(sys.argv[1] if len(sys.argv)>1 else 'JapanMap.html').write_text(html)
