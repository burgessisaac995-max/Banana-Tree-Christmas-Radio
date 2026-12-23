import math,random,subprocess,sys,functools,numpy as np
from PIL import Image,ImageDraw,ImageFont
import ep
W,H,FPS=960,540,8
f1,f2=ep.f1,ep.f2
big=ImageFont.truetype(ep.F%'-Bold',34)
def t(m,s=0):return m*60+s
L=[x for x in ep.L if not x[0] in (8,20)]+[
(7,'BUASMIS',"Welcome, everybody, to Banana Tree Christmas Radio - Episode 1. Tonight we're outside, in PodtopAI, the city of AI in the world of podcast generators."),
(22,'CANA',"And I'm Cana. Outdoor yoga, under the city lights. Grab a mat."),
(33,'SPROUTBOT',"SproutBot here, your third host. I watered the banana pup. Twice."),
(t(2,0),'SPROUTBOT',"Growth report: the banana pup is taller than it was. I am very proud."),
(t(5,40),'BUASMIS',"Arms up with me. Reach for the tallest tower in PodtopAI."),
(t(9,55),'SPROUTBOT',"For the record, there is only one bag of marshmallows, and Crisbupater has it."),
(t(12,0),'SPROUTBOT',"Ornaments deployed. Nobody asked how I got up there.")]
L.sort()
COL=dict(ep.COL,SPROUTBOT=(150,255,170))
def cam(pos,target,fov):
    p=np.array(pos,float);f=np.array(target,float)-p;f/=np.linalg.norm(f)
    r=np.cross(f,[0,1,0]);r/=np.linalg.norm(r);u=np.cross(r,f)
    return p,r,u,f,W/2/math.tan(math.radians(fov)/2)
SHOTS={'wide':cam((0,3,11),(0,2.6,0),52),'cana':cam((.2,2.3,6.2),(-1.6,1.75,0),40),'bua':cam((-.2,2.3,6.2),(1.6,1.75,0),40),'tree':cam((-2,2.8,8.6),(-3.6,2.5,-1.5),46),'side':cam((2,2.4,8),(3.4,1.7,.3),42),'mid':cam((0,2.8,8),(0,2.4,0),48)}
def pr(c,v):
    p,r,u,f,k=c;q=np.asarray(v,float)-p;d=float(q@f)
    return W/2+k*float(q@r)/d,H/2-k*float(q@u)/d,d,k/d
@functools.lru_cache(None)
def sphere(col):
    n=128;y,x=(np.mgrid[0:n,0:n]+.5)/n*2-1;r2=x*x+y*y;z=np.sqrt(np.clip(1-r2,0,1))
    l=np.clip(-.4*x-.55*y+.73*z,0,1);warm=np.clip(.2*y+.5*z,0,1)*.12
    a=np.zeros((n,n,4))
    for i,(c,w,m) in enumerate(zip(col,(255,150,60),(.95,1,1.1))):a[...,i]=c*(.38*m+.72*l)+w*warm*.6+90*l**18
    a[...,3]=np.clip((1-r2)*40,0,1)*255
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA')
@functools.lru_cache(20000)
def sized(col,w,h):return sphere(col).resize((w,h),Image.BILINEAR)
class S:
    def __init__(s,c):s.c=c;s.items=[]
    def ball(s,p,r,col,bias=0):
        x,y,d,k=pr(s.c,p)
        if d<.3:return
        rx,ry=(r,r) if np.isscalar(r) else (r[0],r[1])
        w,h=max(1,int(2*rx*k)),max(1,int(2*ry*k))
        s.items.append((d-bias,0,(int(x-w/2),int(y-h/2),col,w,h)))
    def limb(s,a,b,r0,r1,col):
        a=np.array(a,float);b=np.array(b,float);n=int(np.linalg.norm(b-a)/(min(r0,r1)*.22))+2
        for i in range(n):
            u=i/(n-1);s.ball(a+(b-a)*u,r0+(r1-r0)*u,col)
    def poly(s,pts,col,bias=0):
        q=[pr(s.c,p) for p in pts]
        s.items.append((sum(a[2] for a in q)/len(q)-bias,1,([(a[0],a[1]) for a in q],col)))
    def line(s,a,b,col,w,bias=0):
        x=pr(s.c,a);y=pr(s.c,b)
        s.items.append(((x[2]+y[2])/2-bias,2,([x[:2],y[:2]],col,max(1,int(w*x[3])))))
    def draw(s,im):
        d=ImageDraw.Draw(im)
        for _,k,v in sorted(s.items,key=lambda i:-i[0]):
            if k==0:
                x,y,col,w,h=v;sp=sized(col,w,h);im.paste(sp,(x,y),sp)
            elif k==1:d.polygon(v[0],fill=v[1])
            else:d.line(v[0],fill=v[1],width=v[2])
@functools.lru_cache(None)
def background(name):
    c=SHOTS[name];im=Image.new('RGB',(W,H));d=ImageDraw.Draw(im);rn=random.Random(5)
    hy=int(pr(c,(c[0][0]+c[3][0]*500,0,c[0][2]+c[3][2]*500))[1])
    for y in range(H):
        k=min(1,y/max(1,hy));d.line([(0,y),(W,y)],fill=(int(8+60*k*k),int(12+25*k),int(45+65*k)))
    for _ in range(220):d.point((rn.randrange(W),rn.randrange(max(1,hy))),fill=(230,230,255))
    d.ellipse((800,35,862,97),fill=(250,244,215))
    sc=S(c)
    for i in range(-14,15):
        x=i*2.3+rn.uniform(-.4,.4);h=rn.uniform(3,9);z=rn.uniform(-30,-20);w=.9
        base=(28+rn.randrange(20),28,70+rn.randrange(30))
        sc.poly([(x-w,0,z),(x+w,0,z),(x+w,h,z),(x-w,h,z)],base)
        sc.poly([(x+w,0,z),(x+w,0,z-1.5),(x+w,h,z-1.5),(x+w,h,z)],(18,18,45))
        for a in range(4):
            for b in range(int(h/.6)):
                if rn.random()<.45:
                    wx=x-w+.2+a*.45;wy=.3+b*.6
                    sc.poly([(wx,wy,z),(wx+.2,wy,z),(wx+.2,wy+.3,z),(wx,wy+.3,z)],rn.choice([(255,210,110),(90,220,255),(255,110,200)]),.1)
    sc.draw(im)
    sx,sy,dd,k=pr(c,(c[0][0]+c[3][0]*25+4,6.5,-19))
    if 0<sy<H:
        ft=ImageFont.truetype(ep.F%'-Bold',max(12,int(k*1.1)))
        d.text((sx,sy),'PodtopAI',font=ft,anchor='mm',fill=(120,255,240),stroke_width=3,stroke_fill=(120,30,150))
    d.rectangle((0,hy,W,H),fill=(150,165,205))
    for y in range(max(0,hy),H):
        k=(y-hy)/max(1,H-hy);d.line([(0,y),(W,y)],fill=(int(120+55*k),int(135+55*k),int(180+45*k)))
    g=S(c)
    for x,z in [(-6.5,-5),(6.2,-6),(7.5,-2),(-8,-1),(4,-8),(-2,-9)]:
        for j in range(4):
            y=.5+j*.55;r=1.1-j*.22
            for a in range(8):
                an=a*math.pi/4
                g.poly([(x,y+.9,z),(x+r*math.cos(an),y,z+r*math.sin(an)),(x+r*math.cos(an+.8),y,z+r*math.sin(an+.8))],(20,70+a*4,65))
    g.draw(im)
    return im
SKIN=(235,180,140);WHITE=(240,242,250);DARK=(35,30,35)
def host(sc,x,s,girl,talk):
    jk=(40,38,45) if girl else (30,34,52);acc=(250,200,30) if girl else (40,110,230);hair=(95,52,30) if girl else (70,42,28)
    m=int(s//15)%4 if 60<s<390 or 340<=s<355 else 0
    br=.03*math.sin(s*math.pi/4);lean=[0,-.3,0,.3][m]
    sc.poly([(x-1,.03,-.6),(x+1,.03,-.6),(x+1,.03,1),(x-1,.03,1)],(120,70,160),3)
    hip=(x,.3,0);ch=(x+lean,1.3+br,0);hd=np.array((x+lean*1.35,1.98+br,.05))
    for q in (-1,1):
        sc.limb((x+q*.2,.3,0),(x+q*.75,.22,.35),.2,.17,(30,28,34))
        sc.limb((x+q*.75,.22,.35),(x-q*.1,.17,.65),.17,.12,(30,28,34))
        sc.ball((x-q*.15,.16,.72),.14,acc)
    sc.limb(hip,ch,.33,.36,jk)
    sc.limb((ch[0],ch[1]+.05,.2),(x+lean*.5,.8,.22),.2,.2,(235,225,205) if girl else (55,55,62))
    for i in range(7):
        u=i/6-.5;sc.ball((ch[0]+u*.34,1.12+br+u*u*.5,.45),.045,(255,220,40),.15)
    for q in (-1,1):
        sh=(ch[0]+q*.36,ch[1]+.2,0)
        if m==2:el,hnd=(ch[0]+q*.7,1.95,.1),(ch[0]+q*.45,2.6,.1)
        else:el,hnd=(x+q*.72+lean*.4,.95,.2),(x+q*.78,.62,.65)
        sc.limb(sh,el,.17,.13,jk);sc.limb(el,hnd,.13,.09,acc);sc.ball(hnd,.11,SKIN)
        for a in range(3):
            an=a*math.pi/3;cx,cy=ch[0]+q*.25,ch[1]+.05
            sc.line((cx-.07*math.cos(an),cy-.07*math.sin(an),.5),(cx+.07*math.cos(an),cy+.07*math.sin(an),.5),WHITE,.018,.3)
    def h(dx,dy,dz,r,col,bias=0):sc.ball(hd+(dx,dy,dz),r,col,bias)
    h(0,0,0,(.36,.39),SKIN)
    rn=random.Random(1 if girl else 2)
    for i in range(34):
        a=rn.uniform(0,6.28);h(.3*math.cos(a),.22+.18*math.sin(a)*.8,rn.uniform(-.3,.05),.15,hair)
    for i in range(6):h(-.25+i*.1,.31+rn.uniform(-.02,.05),.2,.11,hair,.1)
    if girl:
        for q in (-1,1):
            for i in range(9):h(q*(.36+.05*math.sin(i*1.9)),.05-i*.1,-.1,.15-i*.004,hair)
        h(-.2,.52,.1,(.16,.09),(255,215,40),.3);h(.04,.52,.1,(.16,.09),(255,215,40),.3);h(-.08,.51,.14,.06,(240,180,20),.4)
    for q in (-1,1):
        h(q*.13,.03,.34,(.06,.08),DARK,.2);h(q*.13+.02,.06,.37,.02,WHITE,.4)
        h(q*.13,.14,.34,(.085,.02),hair,.3);h(q*.22,-.09,.3,(.06,.035),(235,130,120),.15)
        h(q*.4,.02,0,(.13,.19),(35,35,42),.2);h(q*.47,.02,.04,.08,acc,.4)
    h(0,-.06,.37,.04,SKIN,.3)
    open_=talk and int(s*6)%2
    h(0,-.18,.34,(.08,.06 if open_ else .022),(150,45,55),.3)
    for i in range(15):
        a=math.pi*i/14;h(.42*math.cos(a),.44*math.sin(a),-.02,.045,(35,35,42),.05)
    sc.limb((x+q*0,.05,1.15),(x,.85,1.15),.035,.035,(70,70,80));sc.ball((x,.95,1.12),(.11,.15),(45,45,55))
def sprout(sc,s,talk):
    x,z=3.3,.3;b=.05*math.sin(s*2)
    sc.ball((x,.45+b,z),(.4,.45),WHITE);sc.ball((x,.95+b,z),(.36,.13),(200,40,40));sc.ball((x+.2,.72+b,z+.33),(.09,.24),(40,130,60),.2)
    sc.ball((x,1.45+b,z),(.52,.45),WHITE);sc.ball((x,1.42+b,z+.3),(.39,.29),(15,20,40),.3)
    for q in (-1,1):
        sc.ball((x+q*.15,1.48+b,z+.62),(.07,.03 if int(s*6)%2 and talk else .05),(60,230,255),.4)
        sc.ball((x+q*.52,1.45+b,z),.14,(50,60,90));sc.limb((x+q*.35,.65+b,z),(x+q*.62,.4,z+.25),.09,.07,WHITE)
        sc.ball((x+q*.22,.08,z+.1),(.2,.12),(190,195,210))
    for i in range(6):sc.ball((x+i*.07,1.85+b+i*.09-i*i*.012,z),.22-i*.03,(210,35,45),.1)
    sc.ball((x+.5,1.95+b,z),.1,WHITE,.2);sc.ball((x-.02,1.78+b,z+.25),(.38,.08),WHITE,.3)
def leaf(sc,base,an,length,col,dz):
    P=lambda u:np.array((base[0]+math.cos(an)*length*u,base[1]+length*(math.sin(an)*u-.7*u*u)+.5*length*u,base[2]+dz*u))
    for i in range(10):
        a,b=i/10,(i+1)/10;wa,wb=[.3*length*math.sin(math.pi*min(.98,max(.04,v))) for v in (a,b)]
        for q,cc in ((1,col),(-1,tuple(int(v*.8) for v in col))):
            sc.poly([P(a),P(b),P(b)+(0,q*wb*.7,q*wb*.5),P(a)+(0,q*wa*.7,q*wa*.5)],cc)
        sc.line(P(a),P(b),(170,210,110),.03,.05)
def tree(sc,s):
    x,z=-3.8,-1.5;e=ep.ease
    ht=.25+.9*e(30,390,s)+1.4*e(390,660,s);top=(x,.8+ht,z)
    sc.limb((x,.05,z),(x,.75,z),.42,.6,(190,95,60));sc.ball((x,.82,z),(.7,.18),(215,115,75))
    sc.limb((x,.85,z),top,.1+.12*e(390,510,s),.1,(105,150,65))
    for i,an in enumerate([2.9,.25,2.3,.85,3.3,-.15,1.6]):
        g=e(100,200,s) if i==0 else e(280,330,s) if i==1 else 1 if (i<4 and s>=510) or s>=660 else 0
        if g>0:leaf(sc,top,an,(.7+1.3*e(60,700,s))*g,(60,165,75) if i%2 else (85,185,80),((i%3)-1)*.7)
    if 420<s<690:sc.ball((x+.35,top[1]-.4,z+.3),(.17,.28),(140,55,150))
    if 660<s<825:
        for i in range(int(12*e(660,700,s))):
            bx=x+.2+(i%4)*.14;by=top[1]-.25-(i//4)*.3
            for j in range(5):sc.ball((bx+.045*j*j/3,by-j*.055,z+.45),.065,(255,220,45))
    cols=[(255,60,60),(255,215,50),(80,160,255),(245,245,255)]
    for i in range(int(44*e(690,880,s))):
        u=i/44;an=i*2.4;r=.25+1.1*u
        sc.ball((x+r*math.cos(an),top[1]+.35-u*ht,z+r*.6*math.sin(an)+.3),.1 if i%4==0 else .055,cols[(i+int(s*2))%4],.2)
    if s>800:
        sc.poly([(x+math.cos(1.5708+i*.6283)*(.42 if i%2==0 else .18),top[1]+.9+math.sin(1.5708+i*.6283)*(.42 if i%2==0 else .18),z) for i in range(10)],(255,230,80),.6)
def fire(sc,s):
    for i in range(9):
        a=i*.7;sc.ball((.55*math.cos(a),.1,.5+.4*math.sin(a)),.13,(110,105,120))
    sc.limb((-.4,.14,.3),(.4,.14,.7),.09,.09,(110,70,40));sc.limb((-.4,.14,.7),(.4,.14,.3),.09,.09,(95,60,35))
    for k,(c,sz) in enumerate([((235,75,25),1),((255,150,35),.7),((255,235,110),.42)] if not 511<=s<540 else [((40,110,230),1),((80,190,255),.7),((220,250,255),.42)]):
        for j in (-1,0,1):
            fl=math.sin(s*(9+j*2)+k*2+j*3);hh=(.85+.22*fl)*sz*(1 if j==0 else .65);x=j*.22*sz
            sc.poly([(x-.22*sz,.18,.5),(x+.1*fl,.18+hh,.5),(x+.22*sz,.18,.5),(x,.08,.5)],c,.1+k*.2)
def extras(sc,s):
    if 511<=s<537:
        y=2.6+.15*math.sin(s*3)
        sc.ball((0,y,-.3),.5,(180,225,255))
        for i in range(11):sc.ball((0,y-i*.06,-.3),.5,(180,225,255))
        for i in range(4):sc.ball((-.36+i*.24,y-.75,-.3),.13,(180,225,255))
        for q in (-1,1):sc.ball((q*.18,y+.1,.3),(.09,.13),(20,30,60),.5)
    if 537<=s<542:
        for i in range(70):
            a=i*2.4;r=(s-537)*(.2+i*.012);sc.ball((r*math.cos(a),2.2+r*math.sin(a)*.7,0),.05,(255,215,70))
    if 576<s<630:
        x=4.5;c=(255,125,190)
        sc.ball((x,.5,.8),(.25,.35),c);sc.ball((x,1.15,.8),.42,c)
        for q in (-1,1):sc.ball((x+q*.13,1.2,1.2),.07,DARK,.3);sc.ball((x+q*.15,.1,.85),.13,c)
        sc.line((x-.2,.6,1),(x-.9,1.2,1),(150,100,60),.05);sc.ball((x-.95,1.25,1),.14,WHITE);sc.ball((x-1.07,1.34,1),.12,WHITE)
def shot(s,who):
    if 505<s<545 or s<14 or s>846:return 'wide'
    if 576<s<630:return 'side'
    if who=='SPROUTBOT':return 'side'
    if who=='CANA':return 'cana'
    if who=='BUASMIS':return 'bua'
    if who=='SPELL-CHECKER' or 120<s%180<150 or 690<s<720:return 'tree'
    return 'wide' if s%60<35 else 'mid'
rn=random.Random(9);SNOW=[(rn.random()*W,rn.random()*H,rn.uniform(15,45),rn.choice((1,1,2))) for _ in range(120)]
def frame(s):
    cur=None
    for st,who,tx in L:
        if st<=s<st+max(6,len(tx)*.085):cur=(who,tx)
    who=cur[0] if cur else None
    name=shot(s,who);im=background(name).copy();sc=S(SHOTS[name])
    tree(sc,s);fire(sc,s);host(sc,-1.7,s,True,who=='CANA');host(sc,1.7,s+.5,False,who=='BUASMIS');sprout(sc,s,who=='SPROUTBOT');extras(sc,s)
    sc.draw(im);d=ImageDraw.Draw(im)
    if 528<=s<537:
        bx,by=pr(SHOTS[name],(0,3.65,-.3))[:2]
        d.rounded_rectangle((bx-90,by-20,bx+90,by+20),8,fill=(20,45,80),outline=(120,220,255),width=3)
        d.text((bx,by),'RATE LIMIT',font=f1,anchor='mm',fill=(200,240,255))
    for x,y,v,r in SNOW:
        py=(y+v*s)%H;px=(x+12*math.sin(s+y))%W;d.ellipse((px-r,py-r,px+r,py+r),fill=(235,240,255))
    if 511<s<513.5:
        q=random.Random(int(s*16))
        for i in range(70):
            y=q.randrange(H);d.line((0,y,W,y),fill=(70,130,235),width=2)
    if s<7:
        d.text((480,60),'BANANA TREE CHRISTMAS RADIO',font=big,anchor='mm',fill=(255,220,50),stroke_width=3,stroke_fill=(150,20,30))
        d.text((480,105),'Episode 1: Outdoor Yoga in PodtopAI',font=f1,anchor='mm',fill=WHITE,stroke_width=2,stroke_fill=DARK)
    if cur:
        lines=ep.wrap(d,cur[1],860);top=H-52-28*len(lines)
        d.rounded_rectangle((30,top,930,H-10),12,fill=(8,8,22))
        d.text((50,top+8),who,font=f1,fill=COL[who])
        for i,l in enumerate(lines):d.text((50,top+36+28*i),l,font=f2,fill=WHITE)
    elif 40<s<840 and not 500<s<630:
        d.text((480,30),'breathe in' if s%8<4 else 'breathe out',font=f2,anchor='mm',fill=WHITE,stroke_width=2,stroke_fill=DARK)
    return im
def chunk(i):
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','29','-pix_fmt','yuv420p',f'd{i}.mp4'],stdin=subprocess.PIPE)
    for k in range(i*1800,(i+1)*1800):p.stdin.write(frame(k/FPS).tobytes())
    p.stdin.close();assert p.wait()==0
