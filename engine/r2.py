import math, numpy as np, cairocffi as c
W,H,FPS=1920,1080,30
def rgb(x,h,a=1): x.set_source_rgba(int(h[0:2],16)/255,int(h[2:4],16)/255,int(h[4:6],16)/255,a)
def ell(x,cx,cy,rx,ry,col,rot=0,a=1):
    x.save();x.translate(cx,cy);x.rotate(rot);x.scale(max(rx,.5),max(ry,.5));x.new_sub_path();x.arc(0,0,1,0,6.2832);x.restore();rgb(x,col,a);x.fill()
def poly(x,pts,col,a=1):
    x.new_path();x.move_to(*pts[0])
    for p in pts[1:]: x.line_to(*p)
    x.close_path();rgb(x,col,a);x.fill()
def lerp(a,b,t): t=min(1,max(0,t));return a+(b-a)*t
def ease(t): t=min(1,max(0,t));return t*t*(3-2*t)
def _arc(x,cx,cy,r,a0,a1,col,w=4):
    x.set_line_width(w);x.set_line_cap(c.LINE_CAP_ROUND);rgb(x,col);x.new_sub_path();x.arc(cx,cy,r,a0,a1);x.stroke()
def mouth(x,mx,my,mood,talk=0):
    if talk: ell(x,mx,my,9,5+5*abs(math.sin(talk*18)),"5A1F1F");return
    if mood=="sad": _arc(x,mx,my+9,11,1.15*math.pi,1.85*math.pi,"2A1710")
    else: _arc(x,mx,my-7,12,.15*math.pi,.85*math.pi,"2A1710")
def eyes(x,ex,ey,sep,mood,T,r=1):
    if mood=="happy":
        for s in(-1,1): _arc(x,ex+s*sep,ey+4,11*r,1.1*math.pi,1.9*math.pi,"201010",5)
    else:
        h=13*r if (T%3.3)>.12 else 1
        for s in(-1,1): ell(x,ex+s*sep,ey,9*r,h,"201010");ell(x,ex+s*sep+3,ey-4,3,3,"FFFFFF") if h>2 else None
def fox(x,px,py,T,mood="ok",walk=0,dr=1,lean=0):
    b=abs(math.sin(T*9))*9 if walk else math.sin(T*2)*2
    x.save();x.translate(px,py);x.scale(dr,1);x.rotate(lean)
    ell(x,0,6,110,14,"5F8F47",0,.9)
    ell(x,-140,-45-b*.3,150,42,"E8782C",-.33+math.sin(T*2.5)*.05);ell(x,-262,-2,48,32,"FFF3E3",-.3+math.sin(T*2.5)*.05)
    for lx,ph in((-45,0),(-15,2),(30,1),(60,3)):
        lb=math.sin(T*9+ph*1.6)*10 if walk else 0
        ell(x,lx+lb,-22,15,34,"5A2E1A")
    ell(x,10,-80-b,102,72,"E8782C");ell(x,22,-84-b,46,58,"FFF3E3")
    hy=-205-b
    poly(x,[(-52,hy-35),(-48,hy-125),(8,hy-62)],"E8782C");poly(x,[(-40,hy-52),(-42,hy-105),(-8,hy-66)],"6B3A22")
    poly(x,[(92,hy-35),(88,hy-125),(32,hy-62)],"E8782C");poly(x,[(80,hy-52),(82,hy-105),(48,hy-66)],"6B3A22")
    ell(x,20,hy,98,68,"E8782C")
    poly(x,[(-76,hy+8),(116,hy+8),(20,hy+72)],"FFF3E3")
    ell(x,20,hy+22,17,12,"2A1710")
    eyes(x,20,hy-8,36,mood,T)
    mouth(x,20,hy+42,mood,0);x.restore()
def hedgehog(x,px,py,T,mood="ok",walk=0,dr=1):
    b=abs(math.sin(T*9))*6 if walk else 0
    x.save();x.translate(px,py);x.scale(dr,1)
    ell(x,0,4,105,13,"5F8F47",0,.9)
    for n in range(17):
        th=math.pi*(.85+n*.065);bx=-8+112*math.cos(th);by=-70-b+74*math.sin(th);ox=1.38*(bx+8);oy=1.38*(by+70+b)
        poly(x,[(bx-11,by-3),(bx+ox*.30+(-8+112*math.cos(th))*0,by+oy*.30),(bx+11,by+6)],"5A3A26")
    ell(x,-8,-70-b,112,74,"7B4F36")
    ell(x,40,-52-b,58,44,"E8C9A0");poly(x,[(85,-62-b),(148,-44-b),(85,-28-b)],"E8C9A0");ell(x,150,-44-b,13,12,"2A1710")
    ell(x,26,-92-b,17,21,"C79A6D")
    for ex in(46,82): _arc(x,ex,-52-b,11,1.1*math.pi,1.9*math.pi,"201010",5)
    mouth(x,86,-27-b,mood,0);x.restore()
SR=44100
def sfx(k):
    def tone(f0,f1,l,v):
        t=np.arange(int(SR*l))/SR;ph=2*np.pi*np.cumsum(np.linspace(f0,f1,len(t)))/SR
        return (np.sin(ph)+.2*np.sin(2*ph))*np.sin(np.pi*t/l)**.6*v
    gap=lambda l:np.zeros(int(SR*l))
    if k=="f": return tone(520,600,.12,.03)
    if k=="h": return tone(330,380,.12,.03)
    if k=="chirp": return np.concatenate([tone(2600,3300,.07,.1),gap(.05),tone(2900,2400,.09,.1)])
    if k=="steps": return np.concatenate([np.concatenate([tone(110,70,.07,.18),gap(.3)]) for _ in range(3)])
    if k=="sad": return tone(420,300,.7,.12)
    return gap(.1)
speech=voice()
