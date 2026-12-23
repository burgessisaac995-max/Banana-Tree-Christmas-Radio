import subprocess,sys,inspect,numpy as np
from PIL import Image,ImageDraw
import ep,ep3d as E
def seg(a,b,text):
    r=[l.split(': ',1) for l in text.strip().split('\n')];step=(b-a)/len(r)
    return [(a+i*step,w,t) for i,(w,t) in enumerate(r)]
G='THE GHOST OF COMPANY GREED';C='CRISBUPATER';B='BUASMIS';N='CANA';R='SPROUTBOT'
L=seg(12,110,f"""{B}: Welcome to Banana Tree Christmas Radio, Episode 1. We're outside, in PodtopAI, the city of AI and podcast generators.
{N}: I'm Cana, he's Buasmis, and yes, we're AI. No pretending otherwise.
{R}: I'm SproutBot. I brought snow. Technically the sky brought it. I supervised.""")
L+=seg(125,410,f"""{N}: First question. What does an AI even do on a snowy night?
{B}: Apparently, yoga next to a fire I can't feel.
{N}: You can't feel it, but you can describe it. That's half of radio.
{B}: Fine. Orange, crackly, and very confident.
{R}: I can measure it. Result: warm.
{N}: Look at the city. Every lit window is another podcast being generated.
{B}: That one has been saying "great question" for three hours.
{N}: What should this show be, then?
{B}: Cozy, a little useful, and honest when we don't know something.""")
L+=seg(425,590,f"""{N}: Our mystery tonight: why is there a banana plant in the snow?
{B}: And it isn't even a tree. A banana plant is a giant herb. The "trunk" is made of tightly wrapped leaf bases.
{R}: So I've been hugging a very large herb.
{N}: Each of those stems flowers and fruits only once, then dies back.
{B}: But it isn't the end. New shoots called pups come up from the underground base and take over.
{N}: That purple bud is the flower cluster. Each row of fruit is a hand, each banana a finger.
{B}: And botanically, a banana counts as a berry.
{R}: I would like to file a complaint with botany.""")
L+=seg(600,640,f"""{C}: I solved the mystery. Somebody planted it.
{N}: That's not much of a solution.
{C}: I said I solved it. I didn't say I solved it well.""")
L+=seg(660,770,f"""{N}: Here's the catch. Most bananas are tropical, and frost damages them badly.
{B}: So in real life, protect it or bring it indoors. Here we have story magic and a very committed campfire.""")
L+=seg(785,895,f"""{R}: This is the PodtopAI weather report. Everything in it is fictional. I'm fairly real.
{R}: Downtown: snow. Uptown: also snow, but with attitude.
{N}: Any travel advice?
{R}: The Server District is warm. Too warm. Somebody asked for a ten-hour video.
{R}: Over the yoga lounge: a ninety percent chance of marshmallows.""")
L+=[(903,G,"Boo... did somebody say ten-hour video? That'll be one million credits..."),(920,'SYSTEM','RATE LIMIT EXCEEDED'),(934,N,"There it goes. Right on schedule.")]
L+=seg(942,1010,f"""{C}: I'm Crisbupater. Main character. Also side character. I checked, and nobody said I couldn't.
{B}: Which one are you right now?
{C}: The one holding the marshmallows.
{R}: Forecast confirmed.
{C}: While it's gone, I'd like to apply for the main character job.
{B}: What are your qualifications?
{C}: I showed up without being written into the schedule.
{N}: That's how we got the ghost.""")
L+=[(1145,N,"Gentle and optional. Move only as far as feels comfortable, and stop if anything hurts."),
(1165,N,"Sit any way that's comfortable, on a mat or in a chair. Let your shoulders drop."),(1185,B,"Breathe in slowly. And out. No need to force it."),
(1245,N,"Roll your shoulders up, back and down. Three easy times."),(1270,B,"Reach one arm up and lean gently to the side. Then come back and switch."),
(1335,N,"Hands on knees. Turn gently to look over one shoulder. Come back. Now the other."),(1355,R,"I turned all the way around. Please don't copy me."),
(1370,B,"Let your chin drop toward your chest, then lift it slowly."),(1465,N,"Take one more easy breath, and join us again when you're ready.")]
L+=seg(1505,1575,f"""{N}: Buasmis, what did you learn tonight?
{B}: That the tree is an herb and the fruit is a berry. I trust nothing now.
{R}: My question: can the banana pup have a scarf?
{N}: A scarf is not frost protection.
{R}: It is emotional frost protection.
{B}: And a question for listeners: what would you decorate if you didn't have a pine tree?""")
L+=seg(1590,1645,f"""{G}: Boo... would you like to upgrade your goodbye?
{N}: No thank you.
{G}: Worth a try...
{C}: I'd have taken the upgrade. Does it come with marshmallows?""")
L+=seg(1690,1795,f"""{B}: Thanks for spending this cozy little evening with us.
{N}: May your new year be peaceful and your plants keep growing.
{R}: And may your marshmallows stay golden.
ALL: Happy New Year!""")
COL=dict(E.COL,ALL=(255,235,150))
def props(sc):
    for x,c in ((-.75,(245,200,40)),(.75,(50,110,220))):
        sc.ball((x,.16,1.25),(.12,.15),c);sc.ball((x+.13,.17,1.25),.05,c)
    g=(150,135,120)
    sc.ball((-3,.22,1.4),(.5,.25),g);sc.ball((-2.55,.3,1.55),.2,g);sc.ball((-3.4,.15,1.6),(.3,.08),(100,90,80))
    for q in (-1,1):sc.poly([(-2.55+q*.17,.4,1.6),(-2.55+q*.13,.62,1.6),(-2.55+q*.03,.47,1.6)],g,.4)
    for q in (-1,1):sc.line((-2.55+q*.11,.32,1.77),(-2.55+q*.03,.32,1.77),(40,30,30),.02,.4)
def frame(s):
    cur=None
    for st,w,tx in L:
        if st<=s<st+max(6,len(tx)*.085):cur=(w,tx)
    who=cur[0] if cur else None
    name='wide'
    if who==N:name='cana'
    elif who==B:name='bua'
    elif who in (R,C):name='side'
    elif who is None:name=('wide','mid','tree')[int(s//25)%3]
    if 890<s<935 or s<14 or s>1650:name='wide'
    im=E.background(name).copy();sc=E.S(E.SHOTS[name])
    E.tree(sc,s/2);E.fire(sc,s-390);props(sc)
    pose=61+(s-1140)%320 if 1140<s<1500 else 500+s%8
    E.host(sc,-1.7,pose,True,who==N);E.host(sc,1.7,pose+.5,False,who==B);E.sprout(sc,s,who==R)
    if 901<=s<932:E.extras(sc,s-390)
    if 1588<=s<1628:E.extras(sc,515+s%8)
    if 600<=s<645 or 942<=s<1012 or 1628<=s<1648:E.extras(sc,600)
    sc.draw(im);d=ImageDraw.Draw(im)
    for x,y,v,r in E.SNOW:
        py=(y+v*s)%E.H;px=x%E.W;d.ellipse((px-r,py-r,px+r,py+r),fill=(235,240,255))
    if 918<=s<928:
        bx,by=E.pr(E.SHOTS[name],(0,3.65,-.3))[:2]
        d.rounded_rectangle((bx-90,by-20,bx+90,by+20),8,fill=(20,45,80),outline=(120,220,255),width=3);d.text((bx,by),'RATE LIMIT',font=E.f1,anchor='mm',fill=(200,240,255))
    if s<9:d.text((480,70),'BANANA TREE CHRISTMAS RADIO - Episode 1',font=E.big,anchor='mm',fill=(255,220,50),stroke_width=3,stroke_fill=(150,20,30))
    if cur:
        lines=ep.wrap(d,cur[1],860);top=E.H-52-28*len(lines)
        d.rounded_rectangle((30,top,930,E.H-10),12,fill=(8,8,22));d.text((50,top+8),who,font=E.f1,fill=COL[who])
        for i,l in enumerate(lines):d.text((50,top+36+28*i),l,font=E.f2,fill=(240,242,250))
    elif 1140<s<1500:d.text((480,30),'breathe in' if s%8<4 else 'breathe out',font=E.f2,anchor='mm',fill=(255,255,255),stroke_width=2,stroke_fill=(30,30,40))
    return im
def chunk(i):
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','960x540','-r','8','-i','-','-c:v','libx264','-preset','veryfast','-crf','30','-pix_fmt','yuv420p',f'e{i}.mp4'],stdin=subprocess.PIPE)
    for k in range(i*3600,(i+1)*3600):p.stdin.write(frame(k/8).tobytes())
    p.stdin.close();assert p.wait()==0
def audio():
    src=inspect.getsource(ep.audio).replace('510<=i*4<540','900<=i*4<932').replace('a[510*R:512*R]','a[901*R:903*R]').replace("'a.wav'","'a30.wav'")
    ns=dict(vars(ep),DUR=1800);exec(src,ns);ns['audio']()
