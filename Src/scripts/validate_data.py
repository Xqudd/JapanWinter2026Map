import json, datetime as dt
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'web'/'data'
load=lambda n:json.loads((p/n).read_text())
days=load('itinerary.json')['days'];locations=load('locations.json');routes=load('routes.geojson')['features'];opts=load('optional_spots.json')
ids={a['id']:a for a in locations}
assert len(ids)==len(locations) and len(days)==31
assert [d['date'] for d in days]==[(dt.date(2026,12,11)+dt.timedelta(days=i)).isoformat() for i in range(31)]
for a in locations:
    x,y=a['coords'];assert -180<=x<=180 and -90<=y<=90
for n,d in enumerate(days,1):
    assert d['day']==n and d['stops']
    for s in d['stops']:assert s['place'] in ids and s['status'] in ['booked','planned','flexible']
for f in routes:
    a=f['properties'];assert 1<=a['day']<=31 and a['geometry_type']=='schematic'
    lines=[f['geometry']['coordinates']] if f['geometry']['type']=='LineString' else f['geometry']['coordinates']
    assert lines[0][0]==ids[a['from_id']]['coords'] and lines[-1][-1]==ids[a['to_id']]['coords']
    assert all(abs(x[0]-y[0])<=180 for line in lines for x,y in zip(line,line[1:]))
    assert all(1<=n<=31 for n in a['days'])
assert any(f['properties']['from_id']=='atl' and f['properties']['to_id']=='hnd' and f['properties']['days']==[1,2] and f['geometry']['type']=='MultiLineString' for f in routes)
assert any(f['properties']['from_id']=='atl' and f['properties']['to_id']=='jax' and f['properties']['days']==[30,31] for f in routes)
assert all(o['place'] in ids for o in opts)
print(f'PASS: {len(days)} days, {len(ids)} places, {len(routes)} schematic routes; overnight flights checked')
