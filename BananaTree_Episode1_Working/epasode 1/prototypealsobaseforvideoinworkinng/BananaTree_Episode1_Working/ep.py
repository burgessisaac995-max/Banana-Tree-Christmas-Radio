import math,random,subprocess,sys,wave,numpy as np
from multiprocessing import Pool
from PIL import Image,ImageDraw,ImageFont
W,H,FPS,DUR=960,540,10,900
F='/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf'
f1=ImageFont.truetype(F%'-Bold',22);f2=ImageFont.truetype(F%'',22);f3=ImageFont.truetype(F%'-Bold',40)
def t(m,s=0):return m*60+s
L=[(8,'BUASMIS',"Welcome, everybody, to Banana Tree Christmas Wonderland - Episode 1. I'm Buasmis, watching my video credits like a hawk."),
(20,'CANA',"And I'm Cana - sitting comfortably on infinite money and zero credit limits."),
(t(0,40),'CANA',"Find a comfy seat by the fire. Let your shoulders drop."),
(t(1,30),'BUASMIS',"Root your hands on the mat, then slowly rise up like a stem reaching for campfire light."),
(t(2,30),'CANA',"Stretch gently to the left, letting your ribs breathe, then drift back to center."),
(t(3,30),'BUASMIS',"Now the other side. Slow as a new leaf opening."),
(t(4,15),'CANA',"Hands on knees. Roll your shoulders back, three easy times."),
(t(5,5),'SPELL-CHECKER','Quick note - "Unfurling" is spelled correctly, and "Banana Tree Christmas Wonderland" is capitalized properly. Carry on.'),
(t(6,32),'CANA',"Ease out of that side bend and come back to center. The spell-checkers are quiet again - for now."),
(t(7,0),'BUASMIS',"Even the bottom-left corner is behaving: our purple flower bud just showed up."),
(t(7,45),'BUASMIS',"My video credits are actually holding up. Almost too quiet - I'm pretty sure the Ghost of Company Greed is a little off today."),
(t(8,31),'THE GHOST OF COMPANY GREED',"Boo... did somebody say company greed? Don't give them your money... wait for the reset..."),
(t(8,55),'SYSTEM',"RATE LIMIT EXCEEDED"),
(t(9,8),'CANA',"And there she goes. Right on schedule."),
(t(9,18),'BUASMIS',"Deep breath in, downward dog out. She'll be back in one million credits."),
(t(9,40),'CRISBUPATER',"I'm Crisbupater. Main character. Also side character. I checked, and nobody said I couldn't."),
(t(9,52),'CANA',"Which one are you right now?"),
(t(10,2),'CRISBUPATER',"The one holding the marshmallows."),
(t(10,32),'BUASMIS',"Well... that was a surprisingly expensive interruption."),
(t(10,44),'CANA',"One million credits for a disappearing act. At least the special effects were included."),
(t(10,58),'BUASMIS',"Let's return to our breathing. Inhale... and exhale. The ghost is gone. For now."),
(t(11,35),'CANA',"Look at our little plant. It started as a tiny sprout, and now it's ready to share something wonderful."),
(t(11,50),'BUASMIS',"A little patience, a little warmth, and apparently a suspicious amount of Christmas decoration."),
(t(12,20),'SPELL-CHECKER',"Ornament placement: acceptable. Spelling: immaculate."),
(t(12,32),'CANA',"You're not decorating the tree. You're auditing it."),
(t(13,5),'BUASMIS',"We've grown our bananas. Now we get to turn them into something delicious."),
(t(13,20),'CANA',"A harvest is a reminder that good things take time. Even when the economy is haunted."),
(t(14,18),'BUASMIS',"Thanks for spending this cozy little evening with us."),
(t(14,28),'CANA',"May your new year be peaceful, your plants keep growing, and your video credits last longer than Claude's appearances."),
(t(14,44),'BUASMIS',"Happy New Year, everybody!"),(t(14,50),'CANA',"Happy New Year!")]
COL={'BUASMIS':(255,170,80),'CANA':(90,220,200),'SPELL-CHECKER':(180,180,255),'THE GHOST OF COMPANY GREED':(150,220,255),'SYSTEM':(255,90,90),'CRISBUPATER':(255,130,190)}
random.seed(3)
bg=Image.new('RGB',(W,H));d=ImageDraw.Draw(bg)
for y in range(H):
    k=y/H;d.line([(0,y),(W,y)],fill=(int(10+30*k),int(14+20*k),int(44+30*k)))
for _ in range(160):
    x,y=random.randrange(W),random.randrange(300);d.point((x,y),fill=(220,220,255))
d.ellipse((820,40,880,100),fill=(245,240,210))
d.ellipse((-200,330,1160,800),fill=(28,52,44))
def ease(a,b,s):return max(0,min(1,(s-a)/(b-a)))
def leaf(d,x,y,ang,l,c):
    pts=[]
    for i,side in [(i,1) for i in range(11)]+[(i,-1) for i in range(10,-1,-1)]:
        u=i/10;w=math.sin(math.pi*u)*l*.18*side
        px=x+math.cos(ang)*l*u-math.sin(ang)*w;py=y+math.sin(ang)*l*u+math.cos(ang)*w+l*.35*u*u
        pts.append((px,py))
    d.polygon(pts,fill=c)
def tree(d,s):
    x=150;base=440;h=25+75*ease(30,390,s)+100*ease(390,660,s)
    d.polygon([(105,440),(195,440),(180,500),(120,500)],fill=(185,95,60));d.rectangle((100,432,200,447),fill=(205,110,70))
    wd=5+11*ease(390,510,s);top=base-h
    d.polygon([(x-wd,base),(x+wd,base),(x+wd*.6,top),(x-wd*.6,top)],fill=(100,150,60))
    n=2 if s<510 else 4 if s<660 else 7
    for i,a in enumerate([-2.6,-.55,-2.1,-1.05,-3.0,-.15,-1.6][:n]):
        g=ease(100,200,s) if i==0 else ease(280,330,s) if i==1 else 1
        if g>0:leaf(d,x,top,a,(45+75*ease(60,700,s))*g,(70,170,75) if i%2 else (55,145,65))
    if 420<s<690: d.ellipse((x+10,top,x+34,top+38),fill=(140,60,160))
    if 660<s<825:
        for i in range(int(10*ease(660,700,s))):
            bx=x+8+(i%5)*9;by=top+15+(i//5)*18
            d.arc((bx-10,by-12,bx+14,by+16),20,170,fill=(255,220,50),width=7)
    cols=[(255,70,70),(255,215,60),(90,170,255),(255,255,255)]
    for i in range(int(36*ease(690,880,s))):
        u=i/36;px=x+math.sin(i*2.4)*(20+80*u);py=top-20+u*(h*.9)
        r=6 if i%4==0 else 3
        c=cols[(i+int(s*2))%4] if r==3 else cols[i%3]
        d.ellipse((px-r,py-r,px+r,py+r),fill=c)
    if s>800:
        d.polygon([(x+math.cos(-1.5708+i*.6283)*(20 if i%2==0 else 9),top-60+math.sin(-1.5708+i*.6283)*(20 if i%2==0 else 9)) for i in range(10)],fill=(255,230,90))
def fire(d,s):
    cx,cy=480,430
    r=80+6*math.sin(s*7)
    d.ellipse((cx-r*1.6,cy-5,cx+r*1.6,cy+45),fill=(90,60,40))
    for k,(c,sc) in enumerate([((230,80,30),1),((255,150,40),.7),((255,230,110),.4)]):
        for j in (-1,0,1):
            fl=math.sin(s*(9+j*2)+k+j*3)
            hh=(70+18*fl)*sc*(1 if j==0 else .7);x=cx+j*26*sc
            d.polygon([(x-24*sc,cy),(x+8*fl,cy-hh),(x+24*sc,cy),(x,cy+12*sc)],fill=c)
    d.line((420,445,545,418),fill=(110,70,40),width=16);d.line((415,418,540,445),fill=(95,60,35),width=16)
    for i in range(8):
        p=(s*.35+i/8)%1;d.point((cx+math.sin(i*5+s)*30*p+(i-4)*6,cy-60-p*120),fill=(255,190,90))
def person(d,x,y,c,s,name):
    m=int(s//15)%4;br=3*math.sin(s*math.pi/4)
    lean=[0,-18,0,18][m] if 60<s<390 else 0
    hx,hy=x+lean,y-95-br
    d.ellipse((x-55,y-15,x+55,y+18),fill=(105,70,140))
    d.ellipse((x-42,y-20,x+42,y+8),fill=(50,50,80))
    d.line((x,y-8,hx,hy+25),fill=c,width=38)
    up=m==0 and 60<s<390
    for q in (-1,1):
        end=(hx+q*45,hy-35) if up else (x+q*42,y-12)
        d.line((hx+q*12,hy+32,end[0],end[1]),fill=c,width=11)
    d.ellipse((hx-23,hy-23,hx+23,hy+23),fill=(245,205,165))
    for q in (-1,1):d.arc((hx+q*9-5,hy-5,hx+q*9+5,hy+3),200,340,fill=(40,30,30),width=2)
    d.arc((hx-8,hy+3,hx+8,hy+13),20,160,fill=(120,50,50),width=2)
    d.text((x,y+32),name,font=f1,fill=c,anchor='mm')
def wrap(d,text,w):
    out=[''];
    for word in text.split():
        n=(out[-1]+' '+word).strip()
        if d.textlength(n,font=f2)>w:out.append(word)
        else:out[-1]=n
    return out
def frame(s):
    im=bg.copy();d=ImageDraw.Draw(im)
    tree(d,s);fire(d,s)
    person(d,320,420,(90,220,200),s,'Cana');person(d,650,420,(255,170,80),s+.5,'Buasmis')
    if 510<s<542:
        gy=250+10*math.sin(s*3);a=ease(535,542,s)
        if a<=0:
            d.rectangle((452,gy-40,508,gy+25),fill=(190,235,255));d.pieslice((452,gy-70,508,gy-10),180,360,fill=(190,235,255))
            for i in range(4):d.rectangle((452+i*14,gy+25,459+i*14,gy+37),fill=(190,235,255))
            for ex in (466,488):d.rectangle((ex,gy-35,ex+8,gy-23),fill=(20,30,60))
        for i in range(60):
            if a>0:
                an=i*2.4;r=a*(30+i*2);px,py=480+math.cos(an)*r,gy+math.sin(an)*r*.7;d.ellipse((px-3,py-3,px+3,py+3),fill=(255,215,80))
            elif s<513:
                yy=random.Random(int(s*10)*99+i).randrange(400);d.line((0,yy,W,yy),fill=(70,130,230),width=1)
    if 576<s<625:
        d.ellipse((760,330,820,390),fill=(255,130,190));d.ellipse((775,345,785,355),fill=(30,20,40));d.ellipse((797,345,807,355),fill=(30,20,40))
        d.line((790,388,790,430),fill=(255,130,190),width=18);d.line((795,400,860,355),fill=(150,100,60),width=4)
        for k in range(2):d.rounded_rectangle((850+k*10,345-k*12,872+k*10,365-k*12),5,fill=(250,245,235))
    title=None
    if s<7:title='Banana Tree Christmas Radio\nEpisode 1: The Ghost of Company Greed'
    elif s>893:title='Happy New Year!'
    if title:d.multiline_text((480,110),title,font=f3 if s>893 else ImageFont.truetype(F%'-Bold',30),fill=(255,235,150),anchor='mm',align='center')
    cur=None
    for st,who,tx in L:
        if st<=s<st+max(6,len(tx)*.085):cur=(who,tx)
    if cur:
        lines=wrap(d,cur[1],860);top=18
        d.rounded_rectangle((30,top,930,top+46+28*len(lines)),12,fill=(8,8,20))
        d.text((50,top+10),cur[0],font=f1,fill=COL[cur[0]])
        for i,l in enumerate(lines):d.text((50,top+40+28*i),l,font=f2,fill=(240,240,245))
    elif 40<s<840 and not 500<s<630:
        d.text((480,40),'breathe in' if (s%8)<4 else 'breathe out',font=f2,fill=(200,205,235),anchor='mm')
    return im
def chunk(i):
    n=DUR*FPS//6
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','30','-pix_fmt','yuv420p',f'c{i}.mp4'],stdin=subprocess.PIPE)
    for k in range(i*n,(i+1)*n):p.stdin.write(frame(k/FPS).tobytes())
    p.stdin.close();assert p.wait()==0
def audio():
    R=22050;rng=np.random.default_rng(1);a=np.zeros(R*DUR,np.float32)
    noise=rng.standard_normal(len(a)).astype(np.float32)
    a+=np.convolve(noise,np.ones(60)/60,'same').astype(np.float32)*.12
    for p in rng.integers(0,len(a)-400,DUR*6):
        a[p:p+300]+=noise[p:p+300]*np.exp(-np.arange(300)/40)*rng.uniform(.02,.14)
    chords=[[50,53,57,60],[55,59,62,65],[48,52,55,59],[57,60,64,67]]
    for i in range(DUR//4):
        n=np.arange(R*4)/R;env=np.minimum(1,n/.05)*np.exp(-n*.7)
        g=.25 if 510<=i*4<540 else 1
        for j,m in enumerate(chords[i%4]):
            f=440*2**((m-69)/12);o=int(j*.06*R)
            tone=(np.sin(2*np.pi*f*n)+.3*np.sin(4*np.pi*f*n))*env*.055*g
            a[i*4*R+o:(i+1)*4*R]+=tone[:R*4-o]
    a[510*R:512*R]+=noise[:2*R]*.12
    with wave.open('a.wav','wb') as w:
        w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((np.clip(a,-1,1)*32767).astype(np.int16).tobytes())
if __name__=='__main__':
    for s in (20,515,590,860):frame(s).save(f'p{s}.png')
    with Pool(6) as p:p.map(chunk,range(6))
    audio()
    open('l.txt','w').write(''.join(f"file 'c{i}.mp4'\n" for i in range(6)))
    subprocess.check_call(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','l.txt','-i','a.wav','-c:v','copy','-c:a','aac','-b:a','80k','-shortest','/mnt/user-data/outputs/banana_tree_episode1.mp4'])
