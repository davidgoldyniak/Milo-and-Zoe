import math, sys, os, subprocess, wave, numpy as np, pickle
src=open('r2.py').read(); exec(src[:src.index('SR=44100')])
SR=44100
# scene: (setting, action, "sentence|sentence", sounds[(t,kind)])
S=[('snow','title','Zoe and Milo, and the Little Snowman.',[(1,'chirp')]),
('snow','wake','Snow had fallen softly all night long.|Zoe and Milo woke up to a white and sparkling meadow.',[(3,'f'),(6,'h')]),
('snow','walk','Milo wore his warm red scarf, wrapped twice around his neck.|Pip rode on his back, puffed up like a little blue ball.',[(1,'steps'),(5,'peep'),(8,'h')]),
('snow','walk','“It is so quiet,” sighed Pip. “I wish we had a friend to watch the snow with us.”|“Then let us make one,” said Zoe. “Let us build a snowman!”',[(1,'peep'),(6,'f')]),
('snow','walk','“A snowman?” said Milo. “How do we start?”|“We roll a little snowball,” said Zoe, “and it grows as it rolls.”',[(1,'h'),(6,'f')]),
('snow','walk','“But a friend needs a face,” said Pip, “and arms, and a nose.”|“Then we must go and look for them,” said Milo.',[(1,'peep'),(6,'h')]),
('snowforest','walk','They went into the snowy forest, step by crunchy step.|The fir trees wore thick white coats.',[(1,'steps'),(5,'wind')]),
('snowforest','walk','Under a tree, Zoe found two long, bendy sticks.|“These will make perfect arms,” she said.',[(1,'f'),(5,'steps')]),
('snowforest','walk','Milo found some smooth, dark pebbles beside a frozen stream.|“These will be his eyes and his smile,” he said.',[(1,'h'),(5,'h')]),
('snowforest','walk','“Now we only need a nose,” said Pip.|“Bruno the beaver keeps carrots in his winter store,” said Zoe.',[(1,'peep'),(5,'f')]),
('snowforest','owl','A soft voice drifted down from a branch above. “Hoo, hoo.”|It was the wise old owl, blinking her big, kind eyes.',[(1,'hoot'),(5,'hoot')]),
('snowforest','owl','“A good snowman starts with a big, round bottom,” she said.|“Pack the snow tightly, and do not rush.”',[(1,'hoot'),(5,'hoot')]),
('snowforest','owl','“And remember,” said the owl, “a friend made with love will always feel warm.”|Zoe and Milo thanked her and hurried back to the meadow.',[(1,'hoot'),(6,'f')]),
('snow','slide','On the way, they found a little hill.|Zoe slid down on her tummy, and Milo rolled down like a ball.',[(1,'f'),(4,'h'),(7,'peep')]),
('snow','walk','At the bottom, they laughed until their noses were pink.|Then they went on, with the sticks and the pebbles.',[(1,'h'),(5,'steps')]),
('snow','walk','Bruno the beaver was already waiting in the meadow.|“I heard you need a carrot,” he said, with a big smile.',[(1,'beaver'),(6,'beaver')]),
('snow','snowman','They rolled a small snowball across the snow.|It grew bigger, and bigger, and bigger.',[(1,'steps'),(5,'h')]),
('snow','snowman','Bruno helped them roll a second one, and a third.|They stacked them up, tall and round.',[(1,'beaver'),(5,'steps')]),
('snow','snowman','Milo pressed in two shiny pebble eyes.|Zoe made a curved little smile.',[(1,'h'),(5,'f')]),
('snow','snowman','Pip pushed in the carrot nose, right in the middle.|Bruno fixed the stick arms on each side.',[(1,'peep'),(5,'beaver')]),
('snow','snowman','The snowman looked at them, and the friends cheered.|“Hello, Flurry,” said Zoe. “That is your name!”',[(1,'f'),(5,'twinkle')]),
('snow','snowman','But Milo looked at the snowman and frowned a little.|“He has no scarf,” said Milo. “His neck will be cold.”',[(1,'h'),(5,'sad')]),
('snow','snowman','Milo unwrapped his own red scarf, round and round.|“Here you are, Flurry,” he said. “Now you are cozy too.”',[(1,'h'),(5,'twinkle')]),
('snow','sit','“That was very kind,” said Zoe softly.|“But now you do not have a scarf,” said Pip.',[(1,'f'),(5,'peep')]),
('snow','sit','“I do not mind,” said Milo. “Making a friend warm made me feel warm inside.”|Bruno gave a happy nod and went home to his lodge.',[(1,'h'),(5,'beaver')]),
('snowdusk','sit','The sun slipped low, and the sky turned pink and blue.|The air grew chilly, and Milo shivered a tiny bit.',[(2,'wind'),(6,'h')]),
('snowdusk','sit','Zoe noticed, and she moved a little closer.|She wrapped her big, fluffy tail around Milo.',[(1,'f'),(5,'twinkle')]),
('snowdusk','sit','Pip hopped over and snuggled between them.|Now nobody was cold at all.',[(1,'peep'),(5,'h')]),
('snowdusk','sit','“A scarf keeps one friend warm,” said Zoe.|“But sharing keeps everyone warm.”',[(1,'f'),(5,'twinkle')]),
('snownight','sit','Soon the evening turned into a soft winter night.|Little snowflakes danced down from the sky.',[(2,'wind'),(6,'twinkle')]),
('snownight','sit','Flurry stood proudly in the moonlight, wearing his red scarf.|His pebble smile seemed to shine.',[(2,'twinkle'),(6,'wind')]),
('snownight','sit','Far away, the owl hooted a gentle goodnight.|The whole meadow was calm and still.',[(2,'hoot'),(6,'twinkle')]),
('snownight','sit','“Tomorrow, we will visit Flurry again,” said Milo.|“And we will sing him a little song,” giggled Pip.',[(1,'h'),(5,'peep')]),
('snownight','sit','The stars came out, one by one, above the snowy hills.|Pip tucked his head under his wing.',[(2,'twinkle'),(6,'peep')]),
('snownight','end','Goodnight, Flurry. Goodnight, Zoe and Milo.|Goodnight, little meadow. Sleep tight.',[(4,'twinkle'),(6,'hoot'),(8,'twinkle')]),
]
DENFROM=999
SNOWFROM=[n for n,s_ in enumerate(S) if s_[1]=="snowman"][-1]+1
# narration
if os.path.exists("long9/sp.pkl"): speech=pickle.load(open("long9/sp.pkl","rb"))
else:
    from kokoro_onnx import Kokoro
    k=Kokoro("/home/claude/tts/kokoro-v1.0.onnx","/home/claude/tts/voices-v1.0.bin");speech=[]
    for sc in S:
        parts=[]
        for l in sc[2].split("|"):
            a,sr=k.create(l,voice="af_heart",speed=.86,lang="en-us")
            parts.append(np.interp(np.arange(int(len(a)*SR/sr))*sr/SR,np.arange(len(a)),a).astype(np.float32))
        speech.append(parts)
    pickle.dump(speech,open("long9/sp.pkl","wb"))
DUR=[];CAP=[]
for sc,p in zip(S,speech):
    at=.7;c_=[]
    for l,a in zip(sc[2].split("|"),p): c_.append((at,l));at+=len(a)/SR+.8
    CAP.append(c_);DUR.append(max(8,math.ceil((at+.9)*2)/2))
start=np.concatenate([[0],np.cumsum(DUR)])
# characters
def pip(x,px,py,T,mood="ok",k=1,d=1,fly=0,col="5B9BD5"):
    x.save();x.translate(px,py);x.scale(k*d,k);f=math.sin(T*16)*34 if fly else math.sin(T*3)*4
    ell(x,0,0,34,30,col);ell(x,6,10,20,17,"DCEEFF");ell(x,10,-32,25,24,col);poly(x,[(30,-36),(55,-28),(30,-21)],"F2A93B")
    poly(x,[(-22,-2),(-45,f),(8,6)],"3F76B0");poly(x,[(-28,4),(-58,-6),(-55,16)],col)
    for ex in (6,24): ell(x,ex,-38,5,7 if (T%2.9)>.12 else 1,"101010")
    if mood=="sad": ell(x,4,-24+(T*30)%18,3,5,"7FC8FF")
    for lx in (-8,10): x.set_line_width(4);rgb(x,"F2A93B");x.move_to(lx,28);x.line_to(lx,42);x.stroke()
    x.restore()
def beaver(x,px,py,T,talk=0):
    ell(x,px-75,py-5,55,22,"4A3020",-.3+math.sin(T*5)*.2);ell(x,px,py-55,60,70,"8B5E3C");ell(x,px,py-40,38,45,"C79A6D")
    b=math.sin(T*3)*4
    for s in (-1,1): ell(x,px+s*42,py-170+b,16,18,"8B5E3C")
    ell(x,px,py-135+b,58,50,"8B5E3C");ell(x,px,py-118+b,36,24,"C79A6D")
    for s in (-1,1): ell(x,px+s*22,py-150+b,7,9,"20130A")
    ell(x,px,py-128+b,13,9,"20130A");x.rectangle(px-11,py-110+b,22,18+talk*6);rgb(x,"FFFFFF");x.fill()
def owl(x,px,py,T):
    poly(x,[(px-200,py+75),(px+320,py+50),(px+320,py+75),(px-200,py+95)],"5A3A22")
    ell(x,px,py,75,90,"8A6B4F");ell(x,px,py+25,48,55,"D9C3A0")
    for s in (-1,1):
        poly(x,[(px+s*65,py-55),(px+s*68,py-118),(px+s*18,py-82)],"8A6B4F");ell(x,px+s*30,py-35,30,30,"FFF4E0")
        ell(x,px+s*30,py-35,13,13 if (T%4)>.18 else 2,"20130A");ell(x,px+s*70,py+10,22,55,"6E5238",-s*.25-s*.06*math.sin(T*2))
    poly(x,[(px-12,py-15),(px+12,py-15),(px,py+12)],"F2A93B")
def heart(x,hx,hy):
    ell(x,hx-10,hy,14,14,"E2557B");ell(x,hx+10,hy,14,14,"E2557B");poly(x,[(hx-23,hy+5),(hx+23,hy+5),(hx,hy+32)],"E2557B")
SKY={"meadow":("8CCBF2","FCEECC","A9CF86","7FB25E"),"forest":("9ED0E8","DDEFD5","7FAE6C","649A50"),"river":("8CCBF2","E6F6FF","A9CF86","7FB25E"),
 "dusk":("7A5BA8","FFB270","8A8A66","6B7F4A"),"night":("0E1540","33406F","2E4A50","27402F"),"hill":("7FC0F0","FFE6C4","B5C98A","8DA862"),"snow":("B5CFE4","E9F1F8","F1F6FA","E3ECF4"),"snowforest":("A9C3DA","DCE8F2","E6EEF5","D6E2ED"),"snowriver":("B5CFE4","E9F1F8","F1F6FA","E3ECF4"),"snowdusk":("8D7FB5","FFC9A8","E9E2EE","D9D3E6"),"snownight":("0E1540","33406F","9FB0C8","8A9BB4"),"rain":("9AA8B7","D2D9DF","8EBB7A","79A565"),"rainbow":("8CCBF2","FCEECC","A9CF86","7FB25E"),"pond":("8CCBF2","FCEECC","A9CF86","7FB25E"),"top":("FFB98A","FFF0C9","A9CF86","7FB25E")}
SNOW=[False]
def pine(x,px,by,k,col):
    x.rectangle(px-10*k,by-30*k,20*k,45*k);rgb(x,"6B4423");x.fill()
    for j in range(3):
        L=(px-110*k+j*20*k,by-20*k-j*90*k);T_=(px,by-200*k-j*100*k);R=(px+110*k-j*20*k,by-20*k-j*90*k);poly(x,[L,T_,R],col)
        if SNOW[0]: f=.5;poly(x,[T_,(T_[0]+(L[0]-T_[0])*f,T_[1]+(L[1]-T_[1])*f),(T_[0]+(R[0]-T_[0])*f,T_[1]+(R[1]-T_[1])*f)],"F4F8FB")
def scenery(x,st,T,sc):
    snow=st.startswith("snow");SNOW[0]=snow;top,bot,hill,gr=SKY[st];g=c.LinearGradient(0,0,0,800)
    for o,h in ((0,top),(1,bot)): g.add_color_stop_rgb(o,*[int(h[i:i+2],16)/255 for i in (0,2,4)])
    x.set_source(g);x.paint();night=st in("night","snownight")
    if night:
        for n in range(90): r=2+1.6*abs(math.sin(T*1.5+n));ell(x,(n*613)%1920,(n*277)%560,r,r,"FFF6C8")
        ell(x,1650,160,75,75,"F5F0CC");ell(x,1625,145,62,62,"14204A")
    else:
        sy=560 if st in("dusk","snowdusk") else 170
        x.save();x.translate(220,sy);x.rotate(T*.25)
        for n in range(12): x.rotate(math.pi/6);poly(x,[(100,-12),(160+15*math.sin(T*3+n%2*3),0),(100,12)],"FFD966")
        x.restore();ell(x,220,sy,88,88,"FFD966")
        for n,(cx,cy,k,v) in enumerate([(300,120,1,30),(900,230,.7,20),(1500,90,1.2,40),(2000,260,.85,26)]):
            px=(cx+v*T*(6 if sc=="wind" else 1))%2400-240
            for dx,dy,r in [(0,0,60),(65,15,48),(-65,18,44),(20,-30,48)]: ell(x,px+dx*k,cy+dy*k,r*k,r*.75*k,"FFD9C0" if st in("dusk","snowdusk") else "FFFFFF")
    off=T*70 if sc=="walk" else 0
    for n in range(4): ell(x,(n*760-off*.3)%3040-560,940,700,300+(n%2)*50,hill)
    pc="1F3A38" if night else "4F8A5B"
    n_=14 if st in("forest","snowforest") else 7
    for n in range(n_): pine(x,(n*(2400/n_)+(n*97)%110-off*.6)%2400-240,765,.6+((n*37)%10)/18,pc)
    x.rectangle(0,800,W,280);rgb(x,gr);x.fill()
    for n in range(70): ell(x,((n*397)%1960-off)%1960-20,830+(n*131)%240,5,12,"1F3525" if (night and not snow) else "D3DEE9" if snow else "5F9445",.3+(math.sin(T*2+n)*.15))
    if st in("meadow","forest","hill","top","rainbow","pond"):
        for n in range(14):
            px=((n*293)%2000-off)%2000-40;py=825+(n*71)%55
            if st=="forest": x.rectangle(px-6,py-22,12,26);rgb(x,"F4E9D0");x.fill();ell(x,px,py-24,22,14,"D7453A");ell(x,px-6,py-28,4,4,"FFFFFF")
            else:
                for a_ in range(5): ell(x,px+10*math.cos(a_*1.26+T*.4),py+10*math.sin(a_*1.26+T*.4),7,7,["FFFFFF","F7A8C4","FFE066"][n%3])
                ell(x,px,py,6,6,"F2A93B")
def river(x,T,ice=False):
    poly(x,[(760,800),(1180,800),(1300,1080),(640,1080)],"CFE8F5" if ice else "4FA3D9")
    for n in range(22):
        px=700+(n*173+(0 if ice else T*90))%540;py=815+(n*47)%250;x.set_line_width(5);rgb(x,"FFFFFF" if ice else "CDEBFA",.8)
        if ice: x.move_to(px,py);x.line_to(px+35,py-6);x.line_to(px+60,py+8)
        else: x.move_to(px,py);x.curve_to(px+15,py-9,px+30,py+9,px+45,py)
        x.stroke()
def bridge(x,n):
    for i in range(int(n)):
        ell(x,700+i*52,862,30,11,"8B5A2B",.05);ell(x,700+i*52,884,30,10,"6F451F",-.04)
SH=[False]
def frog(x,px,py,T,mood="ok",talk=0):
    ell(x,px,857,85,12,"5F8F47")
    for sg in (-1,1): ell(x,px+sg*55,py-12,24,17,"5CA83F",sg*.5);ell(x,px+sg*40,py-2,28,10,"5CA83F")
    ell(x,px,py-42,62,46,"6BBF4A");ell(x,px,py-26,40,28,"D6F0B0")
    for sg in (-1,1):
        ell(x,px+sg*28,py-84,22,22,"6BBF4A");ell(x,px+sg*28,py-86,14,14,"FFFFFF");ell(x,px+sg*28,py-86,7,9 if (T%3.1)>.12 else 1,"101010");ell(x,px+sg*40,py-38,9,6,"F29BB4")
    x.set_line_width(5);rgb(x,"2A5A20");x.new_sub_path()
    if mood=="sad": x.arc(px,py-24,16,1.2*math.pi,1.8*math.pi)
    else: x.arc(px,py-50,22,.15*math.pi,.85*math.pi)
    x.stroke()
def mushroom(x,px):
    x.rectangle(px-55,520,110,340);rgb(x,"F4E9D0");x.fill()
    ell(x,px,520,350,140,"D7453A")
    for dx,dy,r in [(-220,490,34),(-80,430,40),(90,455,32),(230,500,30),(10,540,26)]: ell(x,px+dx,dy,r,r*.8,"FFFFFF")
def weather(x,st,T,layer):
    if st=="rain":
        if layer==0:
            for n in range(9): ell(x,(n*290+T*25)%2300-150,70+(n%3)*50,270,95,"7F8B99")
        for n in range(70 if layer==0 else 26):
            x0=(n*211+layer*97+T*120)%1980;y0=((n*137+layer*53)+T*(900+(n%5)*80))%1200-60
            if layer==1 and SH[0] and 620<x0<1300: continue
            x.set_line_width(3 if layer==0 else 4);rgb(x,"E4F0FA",.7);x.move_to(x0,y0);x.line_to(x0-14,y0+42);x.stroke()
    if st=="rainbow" and layer==0:
        x.save();x.rectangle(0,0,W,830);x.clip()
        for i,col in enumerate(["E5484D","F2994A","F2C94C","6FCF97","56CCF2","5B7FDE","9B6FD6"]):
            x.new_sub_path();x.arc(960,1000,780-i*28,math.pi,2*math.pi);x.set_line_width(30);rgb(x,col,.55);x.stroke()
        x.restore()
    if st=="pond" and layer==0:
        ell(x,1450,965,400,85,"5BA9D6");ell(x,1450,960,380,72,"7CC1E6")
        for n,(px,py) in enumerate([(1250,950),(1400,985),(1560,950),(1680,990),(1330,935)]):
            ell(x,px,py,48,14,"4F9A4A");
            if n%2==0: ell(x,px+10,py-10,10,10,"F29BB4")
        for n in range(5): x.set_line_width(3);rgb(x,"FFFFFF",.5);x.new_sub_path();x.arc(1500+n*40,1000,30+((T*20+n*14)%40),0,6.29);x.stroke()
def lodge(x,prog):
    ell(x,1520,820,300,175,"7A4E2A")
    for n in range(12): x.set_line_width(7);rgb(x,"5A3A20");x.move_to(1250+n*45,860);x.line_to(1280+n*40,690+abs(n-6)*14);x.stroke()
    ell(x,1520,740,290,115,"F4F8FB");ell(x,1340,850,62,80,"2A1A12")
    if prog>0: ell(x,1340,852,125*prog+6,108*prog+6,"DCE7F1");ell(x,1340,848,120*prog,104*prog,"FFFFFF")
def snowman(x,px,py,k,parts,T):
    c=[(py-95,95),(py-215,70),(py-308,50)]
    for n,(cy,r) in enumerate(c):
        sz=min(1,max(0,k-n))
        if sz>0: ell(x,px+4,cy+5,r*sz,r*sz,"C9D9E8");ell(x,px,cy,r*sz,r*sz,"FFFFFF")
    if k>=3:
        hy=c[2][0]
        if parts>=3:
            for sg in (-1,1): x.set_line_width(9);rgb(x,"6B4423");x.move_to(px+sg*58,c[1][0]);x.line_to(px+sg*150,c[1][0]-60+sg*10);x.stroke()
        for dy in (-25,5,35): ell(x,px,c[1][0]+dy,7,7,"2A2A2A")
        if parts>=1:
            ell(x,px-18,hy-8,6,6,"2A2A2A");ell(x,px+18,hy-8,6,6,"2A2A2A")
            for n_ in (-3,-2,-1,0,1,2,3): ell(x,px+n_*9,hy+22+n_*n_*1.1,3,3,"2A2A2A")
        if parts>=2: poly(x,[(px,hy+2),(px+58,hy+12),(px,hy+20)],"F28A2E")
        if parts>=4:
            ell(x,px,hy+52,52,13,"D7352F");poly(x,[(px+20,hy+56),(px+48,hy+56),(px+56,hy+118),(px+28,hy+118)],"D7352F")
def flakes(x,st,T,layer):
    if not st.startswith("snow"): return
    for n in range(90 if layer==0 else 22):
        px=((n*173+layer*61)%1980+math.sin(T*.8+n)*45)%1980-30;py=((n*97+layer*131)%1150+T*(70+(n%5)*22)*(1 if layer==0 else 1.7))%1150-40
        r=(2.5+(n%4))*(1 if layer==0 else 2.2);x.new_sub_path();x.arc(px,py,r,0,6.29);rgb(x,"FFFFFF",.9);x.fill()

def star5(x,cx,cy,R,col,rot=0):
    pts=[]
    for n in range(10):
        r=R if n%2==0 else R*.45;an=rot-math.pi/2+n*math.pi/5;pts.append((cx+r*math.cos(an),cy+r*math.sin(an)))
    poly(x,pts,col)
ORN=[(-75,-50),(60,-55),(-30,-90),(30,-110),(-55,-150),(40,-160),(-10,-190),(-35,-240),(30,-250),(0,-300),(-18,-330)]
def xtree(x,px,by,k,deco,lights,T):
    pine(x,px,by,k,"3F7A4F")
    n_=int(len(ORN)*deco)
    for n,(ox,oy) in enumerate(ORN[:n_]):
        qx,qy=px+ox*k,by+oy*k
        if lights>0:
            g=lights*(.7+.3*math.sin(T*3+n*1.3));x.arc(qx,qy,30*k*g,0,6.29);rgb(x,["FFE08A","FF9E9E","9EE0FF"][n%3],.28*lights);x.fill()
        if n%3==1: ell(x,qx,qy,9*k,13*k,"8B5A2B");ell(x,qx,qy-4*k,6*k,5*k,"A8794A")
        elif n%3==2: poly(x,[(qx-5*k,qy-14*k),(qx+5*k,qy-14*k),(qx,qy+16*k)],"DCEFFF")
        else: ell(x,qx,qy,10*k,10*k,"D7352F");ell(x,qx-3*k,qy-3*k,3*k,3*k,"FFB0A8")
def gift(x,gx,gy,w,h,col,rb,glow=0):
    x.rectangle(gx-w/2,gy-h,w,h);rgb(x,col);x.fill()
    x.rectangle(gx-6,gy-h,12,h);rgb(x,rb);x.fill();x.rectangle(gx-w/2,gy-h/2-6,w,12);rgb(x,rb);x.fill()
    ell(x,gx-12,gy-h-8,14,9,rb,-.4);ell(x,gx+12,gy-h-8,14,9,rb,.4)
def starglow(x,sx,sy,R,g,T):
    gg=g*(.9+.1*math.sin(T*3))
    for r_,al in ((R*5,.10),(R*3.2,.16),(R*2,.26)): x.arc(sx,sy,r_*gg,0,6.29);rgb(x,"FFE98A",al*g);x.fill()
    star5(x,sx,sy,R,"FFD84A",math.sin(T*1.5)*.08)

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
def draw_long0(x,sc,t,d,T):
    st,a=sc[0],sc[1]
    scenery(x,st,T,a);flakes(x,st,T,0);weather(x,st,T,0)
    talk=lambda k: t if any(kk==k and 0<=t-s0<.6 for s0,kk in sc[3]) else 0
    global NOW
    def F(px,py,mood="ok",walk=0,dr=1,lean=0):
        mouth_k[0]=talk("f");fox(x,px,py,T,mood,walk,dr,lean)
    def M(px,py,mood="ok",walk=0,dr=1): mouth_k[0]=talk("h");hedgehog(x,px,py,T,mood,walk,dr)
    if st in("river","snowriver"):
        river(x,T,st=="snowriver")
        bridge(x, 0 if st=="snowriver" or a in("arrive","cry","beaver") else min(11,t*1.5) if a=="build" else 11)
    if a in("title","party"):
        F(700,850,"happy");M(1100,855,"happy",dr=-1);pip(x,920,600+math.sin(T*3)*40,T,fly=1,k=1.5)
        for n in range(8): heart(x,500+n*130+math.sin(T+n)*30,560-((T*60+n*90)%400))
    elif a=="wake":
        F(lerp(400,1100,t/d*1.6)+math.sin(t*2)*60,850-abs(math.sin(t*3))*80,"happy",1);M(lerp(150,800,t/d*1.6),855,"happy",1)
    elif a=="wind":
        F(1100,850,"sad",lean=-.08+math.sin(t*9)*.03);M(700,855,"sad")
        for n in range(60): ell(x,(n*211+T*700)%2100-90,(n*97)%800+80+math.sin(T*5+n)*40,16,8,["D99A2B","C8642D","6FA050"][n%3],T*6+n)
    elif a=="fall":
        k=ease((t-1)/3);bx,by=lerp(1600,960,k)+math.sin(t*7)*90*(1-k),-80+910*k*k
        F(450,850);M(1450,855,dr=-1)
        x.save();x.translate(bx,by);x.rotate((1-k)*t*7);pip(x,0,0,T,k=1.3,fly=t<4);x.restore()
        for n in range(30): ell(x,850+(n*37)%230,880-(n*13)%45,24,11,["D99A2B","C8642D","B5892B"][n%3],n)
    elif a in("meet","think","cry") and st in("meadow","snow","rain"):
        F(560,850,"sad" if a=="cry" else "ok");M(1350,855,"sad" if a=="cry" else "happy" if a=="meet" else "ok",dr=-1)
        pip(x,960,810,T,"sad" if a=="cry" else "ok",k=1.5)
        if a=="think":
            for i,(bx,by,r) in enumerate([(1030,700,14),(1070,640,24),(1210,480,150)]): ell(x,bx,by,r*(1.35 if i==2 else 1),r,"FFFFFF")
            if t>4:
                for bx,by,r in [(1190,510,80),(1270,440,48),(1310,425,20),(1245,400,20)]: ell(x,bx,by,r,r*.85,"8D8F96")
    elif a=="walk":
        M(720,855,"happy" if st!="hill" else "ok",1);pip(x,700,728+math.sin(t*10)*5,T,k=1);F(1180,850,"ok",1)
    elif a=="arrive":
        F(lerp(-200,520,t/5),850,walk=t<5);M(lerp(-450,270,t/5),855,walk=t<5);pip(x,lerp(-470,250,t/5),728,T)
    elif a=="cry":
        F(520,850,"sad");M(270,855,"sad");pip(x,250,728,T,"sad")
    elif a=="beaver":
        F(520,850,"happy" if t>4 else "ok");M(270,855);pip(x,250,728,T)
        by=lerp(1180,900,(t-.3)/1) if st and t<d else 900
        beaver(x,975,by if sc[2].startswith("Just") else 900,T,talk("beaver")>0 or sc[2].startswith("“A"))
        for n in range(10): ell(x,880+n*20,895+math.sin(T*6+n)*8,26,10,"CDEBFA")
    elif a=="build":
        F(420+math.sin(t*1.8)*150,850,"happy",1,1 if math.cos(t*1.8)>0 else -1);M(230+math.sin(t*2.3)*90,855,"happy",1)
        pip(x,640,520+math.sin(T*4)*40,T,fly=1);beaver(x,1420,870,T)
        for n in range(3):
            if (t*2+n)%2<1: heart(x,620+n*40,440-n*60)
        x.save();x.translate(420+math.sin(t*1.8)*150,720);ell(x,0,0,120,14,"8B5A2B",.1);x.restore()
    elif a=="cross":
        k=t/(d-1);fx=lerp(520,1620,k);mx=lerp(270,1370,k);F(fx,850,"happy",k<1);M(mx,855,"ok",k<1);pip(x,mx-20,728,T);beaver(x,200,930,T)
    elif a=="wave":
        beaver(x,480,900,T,0);F(1420,850,"happy",dr=-1);M(1680,855,"happy",dr=-1);pip(x,1680,720+math.sin(T*6)*12,T,fly=1)
        if t>6:
            for n in range(14): u=t-6;ell(x,480+(n-7)*26*u,890-u*240+u*u*130+(n%3)*20,9,13,"BDE6FA")
    elif a in("sit","sleep","fire","owl","end"):
        sl=a in("sleep","end") and (a=="end" or t>4)
        F(640,850,"happy" if sl or a=="fire" else "sad" if a=="sit" and st=="night" and sc[2].startswith("Night") else "ok")
        M(1010,855,"happy" if sl or a in("fire","sit") else "ok",dr=-1);pip(x,850,810,T,"sad" if sc[2].startswith("Night") else "ok",k=1.2)
        if a=="owl": owl(x,1250 if st.startswith("snow") else 1500,420,T)
        if a=="fire" or sl:
            for n in range(45 if a=="fire" else 14):
                px=(n*431)%1900+math.sin(T*.8+n)*60;py=880-((n*149)%500)*min(1,t/3 if a=="fire" else 1)+math.cos(T+n*2)*40
                gl=.6+.4*math.sin(T*4+n);x.arc(px,py,18*gl,0,6.29);rgb(x,"FFF27A",.25);x.fill();ell(x,px,py,5,5,"FFFBB0")
        if sl:
            x.select_font_face("DejaVu Sans",c.FONT_SLANT_NORMAL,c.FONT_WEIGHT_BOLD)
            for n in range(3):
                p=(T*.35+n/3)%1;x.set_font_size(34+p*40);rgb(x,"FFFFFF",1-p);x.move_to(900+p*150,700-p*250);x.show_text("z")
    elif a.startswith("xmas"):
        lv=int(a[4]);tx=1500;ty=830;kk=1.5
        F(520,850,"happy" if lv>=3 else "ok");M(830,855,"happy" if lv>=3 else "ok",dr=1)
        deco=0 if lv==0 else (min(1,t/(d*.8)) if lv==1 and sc[2].startswith("They hung") else 1)
        lights=0 if lv<3 else (min(1,t/3) if lv==3 else 1)
        xtree(x,tx,ty,kk,deco,lights,T)
        if lv==4:
            for gx,gy,w,h,c1,c2 in [(tx-230,890,78,64,"D7352F","FFE066"),(tx+190,895,84,70,"3F8F5A","FFFFFF"),(tx+300,885,60,52,"5B7FDE","FFE066")]: gift(x,gx,gy,w,h,c1,c2)
        if lv==2:
            u=ease(t/(d*.75));sx=lerp(980,tx,u);sy=lerp(560,ty-kk*400-8,u)
            pip(x,sx-45,sy+30,T,fly=u<1,k=1.0)
            if u>=1: starglow(x,tx,ty-kk*400-8,38,.5,T)
            else: star5(x,sx,sy,34,"FFD84A",T*2)
        else:
            if lv==1: pip(x,960,560+math.sin(T*3)*30,T,fly=1)
            elif lv==0: pip(x,960,600+math.sin(T*3)*30,T,fly=1)
            else: pip(x,1100,640+math.sin(T*3)*30,T,fly=1,k=1.0)
            if lv>=3: starglow(x,tx,ty-kk*400-8,38,lights,T)
            elif lv==1 and t>d*.65: star5(x,920,760,26,"FFD84A",0)
    elif a in("starfind","starget"):
        gx=1560;gy=840
        for n_,(bx,rx,ry) in enumerate([(gx,170,60),(gx-120,110,40),(gx+130,100,38)]): ell(x,bx,gy+30,rx,ry,"EAF2FA");ell(x,bx,gy+20,rx*.95,ry*.8,"FFFFFF")
        if a=="starfind":
            k_=min(1,t/(d-1));F(lerp(150,800,k_),850,"ok",k_<1);M(lerp(-120,520,k_),855,"ok",k_<1);pip(x,lerp(0,1200,k_),620+math.sin(T*3)*20,T,fly=1)
            starglow(x,gx,gy-30,34,.4+.6*min(1,t/4),T)
        else:
            F(900,850,"happy");M(1230,855,"happy");pip(x,1050,640,T,fly=1)
            starglow(x,1230+ (0 if t<3 else 0),700,34,.9,T) if t<d*.55 else starglow(x,1230+70,760,30,.8,T)
    elif a in("bear","bearsad"):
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
    elif a=="pipin":
        k=ease(t/4);F(560,850,"ok");M(1350,855,"ok",dr=-1);pip(x,lerp(2100,960,k),lerp(150,800,k)+math.sin(T*3)*(1-k)*40,T,"ok",k=1.5,fly=t<4)
    elif a=="idle":
        F(520,850,"ok");M(270,855,"ok");pip(x,250,728,T)
    elif a=="slide":
        k=min(1,t/(d-1));fx=lerp(150,1650,k);mx=lerp(-120,1400,k)
        F(fx,850,"happy",0,1,.15*math.sin(t*3))
        x.save();x.translate(mx,812);x.rotate(t*9*(k<1));x.translate(-mx,-812);M(mx,855,"happy");x.restore()
        pip(x,lerp(0,1500,k),520+math.sin(T*4)*40,T,fly=1)
    elif a in("lodge","dig","free"):
        i_=S.index(sc);pr={15:(1,1),16:(1,1),17:(1,.55),18:(.55,0),19:(0,0),20:(0,0),21:(0,0)}[i_];prog=lerp(pr[0],pr[1],t/d)
        lodge(x,prog)
        if a=="lodge": F(520,850,"ok");M(270,855,"ok");pip(x,250,728,T,"sad" if i_==16 else "ok")
        elif a=="dig":
            F(820+math.sin(t*6)*18,850,"happy",0,1,.18+.06*math.sin(t*6));M(1040+math.sin(t*6+1)*10,855,"happy")
            pip(x,1180,560+math.sin(T*4)*35,T,fly=1)
            for n in range(14): u=(t*1.2+n/14)%1;ell(x,1250-u*260+n*3,830-math.sin(u*3.14)*200,12,9,"FFFFFF")
        else:
            beaver(x,1380,900,T,talk("beaver")>0);F(700,850,"happy");M(980,855,"happy");pip(x,1150,600+math.sin(T*3)*30,T,fly=1)
    elif a=="snowman":
        i_=S.index(sc);j_=i_-[n for n,s_ in enumerate(S) if s_[1]=='snowman'][0]
        k=[lerp(0,1.5,t/d),lerp(1.5,3,t/d)][j_] if j_<2 else 3
        parts=[0,0,(1 if t>d*.4 else 0),(1 if t<d*.3 else 2 if t<d*.65 else 3),3,3,(3 if t<d*.5 else 4)][j_]
        snowman(x,1680,850,k,parts,T)
        F(1000+math.sin(t*2)*60,850,"happy",1);M(680,855,"happy",1);beaver(x,1330,900,T,talk("beaver")>0);pip(x,1500+math.sin(T*2)*60,430+math.sin(T*4)*30,T,fly=1)
    elif a=="shelter":
        SH[0]=True;i_=S.index(sc);mushroom(x,960)
        F(780,850,"happy" if i_>=13 else "ok");M(1070,855,"happy",0,-1);pip(x,930,810,T,k=1.1)
        if i_>=12: frog(x,1250 if i_>=13 else lerp(1600,1250,t/4),850,T,"sad" if i_<=15 else "happy")
        if i_==15 and 2.6<t<2.85: rgb(x,"FFFFFF",.6);x.paint()
    elif a=="frogidle":
        i_=S.index(sc);fx=940;fy=850
        if i_==26: u=(t/2.5)%1;fx=1100+u*520;fy=850-math.sin(u*3.14)*120
        F(500,850,"happy");M(1300 if st=="pond" else 1380,855,"happy",0,-1);frog(x,fx,fy,T,"happy");pip(x,820,520+math.sin(T*3)*30,T,fly=1)
        if i_>=19: beaver(x,1700,900,T,talk("beaver")>0)
    elif a=="rest":
        F(1100,850,"happy" if t>6 else "ok",dr=-1);M(720,855,"happy" if t>7 else "sad");pip(x,700,728,T)
    elif a=="ride":
        px=lerp(-200,1500,t/d);py=850-ease(t/d)*40
        F(px,py,"happy",1);M(px-60,py-175,"happy");pip(x,px-80,py-300,T,fly=t>d-4)
    elif a in("see","mum"):
        for bx,by,rx,ry in [(1560,760,170,120),(1430,650,95,85),(1370,590,32,32),(1470,575,32,32)]: ell(x,bx,by,rx,ry,"8D8F96")
        ell(x,1415,635,9,12,"303030");ell(x,1375,665,28,20,"6E7077")
        poly(x,[(880,850),(920,300),(990,300),(1040,850)],"8B5A2B")
        for dx,dy,r in [(0,0,190),(-170,60,130),(170,50,130),(-60,-100,130),(100,-80,120)]: ell(x,950+dx+math.sin(T+r)*4,230+dy,r,r*.8,"5E9E4A")
        ell(x,960,340,80,28,"7A5230")
        F(330,850,"happy");M(600,855,"happy")
        if a=="see": pip(x,580,728,T,"ok");pip(x,990,295,T,k=1.4,col="3F6FB5",d=-1)
        else:
            k=ease(t/3);pip(x,lerp(990,800,k),lerp(295,560,k),T,k=1.6,fly=1,col="3F6FB5",d=-1);pip(x,lerp(580,700,k),lerp(728,590,k),T,fly=1)
            for n in range(5): heart(x,680+n*55,470-((T*50+n*70)%220))
def draw_long(x,sc,t,d,T):
    SH[0]=False;draw_long0(x,sc,t,d,T)
    i=S.index(sc);st,a=sc[0],sc[1]
    if a=="party" and st in("rainbow","pond"): frog(x,900,850,T,"happy");beaver(x,1700,900,T,False)
    if a in("sit","end") and i>=DENFROM:
        pass
    if a in("sit","end") and i>=SNOWFROM: snowman(x,1700,850,3,4,T)
    if a in("sit","end") and i>=999: frog(x,1330,850,T,"happy");beaver(x,1700,900,T,False)
    fireflies_overlay(x,i,t,d,T)
    flakes(x,st,T,1);weather(x,st,T,1)

def ffly(x,px,py,T,k=1,glow=1.0,n=0):
    ph=T*7+n*1.7
    if glow>0:
        g=glow*(.75+.25*math.sin(ph))
        for r_,al in ((70,.10),(44,.18),(26,.30)):
            x.arc(px,py+10*k,r_*k*g,0,6.29);rgb(x,"E8FF6A",al*glow);x.fill()
    wing=math.sin(ph*3)*.5
    ell(x,px-9*k,py-8*k,10*k,5*k,"E9F3FF",-.6+wing);ell(x,px+9*k,py-8*k,10*k,5*k,"E9F3FF",.6-wing)
    ell(x,px,py,8*k,12*k,"4A3A2E")
    ell(x,px,py+11*k,7*k,8*k,"F6FF7A" if glow>.3 else "8A8F5A")
    if glow>.3: ell(x,px,py+11*k,4*k,5*k,"FFFFFF")
def jar(x,px,py,glow,T,n=0):
    if glow>0:
        g=glow*(.85+.15*math.sin(T*4+n))
        x.arc(px,py-24,70*g,0,6.29);rgb(x,"FFE98A",.22*glow);x.fill()
        x.arc(px,py-24,42*g,0,6.29);rgb(x,"FFE98A",.35*glow);x.fill()
    ell(x,px,py-24,24,32,"DDEFF5");ell(x,px,py-20,18,25,"FFF3A8" if glow>.4 else "B7C7CC")
    ell(x,px,py-58,18,6,"8B5A2B");ell(x,px-8,py-30,3,12,"FFFFFF")
def log(x,px,py):
    ell(x,px,py,150,62,"7A4E2B");ell(x,px,py+8,150,54,"6A4222");ell(x,px-118,py,34,58,"3B2414");ell(x,px-118,py,22,42,"1E120A")
    ell(x,px-122,py,42,64,"A8794A",0);ell(x,px-118,py,30,50,"1E120A")
def fireflies_overlay(x,i,t,d,T):
    if i in range(9,14) or i in range(23,27):
        log(x,1780 if i<19 else 1560,905)
    if i>=27 and i<=32:
        x.set_source_rgba(.05,.05,.2,.28);x.paint()
    # scene specific fireflies
    cnt=0;gl=0;pos="log"
    if i in(10,11,12,13): cnt=3;gl=.05
    if i in(14,15,16,17,18,19,20,21,22): cnt=3;gl=.05;pos="near"
    if i==23: cnt=5;gl=.05
    if i==24: cnt=5;gl=.12
    if i==25: cnt=6;gl=lerp(.1,1,t/d)
    if i==26: cnt=9;gl=1
    if i in(27,28,29,30): cnt=14;gl=1;pos="fly"
    if i in(31,32,33): cnt=12;gl=1;pos="fly"
    if i==34: cnt=8;gl=1;pos="fly"
    for n in range(cnt):
        if pos=="log": lx=1680 if i<19 else 1460;px=lx+(n*53)%130+math.sin(T*1.5+n)*14;py=800-(n*37)%70+math.cos(T*2+n)*10
        elif pos=="near": px=1500+(n*97)%300+math.sin(T*1.2+n)*20;py=620+(n*61)%140+math.cos(T*1.6+n)*16
        else: px=(n*271+T*35*(1+n%3*.3))%2000-40;py=330+(n*113)%420+math.sin(T*1.3+n*2)*50
        if i==25 and pos=="log": pass
        g=gl if not (i==25) else min(1,max(0,gl*(1.2-n*.12)))
        ffly(x,px,py,T,1.5 if pos!="fly" else 1.7,g,n)
    # jars
    if i in(21,22): jg=lerp(0,1,t/d) if i==21 else 1
    elif i>=23: jg=1
    else: jg=-1
    if jg>=0:
        cntj=5 if i==21 else (8 if i==22 else 9)
        for n in range(cntj):
            jx=140+n*(1650/(cntj-1)) if i!=21 else 700+n*220
            jar(x,jx,948,jg*(1 if (i>=22 or n<=t/d*cntj) else .0),T,n)

def fireflies_overlay(x,i,t,d,T): pass
mouth_k=[0]
_m=mouth
def mouth(x,mx,my,mood,talk=0): _m(x,mx,my,mood,mouth_k[0])
def wrap(x,text):
    out=[""]
    for w_ in text.split():
        cand=(out[-1]+" "+w_).strip()
        if x.text_extents(cand)[2]>1500: out.append(w_)
        else: out[-1]=cand
    return out
def frame(s,i,t):
    sc=S[i];d=DUR[i];T=start[i]+t;x=c.Context(s)
    z=1+.06*(t/d if i%2 else 1-t/d)
    x.save();x.translate(W/2,850);x.scale(z,z);x.translate(-W/2,-850);draw_long(x,sc,t,d,T);x.restore()
    x.select_font_face("DejaVu Sans",c.FONT_SLANT_NORMAL,c.FONT_WEIGHT_BOLD)
    cur=[l for at,l in CAP[i] if t>=at-.3]
    if cur:
        x.set_font_size(46);ls=wrap(x,cur[-1]);h=len(ls)*62+30;y0=1055-h
        x.rectangle(160,y0,W-320,h);rgb(x,"1E140C",.72);x.fill()
        for n,l in enumerate(ls):
            e=x.text_extents(l);x.move_to((W-e[2])/2,y0+60+n*62);rgb(x,"FFFFFF");x.show_text(l)
    big={"title":"Zoe & Milo","end":"The End"}.get(sc[1])
    if big and (sc[1]=="title" or t>d-4):
        x.set_font_size(140);e=x.text_extents(big);x.move_to((W-e[2])/2,240);x.text_path(big);rgb(x,"8B3A1A");x.set_line_width(16);x.stroke_preserve();rgb(x,"FFFFFF");x.fill()
    f=max(1-t/.4,(t-(d-.4))/.4)
    if f>0: x.set_source_rgba(0,0,0,min(1,f));x.paint()
    s.flush()
def render(i):
    out=f"long9/s{i:02d}.mp4"
    if os.path.exists(out): return
    s=c.ImageSurface(c.FORMAT_ARGB32,W,H)
    p=subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgra -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p -threads 1 long9/tmp{i}.mp4".split(),stdin=subprocess.PIPE)
    for n in range(int(DUR[i]*FPS)): frame(s,i,n/FPS);p.stdin.write(bytes(s.get_data()))
    p.stdin.close();assert p.wait()==0;os.rename(f"long9/tmp{i}.mp4",out)
def sound():
    code=src[src.index('def sfx'):src.index('speech=voice()')]
    g={"np":np,"SR":SR};exec(code,g);old=g["sfx"];rng=np.random.default_rng(3)
    def tone(f0,f1,l,v,h=.2):
        t=np.arange(int(SR*l))/SR;ph=2*np.pi*np.cumsum(np.linspace(f0,f1,len(t)))/SR
        return (np.sin(ph)+h*np.sin(2*ph))*np.sin(np.pi*t/l)**.6*v
    gap=lambda l:np.zeros(int(SR*l))
    def noise(l,sm,v,am=0):
        n=np.convolve(rng.standard_normal(int(SR*l)),np.ones(sm)/sm,"same");t=np.arange(len(n))/SR
        return n/np.abs(n).max()*np.sin(np.pi*t/l)*v*(1 if not am else .6+.4*np.sin(2*np.pi*am*t))
    def sfx(k):
        if k=="peep": return np.concatenate([tone(2200,2900,.09,.13),gap(.07),tone(2400,3100,.11,.13)])
        if k=="hoot": return np.concatenate([tone(390,360,.3,.25),gap(.15),tone(370,320,.55,.25)])
        if k=="wind": return noise(3,120,.2,.7)
        if k=="water": return noise(4,12,.06,3)
        if k=="splash": return noise(.7,6,.22)
        if k=="beaver": return np.concatenate([tone(300,420,.12,.22,.7),gap(.06),tone(330,260,.18,.22,.7)])
        if k=="knock": return np.concatenate([tone(220,120,.09,.4),gap(.12),tone(200,110,.09,.35)])
        if k=="twinkle": return np.concatenate([tone(f,f,.14,.09) for f in (1568,1976,2349,3136)])
        if k=="rain": return noise(4,6,.05)
        if k=="thunder": return noise(2.4,300,.55)
        if k=="ribbit": return np.concatenate([tone(170,250,.13,.3,.6),gap(.07),tone(190,280,.15,.3,.6)])
        if k=="slide": return noise(1.8,25,.14,2)
        if k=="snore": return noise(1.3,60,.12,14)
        if k=="bear": return np.concatenate([tone(150,110,.5,.3,.5),gap(.1),tone(130,100,.6,.3,.5)])
        return old(k)
    total=float(start[-1]);N=int(total*SR)
    v=np.zeros(N);fx=np.zeros(N);m=np.zeros(N)
    def add(buf,at,a):
        i=int(at*SR);e=min(N,i+len(a))
        if e>i: buf[i:e]+=a[:e-i]
    for i,sc in enumerate(S):
        for (at,_),a in zip(CAP[i],speech[i]): add(v,start[i]+at,a)
        for t,k in sc[3]: add(fx,start[i]+t,sfx(k))
    # music: four moods, gentle plucked arpeggios
    def note(at,midi,l,vol):
        t=np.arange(int(SR*l))/SR;f=440*2**((midi-69)/12)
        add(m,at,(np.sin(2*np.pi*f*t)+.25*np.sin(4*np.pi*f*t))*np.exp(-3.2*t)*np.minimum(1,t/.012)*vol)
    CH={"day":[(48,[72,76,79,76]),(43,[74,79,71,74]),(45,[72,76,81,76]),(41,[72,77,81,77])],
        "night":[(45,[69,72,76,72]),(41,[69,72,77,72]),(48,[67,72,76,72]),(43,[67,71,74,71])]}
    for i,sc in enumerate(S):
        night=sc[0] in("night","dusk","snownight","snowdusk","rain");beat=.75 if night else .52;t=0;k=0
        while t<DUR[i]-.2:
            bass,mel=CH["night" if night else "day"][(k//4+i)%4]
            if k%2==0: note(start[i]+t,bass,1.4,.2)
            note(start[i]+t,mel[(k+(i%3))%4],1.1,.13);t+=beat;k+=1
    act=(np.abs(v)>.01).astype(float);cs=np.concatenate([[0],np.cumsum(act)]);h=SR//6;idx=np.arange(N)
    act=np.clip((cs[np.minimum(N,idx+h)]-cs[np.maximum(0,idx-h)])/h,0,1)
    v*=.8/np.abs(v).max();mix=v+m*(.75-.42*act)+fx*(1-.45*act);mix*=min(1,.95/np.abs(mix).max());mix[-SR*3:]*=np.linspace(1,0,SR*3)
    w=wave.open("long9/a.wav","wb");w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((mix*32767).astype(np.int16).tobytes());w.close()
if __name__=="__main__":
    cmd=sys.argv[1]
    if cmd=="test":
        print("total",start[-1])
        s=c.ImageSurface(c.FORMAT_ARGB32,W,H)
        ids=[int(a) for a in sys.argv[2:]]
        for n,i in enumerate(ids): frame(s,i,DUR[i]*.7);s.write_to_png(f"long9/t{n}.png")
        rows=(len(ids)+2)//3
        subprocess.run(f"ffmpeg -v error -y -i long9/t%d.png -vf scale=640:-1,tile=3x{rows} -frames:v 1 long9/sheet.png",shell=True,check=True)
    elif cmd=="render":
        for i in range(int(sys.argv[2]),len(S),2): render(i)
    else:
        sound();open("long9/l.txt","w").write("".join(f"file 's{i:02d}.mp4'\n" for i in range(len(S))))
        subprocess.run("ffmpeg -v error -y -f concat -safe 0 -i long9/l.txt -i long9/a.wav -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart long9/Zoe_Milo_Little_Snowman.mp4",shell=True,check=True)
