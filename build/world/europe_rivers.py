"""Add major European rivers (Vistula, Elbe, Oder, Dnipro, Dniester, Seine, Thames, Tejo, Po) from Natural Earth 10m
rivers to data/base.topo.json so Central/Eastern/Western Europe chapters (1882, 1917, 1939+) show crisp rivers inside
the base layer's box without waiting for outer.topo.json. Follows build/world/rhine_base.py."""
import json, os

NE = os.environ.get('NE10', '/workspace/thelongmap/ne/ne_10m_rivers_lake_centerlines.geojson')
P = 'data/base.topo.json'
t = json.load(open(P))
sx, sy = t['transform']['scale']; tx, ty = t['transform']['translate']
q = lambda p: [round((p[0] - tx) / sx), round((p[1] - ty) / sy)]

WANT = {
    ('Vistula', 'River'): 'Vistula',
    ('Elbe', 'River'): 'Elbe',
    ('Labe', 'River'): 'Elbe',
    ('Oder', 'River'): 'Oder',
    ('Odra', 'River'): 'Oder',
    ('Dnipro', 'River'): 'Dnipro',
    ('Dniester', 'River'): 'Dniester',
    ('Seine', 'River'): 'Seine',
    ('Thames', 'River'): 'Thames',
    ('Tejo', 'River'): 'Tagus',
    ('Po', 'River'): 'Po',
    ('Donau', 'River'): 'Danube',
}
geoms = t['objects']['rivers']['geometries']
have = {g['properties'].get('name') for g in geoms}
added = 0
for f in json.load(open(NE))['features']:
    p = f['properties']; key = (p.get('name'), p.get('featurecla'))
    if key not in WANT: continue
    label = WANT[key]
    if label in have and label != 'Danube': continue
    g = f['geometry']; lines = g['coordinates'] if g['type'] == 'MultiLineString' else [g['coordinates']]
    arcs = []
    for line in lines:
        # keep every 2nd vertex on very dense 10m polylines so base.topo.json stays compact while Chaikin-smooth
        step = 2 if len(line) > 80 else 1
        pts = []
        for idx, c in enumerate(line):
            if idx % step != 0 and idx != len(line) - 1: continue
            v = q(c)
            if not pts or v != pts[-1]: pts.append(v)
        if len(pts) < 2: continue
        t['arcs'].append([pts[0]] + [[b[0] - a[0], b[1] - a[1]] for a, b in zip(pts, pts[1:])])
        arcs.append([len(t['arcs']) - 1])
    if arcs:
        geoms.append({'type': 'MultiLineString', 'arcs': arcs, 'properties': {'name': label, 'src': 'ne'}})
        added += 1
        print('added', key, '->', label, len(arcs), 'lines')
print('total added:', added)
before = os.path.getsize(P)
json.dump(t, open(P, 'w'), separators=(',', ':'))
after = os.path.getsize(P)
print(f'base.topo.json: {before} -> {after} bytes (+{after - before} bytes)')
