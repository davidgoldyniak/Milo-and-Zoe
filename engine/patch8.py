import re
s=open('long8.py').read()
a=s.index("S=[");b=s.index("# narration")
story=open('story_ep8.py').read()
s=s[:a]+story+s[b:]
# bear drawing
bear_code='''
def bear(x,px,py,T,talk=0,eyes=1,dr=1):
    x.save();x.translate(px,py);x.scale(dr,1);b=math.sin(T*2)*3
    ell(x,0,-100,125,135,"6B4A32");ell(x,12,-92,82,100,"A67C52")
    for s_ in (-1,1): ell(x,s_*62,-18,48,32,"5A3C27")
    ell(x,-98,-120,32,70,"5A3C27",.25);ell(x,98,-120,32,70,"5A3C27",-.25)
    for s_ in (-1,1): ell(x,s_*62,-300+b,26,26,"6B4A32");ell(x,s_*62,-300+b,14,14,"A67C52")
    ell(x,0,-250+b,92,82,"6B4A32");ell(x,0,-228+b,50,36,"C9A37A")
    ell(x,0,-240+b,15,10,"20130A")
    for s_ in (-1,1):
        if eyes: ell(x,s_*34,-272+b,8,10 if (T%3.3)>.14 else 1,"101010")
        else:
            x.set_line_width(5);rgb(x,"101010");x.new_sub_path();x.arc(s_*34,-272+b,10,.15*math.pi,.85*math.pi);x.stroke()
    if talk: ell(x,0,-212+b,15,9+6*talk,"5A1F1A")
    else:
        x.set_line_width(4);rgb(x,"3A2418");x.new_sub_path();x.arc(0,-236+b,16,.2*math.pi,.8*math.pi);x.stroke()
    x.restore()
def den(x,px,py,bed,door):
    ell(x,px,py-130,270,210,"7C7F86");ell(x,px,py-250,200,60,"F4F8FB");ell(x,px-170,py-190,70,40,"F4F8FB");ell(x,px+190,py-170,70,38,"F4F8FB")
    ell(x,px,py-55,150,115,"2A1E18")
    if bed>0:
        for n in range(int(26*bed)):
            lx=px-120+(n*53)%240;ly=py-10-(n*17)%34
            ell(x,lx,ly,34,12,["D99A2B","C8642D","B5892B","6FA050"][n%4],(n%5-2)*.2)
        if bed>.7: ell(x,px,py-12,100,20,"FFFFFF")
    for n in range(int(14*door)):
        u=n/13;ang=math.pi*(1.05+.9*u);bx=px+155*math.cos(ang);by=py-55+120*math.sin(ang)
        x.set_line_width(10);rgb(x,"3F7A4F");x.move_to(bx,by);x.line_to(bx+(px-bx)*.55,by+(py-60-by)*.55);x.stroke()
        for q in (.3,.5):
            ell(x,bx+(px-bx)*q,by+(py-60-by)*q,16,6,"3F7A4F",ang)
    if door>0: ell(x,px,py-190,150*door,24,"F4F8FB")
def sleepbear(x,px,py,T):
    ell(x,px,py-45,110,55,"6B4A32");ell(x,px-70,py-38,44,38,"6B4A32");ell(x,px-90,py-28,22,14,"C9A37A")
    for s_ in (-1,1): pass
    ell(x,px-70,py-60,12,12,"6B4A32")
    x.set_line_width(4);rgb(x,"101010");x.new_sub_path();x.arc(px-70,py-48,8,.15*math.pi,.85*math.pi);x.stroke()
    x.select_font_face("DejaVu Sans",c.FONT_SLANT_NORMAL,c.FONT_WEIGHT_BOLD)
    for n in range(3):
        p=(T*.3+n/3)%1;x.set_font_size(34+p*40);rgb(x,"FFFFFF",1-p);x.move_to(px-20+p*120,py-110-p*220);x.show_text("z")
'''
s=s.replace("def draw_long0(x,sc,t,d,T):",bear_code+"def draw_long0(x,sc,t,d,T):")
bear_act='''    elif a in("bear","bearsad"):
        F(420,850,"sad" if a=="bearsad" else "ok");M(730,855,"sad" if a=="bearsad" else "ok");pip(x,570,720+math.sin(T*3)*10,T,"sad" if a=="bearsad" else "ok",k=1.1)
        bear(x,1330,905,T,talk("bear")>0,1,-1)
    elif a.startswith("bearden"):
        lv=int(a[7]);dx=1620
        bed=0 if lv==0 else (min(1,t/(d*.8)) if lv==1 and S.index(sc) in(18,19) else 1)
        door=0 if lv<2 else (min(.8,t/(d*.8)*.8) if lv==2 and S.index(sc)==24 else .8)
        den(x,dx,880,bed,door)
        F(420,850,"happy" if lv>=2 else "ok");M(730,855,"happy" if lv>=2 else "ok");pip(x,570,640+math.sin(T*3)*30,T,fly=1,k=1.0)
        if lv==3: sleepbear(x,dx,860,T)
        elif lv==2 and S.index(sc)==26: bear(x,lerp(1050,1500,min(1,t/6)),905,T,0,1,-1 if t<6 else 1) if False else bear(x,1110,905,T,talk("bear")>0,1,-1)
        else: bear(x,1110,905,T,talk("bear")>0,1,-1)
'''
s=s.replace('    elif a=="pipin":',bear_act+'    elif a=="pipin":')
# overlay
old=s[s.index('    if a in("sit","end") and i>=33:'):s.index('    if a in("sit","end") and i>=999:')]
new='''    if a in("sit","end") and i>=DENFROM:
        den(x,1650,880,1,.8);sleepbear(x,1650,860,T)
'''
s=s.replace(old,new)
s=s.replace("        if k==\"snore\": return noise(1.3,60,.12,14)","        if k==\"snore\": return noise(1.3,60,.12,14)\n        if k==\"bear\": return np.concatenate([tone(150,110,.5,.3,.5),gap(.1),tone(130,100,.6,.3,.5)])")
s=s.replace("# narration","DENFROM=30\n# narration",1)
open('long8.py','w').write(s)
