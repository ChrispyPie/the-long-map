"""Add the Rhine (Alpine Rhine to the Waal mouth) and the Main from Natural Earth 10m rivers to data/base.topo.json.
The Rhineland towns of the 1096 massacres (Speyer, Worms, Mainz) sit inside the base layer's box, so the outer world
layer (which has the 50m Rhine) never loads there. Run once from the repo root, then build/world/build.sh (it erases
base rivers from the outer layer so the Rhine is not drawn twice). NE = path to ne_10m_rivers_lake_centerlines.geojson."""
import json, os
NE = os.environ.get('NE10', '/workspace/thelongmap/ne/ne_10m_rivers_lake_centerlines.geojson')
P = 'data/base.topo.json'
t = json.load(open(P)); sx, sy = t['transform']['scale']; tx, ty = t['transform']['translate']
q = lambda p: [round((p[0] - tx) / sx), round((p[1] - ty) / sy)]
WANT = {('Rhein', 'River'): 'Rhine', ('Rhin', 'River'): 'Rhine', ('Rhine', 'River'): 'Rhine', ('Waal', 'River'): 'Rhine', ('Main', 'River'): 'Main'}
geoms = t['objects']['rivers']['geometries']
assert not any(g['properties'].get('name') in ('Rhine', 'Main') for g in geoms), 'already added'
for f in json.load(open(NE))['features']:
    p = f['properties']; key = (p.get('name'), p.get('featurecla'))
    if key not in WANT: continue
    g = f['geometry']; lines = g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']]
    arcs = []
    for line in lines:
        pts = []
        for c in line:
            v = q(c)
            if not pts or v != pts[-1]: pts.append(v)
        if len(pts) < 2: continue
        t['arcs'].append([pts[0]] + [[b[0] - a[0], b[1] - a[1]] for a, b in zip(pts, pts[1:])])
        arcs.append([len(t['arcs']) - 1])
    geoms.append({'type': 'MultiLineString', 'arcs': arcs, 'properties': {'name': WANT[key], 'src': 'ne'}})
    print('added', key, len(arcs), 'lines')
json.dump(t, open(P, 'w'), separators=(',', ':'))
