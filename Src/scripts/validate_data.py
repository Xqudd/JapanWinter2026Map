import json, datetime as dt
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'web'/'data'
load=lambda n:json.loads((p/n).read_text())
days=load('itinerary.json')['days'];locations=load('locations.json');routes=load('routes.geojson')['features'];opts=load('optional_spots.json')
ids={a['id']:a for a in locations}
assert len(ids)==len(locations)
assert len(days)==31
assert [d['date'] for d in days]==[(dt.date(2026,12,11)+dt.timedelta(days=i)).isoformat() for i in range(31)]
for a in locations:
    x,y=a['coords'];assert -180<=x<=180 and -90<=y<=90
for n,d in enumerate(days,1):
    assert d['day']==n and d['stops']
    for s in d['stops']:
        assert s['place'] in ids and s['status'] in ['booked','planned','flexible']
for f in routes:
    a=f['properties'];assert 1<=a['day']<=31 and a['geometry_type']=='schematic';assert f['geometry']['coordinates']==[ids[a['from_id']]['coords'],ids[a['to_id']]['coords']]
for o in opts:assert o['place'] in ids
print(f'PASS: {len(days)} days, {len(ids)} places, {len(routes)} schematic routes')
