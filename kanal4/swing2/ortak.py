"""Dubai verisi (OpenStreetMap, ODbL): yerel metre, Burj Khalifa ekseni = 0,0. x doğu, y kuzey."""
import json,math
from shapely.geometry import Polygon,LineString,Point
from shapely.ops import unary_union,polygonize,linemerge
V='/dev/shm/swing2/veri/'; LA,LO=25.19715,55.27411; KX=111320*math.cos(math.radians(LA)); KY=110775; MX,MY=4.,4.
def nk(p): return ((p['lon']-LO)*KX-MX,(p['lat']-LA)*KY-MY)
def oku(a): return json.load(open(V+a+'.json'))['elements']
def polys(g):
    if g.is_empty: return []
    return [g] if g.geom_type=='Polygon' else [q for q in getattr(g,'geoms',[]) if q.geom_type=='Polygon']
def alan(e):
    try:
        if e['type']=='way': p=[nk(q) for q in e['geometry']]; return Polygon(p).buffer(0) if len(p)>3 else Polygon()
        D=[LineString([nk(q) for q in m['geometry'] if q]) for m in e['members'] if m.get('role')!='inner' and len(m.get('geometry') or [])>1]; I=[LineString([nk(q) for q in m['geometry'] if q]) for m in e['members'] if m.get('role')=='inner' and len(m.get('geometry') or [])>1]
        d=unary_union(list(polygonize(unary_union(D)))) if D else Polygon(); i=unary_union(list(polygonize(unary_union(I)))) if I else Polygon(); return d.difference(i).buffer(0)
    except Exception: return Polygon()
def say(t,*k):
    for a in k:
        try: return float(str(t[a]).replace('m','').split()[0])
        except Exception: pass
def yuk(t,A):
    h=say(t,'height','building:height')
    if h: return h
    k=say(t,'building:levels')
    return k*3.5 if k else None
