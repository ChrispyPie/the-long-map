import json, math, sys
# Run once from the repo root on the original Natural Earth arc. osm.json = Overpass:
#   [out:json];way["waterway"="river"](34.2,39.8,35.6,41.3);out tags geom;
P='data/base.topo.json'
t=json.load(open(P))
sx,sy=t['transform']['scale'];tx,ty=t['transform']['translate']
def dec(a):
    x=y=0;o=[]
    for dx,dy in a: x+=dx;y+=dy;o.append([x,y])
    return o
def q2ll(p): return (p[0]*sx+tx,p[1]*sy+ty)
def ll2q(p): return [round((p[0]-tx)/sx), round((p[1]-ty)/sy)]
# OSM chain
E=[e for e in json.load(open('osm.json'))['elements'] if e['id']==693965070]   # the main channel
ways=[[(g['lon'],g['lat']) for g in e['geometry']] for e in E]
chain=ways.pop(0)
while ways:
    for i,w in enumerate(ways):
        if w[0]==chain[-1]: chain+=w[1:]
        elif w[-1]==chain[0]: chain=w[:-1]+chain
        elif w[-1]==chain[-1]: chain+=w[::-1][1:]
        elif w[0]==chain[0]: chain=w[::-1][:-1]+chain
        else: continue
        ways.pop(i); break
    else: sys.exit('cannot join %d'%len(ways))
if chain[0][0]>chain[-1][0]: chain=chain[::-1]   # upstream (west) first
print('osm chain', len(chain), chain[0], chain[-1])
A=dec(t['arcs'][282]); LL=[q2ll(p) for p in A]
i0=next(i for i,p in enumerate(LL) if p[0]>=40.05)
d=lambda a,b: math.hypot((a[0]-b[0])*math.cos(math.radians(35)), a[1]-b[1])
j0=min(range(len(chain)), key=lambda j: d(chain[j],LL[i0]))
j1=min(range(len(chain)), key=lambda j: d(chain[j],LL[-1]))
print('cut', i0, LL[i0], 'osm', j0, chain[j0], d(chain[j0],LL[i0])*111, 'km;', j1, chain[j1], d(chain[j1],LL[-1])*111,'km')
seg=chain[j0:j1+1]
def rdp(pts,eps):
    if len(pts)<3: return pts
    a,b=pts[0],pts[-1]; ax,ay=a; bx,by=b; L=math.hypot(bx-ax,by-ay) or 1e-12
    dm,im=0,0
    for i in range(1,len(pts)-1):
        x,y=pts[i]; dd=abs((bx-ax)*(ay-y)-(ax-x)*(by-ay))/L
        if dd>dm: dm,im=dd,i
    if dm>eps: return rdp(pts[:im+1],eps)[:-1]+rdp(pts[im:],eps)
    return [a,b]
seg=rdp(seg,0.0012)
newq=A[:i0]+[ll2q(p) for p in seg[1:-1]]+[A[-1]]
# drop repeats
out=[newq[0]]
for p in newq[1:]:
    if p!=out[-1]: out.append(p)
delta=[out[0]]+[[b[0]-a[0],b[1]-a[1]] for a,b in zip(out,out[1:])]
print('arc 282:', len(A),'->',len(out))
t['arcs'][282]=delta
for g in t['objects']['rivers']['geometries']:
    if g['properties']['name']=='Euphrates' and g['type']=='MultiLineString' and any(282 in p for p in g['arcs']):
        g['properties']['src']='ne+osm'
json.dump(t,open(P,'w'),separators=(',',':'))
