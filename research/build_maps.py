"""Draws the four map bases as inline SVG from OpenStreetMap / Natural Earth geometry."""
import json, math, sys
G=sys.argv[1]
W=720
def view(lon0,lon1,lat0,lat1):
    k=math.cos(math.radians((lat0+lat1)/2)); s=W/((lon1-lon0)*k); H=round((lat1-lat0)*s)
    return dict(H=H,f=lambda lon,lat:(round((lon-lon0)*k*s,1),round((lat1-lat)*s,1)),b=(lon0,lon1,lat0,lat1))
def path(v,pts,close=False,tol=1.0):
    out=[];last=None
    for lo,la in pts:
        p=v['f'](lo,la)
        if last is None or abs(p[0]-last[0])+abs(p[1]-last[1])>=tol or (lo,la)==pts[-1]: out.append(p);last=p
    if len(out)<2: return ''
    return 'M'+'L'.join(f'{x:g} {y:g}' for x,y in out)+('Z' if close else '')
def inside(v,pts,m=.3):
    a,b,c,d=v['b'];dx=(b-a)*m;dy=(d-c)*m
    return any(a-dx<=x<=b+dx and c-dy<=y<=d+dy for x,y in pts)
def P(d,c): return f'<path class="{c}" d="{d}"/>' if d else ''
osm=lambda e:[(g['lon'],g['lat']) for g in e['geometry'] if g]
def svg(v,body): return f'<svg viewBox="0 0 {W} {v["H"]}" preserveAspectRatio="none" aria-hidden="true">{body}</svg>'
out={}
# town
v=view(21.0745,21.1005,50.8560,50.8668); T=json.load(open(G+'/town.json'))['elements']
wood=stream=minor=major=ghetto=''
for e in T:
    t=e['tags']
    if 'geometry' not in e: continue
    g=osm(e)
    if not inside(v,g,.05): continue
    if t.get('natural')=='wood' or t.get('landuse')=='forest': wood+=path(v,g,True)
    elif 'waterway' in t: stream+=path(v,g)
    elif t.get('highway') in('service','track'): continue
    elif t.get('highway')=='secondary' or t.get('name') in('Rynek','Kielecka','Opatowska','Świętokrzyska'): major+=path(v,g,tol=.5)
    else: minor+=path(v,g)
    if t.get('name')=='Strażacka' or (t.get('name')=='Opatowska' and 'highway' in t): 
        gg=[p for p in g if p[0]<21.0945]
        if len(gg)>1: ghetto+=path(v,gg,tol=.3)
out['town']=dict(H=v['H'],svg=svg(v,P(wood,'wood')+P(stream,'water')+P(ghetto,'zone')+P(minor,'minor')+P(major,'major')),pts={k:v['f'](lo,la) for k,(lo,la) in dict(square=(21.0908,50.8641),cemetery=(21.0884929,50.8583831),fire=(21.08878,50.85907),ghetto=(21.0928,50.8638),round=(21.0789,50.8604)).items()})
# region
v=view(20.55,21.50,50.71,51.16); R=json.load(open(G+'/region.json'))['elements']
park=road=riv=''
for e in R:
    t=e['tags']
    if e['type']=='relation':
        for m in e.get('members',[]):
            if m.get('geometry') and m.get('role')=='outer':
                g=[(q['lon'],q['lat']) for q in m['geometry'] if q]; park+=path(v,g,g[0]==g[-1])
    elif 'waterway' in t: riv+=path(v,osm(e),tol=2)
    elif 'highway' in t: road+=path(v,osm(e),tol=2)
C=dict(nowa=(21.0908,50.8641),kielce=(20.63274,50.87434),opatow=(21.42382,50.80176),lagow=(21.08398,50.77548),bodzentyn=(20.95823,50.9408),suchedniow=(20.84969,51.04655),starachowice=(21.07613,51.05188),bieliny=(20.93705,50.84923),skarzysko=(20.86788,51.11843))
f=v['f']; rt='M'+'L'.join('%g %g'%f(*C[k]) for k in('nowa','bodzentyn','suchedniow'))+'L%g %g'%(f(20.93,51.16))
out['region']=dict(H=v['H'],svg=svg(v,P(park,'wood')+P(riv,'water')+P(road,'minor')+P(rt,'route')),pts={k:f(*c) for k,c in C.items()})
# poland
v=view(13.6,24.6,48.9,55.0); N=json.load(open(G+'/ne_50m_admin_0_countries.geojson'))['features']
def polys(f):
    g=f['geometry']; return [p[0] for p in (g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']])]
land=pl=''
for c in N:
    for r in polys(c):
        r=[tuple(x[:2]) for x in r]
        if inside(v,r,.15) or c['properties']['ADM0_A3'] in('DEU','UKR','BLR','RUS'):
            if not inside(v,r,.15): continue
            a,b,cc,d=v['b']; r=[(min(max(x,a-3),b+3),min(max(y,cc-2),d+2)) for x,y in r]
            if c['properties']['ADM0_A3']=='POL': pl+=path(v,r,True)
            else: land+=path(v,r,True,2)
C=dict(nowa=(21.0908,50.8641),krakow=(19.93685,50.06194),kielce=(20.63274,50.87434),treblinka=(22.05406,52.63509),auschwitz=(19.17129,50.0389),plock=(19.70086,52.54645),wyszogrod=(20.1913,52.38837)); f=v['f']
rt='M%g %gL%g %gL%g %g'%(*f(21.0908,50.8641),*f(20.84969,51.04655),*f(22.05406,52.63509))
out['poland']=dict(H=v['H'],svg=svg(v,P(land,'land')+P(pl,'home')+P(rt,'route')),pts={k:f(*c) for k,c in C.items()})
# voyage
v=view(-126,32,22,66); land=''
for c in json.load(open(G+'/ne_110m_land.geojson'))['features']:
    for r in polys(c):
        r=[tuple(x[:2]) for x in r]
        if inside(v,r,.02):
            r=[(min(max(x,-140),45),min(max(y,15),75)) for x,y in r]; land+=path(v,r,True,2)
C=dict(nowa=(21.0908,50.8641),hamburg=(9.99,53.55),ellis=(-74.04,40.699),toronto=(-79.38,43.65),la=(-118.24,34.05)); f=v['f']
h,e,n,t,l=(f(*C[k]) for k in('hamburg','ellis','nowa','toronto','la'))
rt='M%g %gL%g %gQ%g %g %g %gL%g %gL%g %g'%(*n,*h,(h[0]+e[0])/2,min(h[1],e[1])-30,*e,*t,*l)
out['voyage']=dict(H=v['H'],svg=svg(v,P(land,'land')+P(rt,'route')),pts={k:f(*c) for k,c in C.items()})
json.dump(out,open('research/maps.json','w'))
for k,x in out.items(): print(k,x['H'],len(x['svg']),x['pts'])
