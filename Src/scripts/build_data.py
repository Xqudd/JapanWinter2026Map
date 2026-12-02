"""Build schematic routes with overnight flights and antimeridian-safe arcs."""
import json, math
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'web'/'data'
load=lambda n:json.loads((p/n).read_text())
days=load('itinerary.json')['days']
places={a['id']:a for a in load('locations.json')}
def segments(a,b):
    r=math.pi/180
    def xyz(p):
        x,y=[v*r for v in p]
        return [math.cos(y)*math.cos(x),math.cos(y)*math.sin(x),math.sin(y)]
    u,v=xyz(a),xyz(b)
    ang=math.acos(max(-1,min(1,sum(x*y for x,y in zip(u,v)))))
    if ang<1e-8:return [[a,b]]
    pts=[a]
    for i in range(1,64):
        t=i/64
        m=[(math.sin((1-t)*ang)*x+math.sin(t*ang)*y)/math.sin(ang) for x,y in zip(u,v)]
        pts.append([math.atan2(m[1],m[0])/r,math.atan2(m[2],math.hypot(m[0],m[1]))/r])
    pts.append(b)
    out=[[a]]
    for q,z in zip(pts,pts[1:]):
        if abs(z[0]-q[0])>180:
            edge=180 if q[0]>0 else -180
            un=z[0]+(360 if edge==180 else -360)
            lat=q[1]+(z[1]-q[1])*(edge-q[0])/(un-q[0])
            out[-1].append([edge,lat]);out.append([[-edge,lat],z])
        else:out[-1].append(z)
    return out
features=[]
for i,d in enumerate(days):
    for j,b in enumerate(d['stops']):
        a=d['stops'][j-1] if j else (days[i-1]['stops'][-1] if i else None)
        if not a or a['place']==b['place'] or (not j and b['mode']!='flight'):continue
        coords=[places[a['place']]['coords'],places[b['place']]['coords']]
        lines=segments(*coords) if b['mode']=='flight' else [coords]
        features.append(dict(type='Feature',properties=dict(day=d['day'],days=[d['day']] if j else [d['day']-1,d['day']],region=d['region'],mode=b['mode'],from_id=a['place'],to_id=b['place'],status=b['status'],geometry_type='schematic'),geometry=dict(type='LineString' if len(lines)==1 else 'MultiLineString',coordinates=lines[0] if len(lines)==1 else lines)))
(p/'routes.geojson').write_text(json.dumps(dict(type='FeatureCollection',features=features),ensure_ascii=False,indent=2)+'\n')
print(f'{len(days)} days, {len(places)} places, {len(features)} schematic legs')
