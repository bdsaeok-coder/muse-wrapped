#!/usr/bin/env python3
"""뮤즈 인스타 연말결산 카드. 사용: python3 wrapped.py data.json [저장폴더]
data.json의 값만 바꾼다. 이 파일은 고치지 않는다. 값이 없는 카드는 건너뛴다."""
import json,math,os,re,sys,pathlib
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageFilter
HERE=pathlib.Path(__file__).resolve().parent
S=3;W,C,P,K="#3B0B14","#F4492F","#FFC6BF","#FFF4E6"
D=json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
OUT=pathlib.Path(sys.argv[2] if len(sys.argv)>2 else ".");OUT.mkdir(parents=True,exist_ok=True)
MADE,SKIP,FC=[],[],{}
THIN=False
BODY=HERE/"fonts/PretendardVariable.ttf";HEAD=HERE/"fonts/head.ttf"
if not HEAD.exists(): HEAD=BODY
def die(t): raise SystemExit("[데이터 오류] "+t)
def num(v,k):
    if v is None or v=="": return None
    if isinstance(v,bool) or not isinstance(v,(int,float)) or v<0 or v!=int(v): die(f"{k}: 0 이상의 정수여야 합니다. 받은 값 {v!r}")
    return int(v)
def months(k):
    v=D.get(k)
    if not v: return None
    if len(v)!=12: die(f"{k}: 1월부터 12월까지 12개여야 합니다. 받은 개수 {len(v)}")
    v=[num(x,k) or 0 for x in v]
    return v if sum(v) else None
def font(z,b):
    k=(round(z*S),b)
    if k not in FC:
        f=ImageFont.truetype(str(HEAD if b==1 else BODY),k[0])
        try: f.set_variation_by_axes([900 if b else 700])
        except Exception: pass
        FC[k]=f
    return FC[k]
_ok={}
def clean(t):
    # 글꼴에 없는 글자(이모지 등)는 네모로 찍히므로 뺀다
    o=""
    for c in str(t):
        if c not in _ok:
            f=font(20,0);_ok[c]=c==" " or bytes(f.getmask(c))!=bytes(f.getmask("\U0010FFFF"))
        o+=c if _ok[c] else ""
    return o.strip()
_hd={}
def pick(c,z,b):
    # b=1 큰 글자 글꼴, b=2 본문 글꼴의 가장 굵은 값, b=0 본문
    if b!=1 or HEAD==BODY: return font(z,b)
    if c not in _hd:
        f=font(20,1);_hd[c]=c==" " or(c!="•" and bytes(f.getmask(c))!=bytes(f.getmask("\U0010FFFF")))
    return font(z,1 if _hd[c] else 2)
def comma(n): return f"{n:,}"
def unit(n,mx):
    for u in(1,2,5,10,20,50,100,200,500,1000,2000,5000,10000):
        if math.ceil(n/u)<=mx: return u
    return math.ceil(n/mx)
def top_months(A):
    k=[i+1 for i,v in enumerate(A) if v==max(A)]
    return k
def gap(c,z,b,e): return 0 if b==1 and HEAD!=BODY and c in "0123456789," else e*z*S  # 바꾼 글꼴은 숫자를 붙이지 않는다
def wid(t,z,b,e): return (sum(pick(c,z,b).getlength(c)+gap(c,z,b,e) for c in t)-(gap(t[-1],z,b,e) if t else 0))/S
def T(d,x,y,t,z,b=0,fill=W,a="l",mx=None,e=-.045):
    t=clean(t)
    while mx and z>16 and wid(t,z,b,e)>mx: z-=1
    w=wid(t,z,b,e);x=(x-{"l":0,"m":w/2,"r":w}[a])*S;q=int(z*S*.016) if b and THIN else 0
    for c in t: f=pick(c,z,b);d.text((x,y*S),c,font=f,fill=fill,anchor="ls",stroke_width=q,stroke_fill=fill);x+=f.getlength(c)+gap(c,z,b,e)
def R(d,x,y,w,h,f,r=0): d.rounded_rectangle([x*S,y*S,(x+w)*S,(y+h)*S],r*S,fill=f)
def O(d,x,y,r,f=None,o=None,w=0): d.ellipse([(x-r)*S,(y-r)*S,(x+r)*S,(y+r)*S],fill=f,outline=o,width=int(w*S))
def new(c,h=764): m=Image.new("RGB",(1080*S,h*S),c);return m,ImageDraw.Draw(m)
def save(m,n,h=764): m.resize((1080,h),Image.LANCZOS).save(OUT/f"wrapped_{n}.png");MADE.append(n)
def path(s,n=26):
    o=[]
    for c,v in re.findall(r"([MCL])([^MCLZ]*)",s):
        v=[float(i) for i in re.findall(r"-?[\d.]+",v)];q=list(zip(v[::2],v[1::2]))
        if c!="C": o+=q;continue
        for j in range(0,len(q),3):
            a,(b,g,h)=o[-1],q[j:j+3]
            o+=[tuple((1-t)**3*a[i]+3*t*(1-t)**2*b[i]+3*t*t*(1-t)*g[i]+t**3*h[i] for i in(0,1)) for t in[k/n for k in range(1,n+1)]]
    return o
TS="M44,128 C40,102 62,92 88,96 C104,98 114,92 120,78 L150,96 C152,112 154,126 146,138 C138,150 118,148 98,148 C76,150 48,152 44,128"
NK="M108,104 C116,88 118,66 126,50 L160,72 C152,84 152,104 148,122"
HD="M120,56 C120,36 138,26 154,34 C168,41 184,54 192,64 C200,75 192,88 178,86 C166,85 160,82 150,84 C132,88 120,74 120,56"
ER="M134,38 C132,24 138,14 144,10 C150,18 154,28 150,38"
MN="M146,28 C130,20 112,30 112,48 C100,54 98,68 104,78 C92,84 90,98 98,108 C110,110 120,100 120,88 C128,82 130,70 126,62 C134,58 138,46 134,42 C142,42 150,38 146,28"
L4=["M62,136 L60,186","M82,140 L82,186","M122,140 L122,186","M140,134 L142,186"];TL="M48,112 C30,108 22,126 26,148 C28,160 20,166 14,168"
ST=["M66,150 C52,164 62,186 92,186","M126,136 L128,186","M142,132 L146,186"];TT="M40,160 C24,166 14,180 -2,184"
PO={"앉기":(ST,TT,6,0,-24,0),"올려보기":(ST,TT,6,0,-24,-12),"서기":(L4,TL,0,0),"인사":(L4[:3]+["M138,134 C154,140 166,134 168,120"],TL,-5,0),"졸기":(L4,"M48,112 C34,114 30,134 32,154",34,0),
"달리기":(["M60,136 C46,148 34,156 18,160","M74,140 C62,158 52,168 36,176","M128,140 C144,150 160,150 172,144","M140,132 C160,136 174,130 184,120"],"M48,112 C32,98 18,104 2,98",-8,-12)}
def mix(a,b,t): return "#"+"".join("%02x"%round(int(a[i:i+2],16)*(1-t)+int(b[i:i+2],16)*t) for i in(1,3,5))
def horse(d,pose,b,m,cx,ft,u):
    legs,tail,h,dy,tr0,hh=(PO[pose]+(0,0))[:6]
    def ro(x,y,a,p,q): a=math.radians(a);x-=p;y-=q;return p+x*math.cos(a)-y*math.sin(a),q+x*math.sin(a)+y*math.cos(a)
    def tr(q,hd=0):
        o=[]
        for x,y in q:
            if hd==2: x,y=ro(x,y,hh,106,104)
            if hd in(1,2): x,y=ro(x,y,h,122,92)
            if hd==3: x,y=ro(x,y,tr0,134,140)
            o.append(((cx+(x-97)*u)*S,(ft+(y+dy-193.5)*u)*S))
        return o
    def st(s,w,f,hd=0,cut=0):
        q=path(s,60) if "C" in s else [tuple(a+(e-a)*k/60 for a,e in zip(*path(s))) for k in range(61)]
        q=tr(q[int(len(q)*cut):],hd);z=w*u*S/2;d.line(q,fill=f,width=max(1,round(z*2)),joint="curve")
        for x,y in q: d.ellipse([x-z,y-z,x+z,y+z],fill=f)
    def el(x,y,a,e,f): d.polygon(tr([(x+a*math.cos(k*math.pi/24),y+e*math.sin(k*math.pi/24)) for k in range(48)],2),fill=f)
    st(tail,15,m)
    for l in legs: st(l,15,b);st(l,15.5,m,0,.91)
    d.polygon(tr(path(TS),3),fill=b)
    for s,k in((NK,1),(ER,2),(HD,2)): d.polygon(tr(path(s),k),fill=b)
    d.polygon(tr(path(MN),2),fill=m)
    if pose=="졸기": st("M150,58 C154,62 158,62 162,58",4,m,2)
    else: el(156,57,4.2,5.4,m);el(157.6,55,1.4,1.4,"#ffffff")
    el(186,69,2.4,2.4,m);st("M176,79 C180,79.7 183.3,78.7 186,76",3,m,2);el(160,71,6,4,mix(P,b,.15))
def pic(m,p,x,y,w,h):
    if p and os.path.exists(p):
        i=ImageOps.fit(Image.open(p).convert("RGB"),(int(w*S),int(h*S)),Image.LANCZOS)
        m.paste(i.filter(ImageFilter.GaussianBlur(11*S)) if BLUR else i,(int(x*S),int(y*S)))
    else: R(ImageDraw.Draw(m),x,y,w,h,P)
def ribbon(d,x,y,w,h,f,k=.24): d.polygon([(a*S,b*S) for a,b in((x,y),(x+w,y),(x+w,y+h),(x+w/2,y+h*(1-k)),(x,y+h))],fill=f)
def heart(d,cx,cy,w,f):
    r=w*.27
    for x in(cx-w*.23,cx+w*.23): O(d,x,cy-w*.13,r,f)
    d.polygon([(a*S,b*S) for a,b in((cx-w*.455,cy+w*.015),(cx,cy+w*.47),(cx+w*.455,cy+w*.015),(cx,cy-w*.1))],fill=f)
def symbol(d,k):
    if k=="하트": heart(d,866,290,330,C)
    elif k=="스토리": O(d,866,290,160,None,C,38);O(d,866,290,92,C)
    elif k=="달": O(d,866,290,165,C);O(d,940,240,143,P)
    elif k=="해": O(d,850,290,120,C);[d.line([((850+math.cos(a)*158)*S,(290+math.sin(a)*158)*S),((850+math.cos(a)*205)*S,(290+math.sin(a)*205)*S)],fill=C,width=30*S) for a in[i*math.pi/4 for i in range(8)]]
    else: ribbon(d,720,0,280,590,C,.186)
def dots(d,n,x,y,w,h,kind,f):
    """아이콘 n개를 칸에 채운다. 160개가 넘으면 하나가 여러 개를 뜻하고 그 단위를 돌려준다"""
    u=unit(n,160);q=math.ceil(n/u);c=5 if q<=15 else 10 if q<=60 else 20;g=w/c;t=20/c;v=31 if c==20 else g
    for i in range(q):
        a,b=x+i%c*g,y+i//c*v
        ribbon(d,a,b,g*.63,22*(t if t==1 else t*.85),f) if kind=="책갈피" else O(d,a+7*t,b+(11 if t==1 else 8*t),7.4*t,None,f,2.4*t**.7)
    return u
YEAR=str(D.get("연도") or 2026);BLUR=bool(D.get("사진흐림"));HIDE=bool(D.get("계정가리기"))
def mask(a):
    a="@"+str(a).lstrip("@")
    return a[:4]+"•"*max(3,min(7,len(a)-4)) if HIDE else a
A=[(mask(a["계정"]),num(a["수"],"최애계정")) for a in(D.get("최애계정") or []) if a.get("수")][:5]
if any(A[i][1]<A[i+1][1] for i in range(len(A)-1)): die("최애계정: 많은 순서로 적어야 합니다")
PM,SM=months("월별글"),months("월별스토리")
posts=sum(PM) if PM else None;stories=sum(SM) if SM else None
hearts=num(D.get("올해하트"),"올해하트");htxt=None if hearts is None else comma(hearts)+("+" if D.get("하트더있음") else "")
nick=clean(D.get("별명") or "");base=pathlib.Path(sys.argv[1]).resolve().parent
def photos(k,n): return [str(base/p) for p in(D.get(k) or []) if (base/p).exists()][:n]
TP=sorted([(t["주제"],num(t["수"],"관심주제")) for t in(D.get("관심주제") or []) if t.get("주제") and t.get("수")],key=lambda q:-q[1])[:3]
# 1 결산 카드
if nick and(htxt or stories or posts):
    m,d=new(W)
    if A: R(d,-196,100,420,584,K,30);T(d,192,196,comma(A[0][1]),92,1,C,"r",mx=180);T(d,192,244,"올해의 최애",28,a="r");horse(d,"달리기",W,P,92,560,1.05)
    q,l=(stories,"올린 스토리") if stories else(posts,"올린 글") if posts else(hearts,"누른 하트")
    if q:
        R(d,856,100,420,584,P,30);T(d,886,196,comma(q),92,1,mx=180);T(d,886,244,l,28)
        for i in range(min(63,q)): O(d,902+i%7*30,636-i//7*36,12.5,None,C,4)
    x,y=330,52;R(d,x,y,420,660,C,30);T(d,x+32,y+56,YEAR,34,1,K);T(d,x+388,y+56,"인스타 결산",26,0,K,"r");R(d,x+32,y+82,356,268,P,18);horse(d,"인사",C,W,x+210,y+350,1.28)
    T(d,x+32,y+398,"올해 나는",26,0,K)
    if D.get("별명가리기"): R(d,x+32,y+412,356,58,W,8);T(d,x+210,y+451,"곧 공개",28,0,P,"m")
    else: T(d,x+30,y+462,nick,60,1,K,mx=356)
    for i,(a,b) in enumerate([(a,b) for a,b in(("하트",htxt),("스토리",stories and comma(stories)),("올린 글",posts and comma(posts))) if b]): T(d,x+32,y+526+i*46,a,28,0,K);T(d,x+388,y+526+i*46,b,36,1,K,"r")
    save(m,1)
else: SKIP.append("1 결산 카드: 별명이나 숫자가 없음")
# 2 최애 입장권
if A:
    m,d=new(C);o=0 if len(A)>1 else 91;R(d,56,56+o,968,470,K,26);O(d,724,56+o,24,C);O(d,724,526+o,24,C)
    for i in range(22): O(d,724,102+i*18+o,3,C)
    T(d,96,124+o,YEAR+" 올해의 최애 입장권",34);T(d,90,250+o,A[0][0],104,1,C,mx=590,e=-.055);horse(d,"달리기",C,W,400,512+o,1.2)
    T(d,874,124+o,"올해 누른 하트" if not D.get("저장포함") else "올해 하트와 저장",28,a="m");T(d,874,266+o,comma(A[0][1]),142,1,a="m",mx=250,e=-.06);R(d,790,302+o,168,56,C,28);T(d,874,341+o,"올해 1위",30,1,K,"m")
    x=780;i=0;B=[5,3,8,3,3,6,10,3,5,3,8,5,3,3,10,3,6,3,5,8,3,5]
    while x<966: d.rectangle([x*S,(402+o)*S,min(x+B[i%22],966)*S,(482+o)*S],fill=W);x+=B[i%22]+5;i+=1
    r=A[1:];w=(968-24*(len(r)-1))/max(len(r),1)
    for i,(n,v) in enumerate(r): x=56+i*(w+24);R(d,x,566,w,150,W,18);T(d,x+22,606,f"{i+2}위",26,1,P);T(d,x+20,664,comma(v),52,1,K);T(d,x+22,698,n,24,0,P,mx=w-39)
    save(m,2)
else: SKIP.append("2 최애 입장권: 최애계정 없음")
# 3 별명
if nick:
    m,d=new(P);T(d,56,84,"올해 당신은",38);p=nick.split()
    if len(p)>2:
        c=min(range(1,len(p)),key=lambda i:abs(len(" ".join(p[:i]))-len(" ".join(p[i:]))));p=[" ".join(p[:c])," ".join(p[c:])]
    z=min([190]+[next(z for z in range(190,39,-2) if wid(t,z,1,-.07)<=600 or z<=40) for t in p])
    g=z;y0=290+(190-z)*.35 if len(p)==2 else 370
    for i,t in enumerate(p): T(d,50,y0+i*g,t,z,1,C,mx=600,e=-.07)
    if D.get("별명한줄"): T(d,56,566,D["별명한줄"],36,mx=640)
    for i,t in enumerate((D.get("관심주제") or [])[:3]): T(d,56+i*190,660,t["주제"],28,mx=172);T(d,56+i*190,714,comma(num(t["수"],"관심주제")),50,1,mx=172)
    symbol(d,D.get("상징"));horse(d,"올려보기",C,W,652,764,.8);save(m,3)
else: SKIP.append("3 별명: 별명 없음")
# 4 올린 글
if PM:
    m,d=new(K);A5=PM;k=top_months(A5);T(d,56,84,f"올해 올린 글 {comma(posts)}개",38)
    T(d,52,186,f"{k[0]}월에 제일 바빴어요" if len(k)==1 else f"{k[0]}월과 {k[1]}월에 바빴어요" if len(k)==2 else "한 해 내내 꾸준했어요",88,1,C,mx=968,e=-.06)
    F=photos("글사진",6);w=(968-60)/6
    for i,p in enumerate(F): pic(m,p,56+i*(w+12),222,w,w*1.25)
    c=968/12;H=234 if F else 440;q=H/max(A5);lo=max(i for i in range(12) if A5[i]==min(A5))
    for i,v in enumerate(A5):
        x=56+i*c
        if v: R(d,x+5,716-v*q,c-10,v*q,C if i+1 in k else P)
        T(d,x+c/2,750,f"{i+1}월",24,0,a="m")
        if i+1 in k: T(d,x+c/2,758-v*q,comma(v),34,1,K,"m",mx=c-14)
    if A5[lo]*q<H*.75: horse(d,"졸기",C,W,56+(lo+.5)*c-4,718-A5[lo]*q,.5)
    save(m,4)
elif TP:
    m,d=new(K);T(d,56,84,"내가 제일 빠진 주제",38);T(d,52,200,TP[0][0],110,1,C,mx=968,e=-.06)
    H=min(150,430/len(TP));mxv=TP[0][1]
    for i,(t,v) in enumerate(TP):
        y=262+i*(H+16);w=max(968*v/mxv,120);R(d,56,y,w,H,C if i==0 else P,18)
        lw=wid(clean(t),36,0,-.045)+48;inn=w>lw+190
        T(d,84 if inn else 56+w+20,y+H/2+13,t,36,0,K if inn and i==0 else W)
        T(d,56+w-28 if inn else 56+w+lw-10,y+H/2+19,comma(v),52,1,K if inn and i==0 else W,"r" if inn else "l")
    horse(d,"올려보기",W,C,940,764,.62);save(m,4)
else: SKIP.append("4 올린 글: 올해 올린 글과 관심주제가 없거나 조회하지 못함")
# 5 스토리
if SM:
    m,d=new(W);c=968/12;k=top_months(SM);lo=SM.index(min(SM));T(d,52,214,comma(stories),220,1,K,mx=640,e=-.06)
    T(d,1024,84,(f"{k[0]}월이 최다" if len(k)==1 else f"{k[0]}월과 {k[1]}월이 최다" if len(k)==2 else "한 달 최다"),36,0,C,"r");T(d,1024,132,f"{comma(max(SM))}개",36,0,C,"r")
    u=unit(max(SM),100);N=[math.ceil(v/u) for v in SM];per,rr,sx,h,lw=(1,29,0,64,6) if max(N)<=6 else(2,16.5,37,37,4) if max(N)<=24 else(4,8.6,18,28.5,2.6) if max(N)<=64 else(5,6.6,14.6,22,2.1)
    if u>1: T(d,1024,180,f"동그라미 하나 = {u}개",26,0,P,"r")
    for i,v in enumerate(N):
        f=C if i+1 in k else P
        for j in range(v): O(d,56+(i+.5)*c-(per-1)*sx/2+j%per*sx+(.67 if per==4 else 0),709-rr-j//per*h+(-.4 if per>=4 else 0),rr,None,f,lw)
        T(d,56+(i+.5)*c,750,f"{i+1}월",24,0,f,"m")
    top=max(math.ceil(N[i]/per) for i in(max(lo-1,0),lo,min(lo+1,11)))
    if top*h<=350: horse(d,"달리기",K,C,min(max(56+(lo+.5)*c,96),984),700-top*h-4,.5)
    save(m,5)
else: SKIP.append("5 스토리: 올해 올린 스토리가 없거나 조회하지 못함")
# 6 두 얼굴
a,b=D.get("혼자") or {},D.get("남들") or {};na,nb=num(a.get("수"),"혼자"),num(b.get("수"),"남들")
if na and nb and a.get("별명") and b.get("별명"):
    m,d=new(C);R(d,48,44,484,800,W,30);R(d,548,44,484,800,K,30)
    T(d,84,104,"혼자 있을 때 나는",32,0,P);T(d,80,190,a["별명"],72,1,K,mx=412);T(d,84,244,a.get("설명",""),30,0,P,mx=412)
    u=dots(d,na,86,284,412,248,"책갈피",P)
    if u>1: T(d,84,564,f"책갈피 하나 = {u}개",24,0,P)
    T(d,84,626,"저장한 글",28,0,P);T(d,80,712,comma(na)+"개",84,1,K,mx=230);horse(d,"졸기",C,K,416,764,.92)
    T(d,584,104,"남들 앞에서 나는",32);T(d,580,190,b["별명"],72,1,C,mx=412,e=-.065);T(d,584,244,b.get("설명",""),30,mx=412)
    F=photos("스토리사진",3)
    if len(F)==3:
        for i,p in enumerate(F): pic(m,p,584+i*140,284,132,235)
    else:
        u=dots(d,nb,584,284,412,248,"스토리",C)
        if u>1: T(d,584,564,f"동그라미 하나 = {u}개",24)
    T(d,584,626,"올린 스토리",28);T(d,580,712,comma(nb)+"개",84,1,C,mx=230);horse(d,"서기",C,W,916,764,.92);save(m,6)
else: SKIP.append("6 두 얼굴: 저장 주제나 스토리 주제가 없음")
# 7 세로 스토리 카드 1080x1920. 인스타 화면 단추에 가리는 위 260, 아래 340은 비운다
if nick and(htxt or A or TP):
    m,d=new(W,1920);nz=min(168,next((z for z in range(168,39,-2) if wid(nick,z,1,-.06)<=900),40))
    st7=[(a,b) for a,b in(("하트",htxt),("스토리",stories and comma(stories)),("올린 글",posts and comma(posts))) if b]
    L7=[q for q in(("올해의 최애",[a for a,_ in A[:3]]),("관심 주제",[t for t,_ in TP])) if q[1]]
    rows=max([len(q[1]) for q in L7] or [0]);tot=60+430+104+nz+(170 if st7 else 0)+(110+rows*62 if L7 else 0)
    y=260+max(0,(1320-tot)/2)
    T(d,90,y+34,YEAR,46,1,K);T(d,990,y+32,"인스타 결산",36,0,K,"r");y+=60
    R(d,90,y,900,430,P,36);horse(d,"인사",C,W,540,y+430,2.05);y+=430
    T(d,92,y+76,"올해 나는",38,0,P);T(d,86,y+88+nz*.86,nick,nz,1,C,mx=900,e=-.06);y+=104+nz
    if st7:
        g=900/len(st7)
        for i,(a,b) in enumerate(st7): T(d,92+i*g,y+50,a,34,0,P);T(d,90+i*g,y+126,b,80,1,K,mx=g-24)
        y+=170
    if L7:
        d.rectangle([90*S,(y+14)*S,990*S,(y+17)*S],fill=mix(W,P,.35));g=900/len(L7)
        for i,(a,v) in enumerate(L7):
            T(d,92+i*g,y+76,a,34,0,P)
            for j,t in enumerate(v): T(d,92+i*g,y+144+j*62,f"{j+1}",40,1,C);T(d,130+i*g,y+144+j*62,t,40,0,K,mx=g-66)
    save(m,7,1920)
else: SKIP.append("7 스토리 카드: 별명이나 숫자가 없음")
print("만든 카드:",", ".join(f"wrapped_{n}.png" for n in MADE) or "없음")
for t in SKIP: print("건너뜀:",t)
