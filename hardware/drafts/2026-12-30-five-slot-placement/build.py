"""Build the five-slot board on the scratch copy: new outline, new parts from the netlist, planned positions, no tracks."""
import sys,pcbnew,xml.etree.ElementTree as E
sys.path.insert(0,'/tmp/claude-1000/s/671589794688/scratchpad/five')
import plan
B=plan.S+'five/prj/watch/watch.kicad_pcb';b=pcbnew.LoadBoard(B);mm=pcbnew.FromMM;V=pcbnew.VECTOR2I_MM
for t in list(b.GetTracks()):b.Delete(t)
for d in list(b.GetDrawings()):
    print('drawing',d.GetClass(),d.GetLayerName(),d.GetText() if hasattr(d,'GetText') else '')
    if d.GetLayer()==pcbnew.Edge_Cuts:b.Delete(d)
L,T,R,Bt,rad=69,79,131,157,2
def add(shape,*p):
    s=pcbnew.PCB_SHAPE(b,shape);s.SetLayer(pcbnew.Edge_Cuts);s.SetWidth(mm(.05))
    if shape==pcbnew.SHAPE_T_SEGMENT:s.SetStart(V(*p[0]));s.SetEnd(V(*p[1]))
    else:s.SetArcGeometry(V(*p[0]),V(*p[1]),V(*p[2]))
    b.Add(s)
q=rad*(1-2**-.5)
for p in(((L+rad,T),(R-rad,T)),((R,T+rad),(R,Bt-rad)),((R-rad,Bt),(L+rad,Bt)),((L,Bt-rad),(L,T+rad))):add(pcbnew.SHAPE_T_SEGMENT,*p)
for p in(((L,T+rad),(L+q,T+q),(L+rad,T)),((R-rad,T),(R-q,T+q),(R,T+rad)),((R,Bt-rad),(R-q,Bt-q),(R-rad,Bt)),((L+rad,Bt),(L+q,Bt-q),(L,Bt-rad))):add(pcbnew.SHAPE_T_ARC,*p)
for z in b.Zones():
    if z.GetBoundingBox().GetWidth()>mm(30):
        o=z.Outline();o.RemoveAllContours();o.NewOutline()
        for x,y in((L+.35,T+.35),(R-.35,T+.35),(R-.35,Bt-.35),(L+.35,Bt-.35)):o.Append(mm(x),mm(y))
        z.HatchBorder()
nets={}
for n in plan.r.iter('net'):
    ni=b.FindNet(n.get('name'))
    if ni is None:ni=pcbnew.NETINFO_ITEM(b,n.get('name'));b.Add(ni)
    for a in n.iter('node'):nets[(a.get('ref'),a.get('pin'))]=ni
have={f.GetReference():f for f in b.GetFootprints()};new=0
for c in plan.r.iter('comp'):
    ref=c.get('ref');f=have.get(ref)
    if f is None:
        l,n=c.findtext('footprint').split(':')
        f=pcbnew.FootprintLoad(plan.OWN if l=='cyberwatch' else plan.FP+l+'.pretty',n);f.SetFPID(pcbnew.LIB_ID(l,n));f.SetReference(ref)
        sp=c.find('sheetpath');f.SetPath(pcbnew.KIID_PATH(sp.get('tstamps')+c.findtext('tstamps').split()[0]))
        f.SetSheetname(sp.get('names'));pr={p.get('name'):p.get('value') for p in c.iter('property')};f.SetSheetfile(pr.get('Sheetfile',''))
        f.Reference().SetVisible(False);f.Value().SetVisible(False);b.Add(f);have[ref]=f;new+=1
    f.SetValue(c.findtext('value'))
    for x in c.iter('field'):
        if x.get('name')=='LCSC':f.SetField('LCSC',x.text or '');f.GetField('LCSC').SetVisible(False)
        if x.get('name')=='Datasheet':f.SetField('Datasheet',x.text or '')
        if x.get('name')=='Description':f.SetField('Description',x.text or '')
    for p in f.Pads():
        ni=nets.get((ref,p.GetNumber()))
        if ni is not None:p.SetNet(ni)
        elif p.GetNetname():print('pad without net',ref,p.GetNumber(),p.GetNetname());p.SetNetCode(0)
for k,(x,y,a) in plan.P.items():
    f=have[k];f.SetPosition(V(x,y));f.SetOrientationDegrees(a)
TXT={'GND':(108.2,154.6),'TX':(108.4,149),'RX':(110.7,149),'3V3':(110.9,154.6),'RST':(81,89.5),'SHARD':(100,142.5),'BAT':(118,115.3),'1':(126.2,83.4),'2':(126.2,89.5),'3':(126.2,96),'cyberwatch v1':(100,81.5),'+':(119.3,117.2),'-':(119.3,119.2)}
for d in b.GetDrawings():
    if hasattr(d,'GetText'):d.SetPosition(V(*TXT[d.GetText()]))
for t,p in{'S1':(86.2,144.8),'S2':(113.8,144.8),'S3':(78.5,125.5),'S4':(121.5,125.5)}.items():
    d=pcbnew.PCB_TEXT(b);d.SetText(t);d.SetLayer(pcbnew.F_SilkS);d.SetTextSize(V(1,1));d.SetTextThickness(mm(.15));d.SetPosition(V(*p));b.Add(d)
b.BuildConnectivity();pcbnew.ZONE_FILLER(b).Fill(b.Zones());pcbnew.SaveBoard(B,b);print('new parts',new,'total',len(have))
