"""Regenerate schematic route connections from editable trip JSON."""
import json
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'web'/'data'
load=lambda n:json.loads((p/n).read_text())
days=load('itinerary.json')['days']
places={a['id']:a for a in load('locations.json')}
features=[]
for d in days:
    for a,b in zip(d['stops'],d['stops'][1:]):
        if a['place']==b['place']: continue
        features.append(dict(type='Feature',properties=dict(day=d['day'],region=d['region'],mode=b['mode'],from_id=a['place'],to_id=b['place'],status=b['status'],geometry_type='schematic'),geometry=dict(type='LineString',coordinates=[places[a['place']]['coords'],places[b['place']]['coords']])))
(p/'routes.geojson').write_text(json.dumps(dict(type='FeatureCollection',features=features),ensure_ascii=False,indent=2)+'\n')
print(f'{len(days)} days, {len(places)} places, {len(features)} schematic legs')
