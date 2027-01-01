"""Placement plan for the five-slot board: P = {ref: (x, y, rot)}; checks courtyards and board edge."""
import xml.etree.ElementTree as E,pcbnew,json,itertools
S='/tmp/claude-1000/s/671589794688/scratchpad/'
FP='/nix/store/nv77cjyqlnbiy363q22a205a5qglr7kj-kicad-footprints-00895ad91d/share/kicad/footprints/';OWN='/home/lily/code/cyberwatch/hardware/lib/cyberwatch.pretty'
r=E.parse(S+'ds5/new.xml').getroot();fp={};role={}
for c in r.iter('comp'):
    ref=c.get('ref');fp[ref]=c.findtext('footprint');sp=c.find('sheetpath').get('names')
    if 'Small slot ' in sp: role[(int(sp.rstrip('/')[-1]),c.findtext('tstamps').split()[0])]=ref
byref={v:k for k,v in role.items()}
def R(slot,ref1):return role[(slot,byref[ref1][1])]
m=pcbnew.ToMM
old=pcbnew.LoadBoard('/home/lily/code/cyberwatch/hardware/watch/watch.kicad_pcb')
O={f.GetReference():(m(f.GetPosition().x),m(f.GetPosition().y),f.GetOrientationDegrees()) for f in old.GetFootprints()}
P={k:O[k] for k in O}
def sh(refs,dx,dy):
    for q in refs.split():P[q]=(O[q][0]+dx,O[q][1]+dy,O[q][2])
sh('U6 C10 C9 C11 R13 R21 R22 R23 R24 R25 R26',-8.5,0)
sh('J1 SW1 SW2 SW3 U1 R1 R2',8.5,0)
sh('J4 C14 C15 U7 U8 R27 R28 R29 R30 R31 R32',0,18)
P.update(J2=(125.5,118.2,-90),U5=(114.5,121.4,0),C8=(111.7,121.4,180),R17=(86.45,111,90),R18=(87.5,111,90),
 R14=(91,107,0),R15=(91,106,0),R16=(91,105,0),SW4=(81,89.5,0),H5=(88.5,140.9,0),H6=(111.5,140.9,0),
 TP1=(108.4,150.6,0),TP2=(110.7,150.6,0),TP3=(108.4,152.9,0),TP4=(110.7,152.9,0),
 U11=(97,103.4,0),C20=(97,98.6,0),R38=(94,98.6,0),U12=(115,93,0),C21=(118.1,87.9,0),R39=(112,98,0),R40=(112,99,0),
 D1=(116.2,81.4,0),Q1=(116.3,85.6,0),R35=(111.5,80.7,0),R36=(107.5,84,0),
 U13=(81.95,82.4,0),R37=(90.5,80.6,0),C19=(87.85,80.6,0))
# control block of each small slot: bus switch, power switch, series resistors
def block(s,x,y):
    P[R(s,'U101')]=(x+4.0,y+2.85,0)
    for i,q in enumerate(['R113','R101','R102','R103','R104','R105','R106']):P[R(s,q)]=(x+.75+i*1.06,y+6.65,90)
    P[R(s,'C103')]=(x+6.86,y-.55,0)
    P[R(s,'U102')]=(x+3.25,y+9.45,0);P[R(s,'C104')]=(x+.6,y+8.98,-90)
    for i,q in enumerate(['R115','R114']):P[R(s,q)]=(x+6.45,y+9.0+i*1.05,0)
SLOT={3:(75.75,133.4,-90),1:(76.6,150.25,0),2:(123.4,150.25,0),4:(124.25,133.4,90)}
for s,x in((3,83.0),(1,91.4),(2,99.8),(4,108.2)):block(s,x,124.9)
for s,p in SLOT.items():P[R(s,'J101')]=p
PU=['R107','R108','R109','R110','R111','R112']
for s,k,xe,xp in((1,1,84.65,86.75),(2,-1,115.4,113.4)):
    P[R(s,'U103')]=(xe,153.5,0);P[R(s,'U104')]=(xe,150.35,0)
    for i,q in enumerate(PU):P[R(s,q)]=(xp,149.4+i*1.04,0)
    P[R(s,'C101')]=(85.3 if k>0 else 114.75,146.9,0);P[R(s,'C102')]=(87.85 if k>0 else 112.2,146.9,0)
for s,k in((3,1),(4,-1)):
    X=lambda d:100-k*(31-d)
    P[R(s,'U103')]=(X(2.2 if k>0 else 2.2),141.9,90);P[R(s,'U104')]=(X(5.35),141.9,90)
    for i,q in enumerate(PU):P[R(s,q)]=(X(7.55+i*1.05),141.9,90)
    P[R(s,'C102')]=(X(1.6),125.55,0);P[R(s,'C101')]=(X(4.15),125.55,0)
def cy(ref):
    l,n=fp[ref].split(':');f=pcbnew.FootprintLoad(OWN if l=='cyberwatch' else FP+l+'.pretty',n) if ref in fp else None
    x,y,a=P[ref];f.SetPosition(pcbnew.VECTOR2I_MM(x,y));f.SetOrientationDegrees(a);f.BuildCourtyardCaches()
    return f
if __name__=='__main__':
    fp.update({h:'MountingHole:MountingHole_2.2mm_M2' for h in('H1','H2','H3','H4','H5','H6')})
    miss=set(fp)-set(P);print('missing',miss)
    F={k:cy(k) for k in P if k in fp};C={k:f.GetCourtyard(pcbnew.F_CrtYd) for k,f in F.items()}
    ar=0
    for a,b in itertools.combinations(sorted(C),2):
        if C[a].BBox().Intersects(C[b].BBox()):
            i=pcbnew.SHAPE_POLY_SET(C[a]);i.BooleanIntersection(C[b])
            if i.Area()/1e12>.005:print('OVERLAP',a,b,round(i.Area()/1e12,2))
    for k,f in F.items():
        for p in f.Pads():
            q=p.GetBoundingBox();e=[m(q.GetLeft())-69,m(q.GetTop())-79,131-m(q.GetRight()),157-m(q.GetBottom())]
            if min(e)<.5:print('EDGE',k,p.GetNumber(),[round(v,2) for v in e])
    json.dump({'P':P,'role':[[s,u,v] for (s,u),v in role.items()]},open(S+'five/plan.json','w'))
    G={'#c9b8ee':'J5 J6 J7 J101','#a894e0':'J4','#9ecbf0':'U6','#f2b5a0':'J1 J2 U1 U2 U3 U5 L1','#a9dbb0':'U13 D1 Q1 R35 R36 R37 C19','#cfcfcf':'SW1 SW2 SW3 SW4 J3 H1 H2 H3 H4 H5 H6'}
    cl={q:c for c,v in G.items() for q in v.split()}
    N={'U6':'ESP32 module','J4':'FULL SLOT','J101':'small slot 1','J7':'small slot 2','J5':'small slot 3','J6':'small slot 4','J1':'USB','J2':'battery plug','J3':'display plug','U13':'IR in','D1':'IR out','SW1':'1','SW2':'2','SW3':'3','SW4':'reset','U2':'charger','U3':'3.3V','U11':'I2C switch','U12':'slot control','U9':'motion','U10':'clock'}
    o=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="52 70 96 104" width="1536" height="1664" font-family="sans-serif"><rect x="52" y="70" width="96" height="104" fill="#fff"/>']
    for x,y,w,h in((61,125.9,12,15),(127,125.9,12,15),(69.1,152,15,12),(115.9,152,15,12),(85,152,30,16)):o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#f3effc" stroke="#8a78c8" stroke-width=".15" stroke-dasharray=".8 .5"/>')
    o.append('<rect x="69" y="79" width="62" height="78" rx="2" fill="#eef5ee" stroke="#222" stroke-width=".2"/>')
    o.append('<rect x="69" y="79" width="4.5" height="45.8" fill="#d9ecfb"/><text transform="translate(71.8,118) rotate(-90)" font-size="1.5" text-anchor="middle">antenna strip</text>')
    for k,c in C.items():
        b=c.BBox();x,y,w,h=m(b.GetLeft()),m(b.GetTop()),m(b.GetWidth()),m(b.GetHeight())
        if k=='U6':x,y,w,h=69.4,94.3,19.9,15.4
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{cl.get(k,"#f4e3bd")}" stroke="#555" stroke-width=".06"/>')
        if k in N:o.append(f'<text x="{x+w/2}" y="{y+h/2+.45}" font-size="{min(1.6,1.75*w/len(N[k]))}" text-anchor="middle">{N[k]}</text>')
    o.append('<rect x="75" y="87" width="44.5" height="51" fill="none" stroke="#c0392b" stroke-width=".3" stroke-dasharray="1.4 .8"/><text x="97" y="112.6" font-size="1.7" text-anchor="middle" fill="#c0392b">battery area 44 x 51 mm</text>')
    o.append('<text x="100" y="73" font-size="2.2" text-anchor="middle">Seen from behind (the side facing your chest). Board 62 x 78 mm.</text><text x="100" y="77" font-size="1.6" text-anchor="middle">top, lanyard end</text>')
    for x,y,t in((66.5,133,'shard'),(133.5,133,'shard'),(76.6,161,'shard'),(123.4,161,'shard'),(100,163,'wide shard, up to 30 mm')):o.append(f'<text x="{x}" y="{y}" font-size="1.6" text-anchor="middle" fill="#5b48a0">{t}</text>')
    open(S+'five/plan.svg','w').write(''.join(o)+'</svg>')
