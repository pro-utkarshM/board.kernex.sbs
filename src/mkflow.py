import sys,math,json,random
dims={l.split()[0]:(int(l.split()[1]),int(l.split()[2])) for l in open(sys.argv[1])}
FACES=json.load(open(sys.argv[4]))
for k in ['06','13','24','29','44','45','46','51','73']: FACES.pop(k,None)
FACES['55']=[50,44,1]
# style: highlight | paper | over (pale-blue pen on the photo) | letter (white ink on a b/w photo)
# notes are verbatim lines from utkkarsh.substack.com, credited by post title
LIVES="the lives i didn&rsquo;t live";WORLD="if the world doesn&rsquo;t please you&hellip;"
TITLES=["talking kernels","where the robots start","the hills","the people","campus roads, after rain","4:21 a.m.","dressed up, occasionally","where it started"]
SRC=[LIVES,LIVES,WORLD,"between moments",WORLD,"4:21 a.m. thoughts about the universe","in my own head",LIVES]
themes=[
 ("highlight",["pulled toward","the layers","nobody looks at."],None,["28","47","46"],["04","27","74","48","49","76"]),
 ("paper",["i almost never got anything","back together.","that was never the point."],None,["25","73","14"],["13","01","18","44","62","03"]),
 ("over",["you notice the light outside.","you step out, not because","it&rsquo;s productive,","but because it feels right."],"32",[],["68","69","65","05","06","09","66","70","71","31","07","67"]),
 ("letter",["so i look to friends and strangers","around me, because when we connect","at least the time seems less lonely."],"53",[],["43","56","24","54","55","52","41","20","21","16","29","26","11","12","15","75","51","45"]),
 ("paper",["some days it looks like progress.","some days it looks like rest."],None,["35","02","40","61"],["36","37","33","42","60","50"]),
 ("letter",["it&rsquo;s 4:21 in the morning","and i haven&rsquo;t slept.","the kind of quiet that only exists","before sunrise, when even time","itself feels slower."],"57",[],["39","17","30","38","34"]),
 ("highlight",["there&rsquo;s space to be playful","between taking","things seriously."],None,["59","22","19"],["23","10","08","58"]),
 ("over",["i wasn&rsquo;t being anything yet.","i was taking things apart."],"64",[],["63","72"]),
]

# One continuous flow, no pages. Units: x and widths in strip heights (H), y and heights in % of H.
rng=random.Random(7)
ar=lambda p:dims[p][0]/dims[p][1]
items=[];x=0.0;z=[10]
def pos(p): return f' style="object-position:{FACES[p][0]}% {FACES[p][1]}%"' if p in FACES else ""
def fig(p,X,Y,h,cls=""):
    r=random.Random(int(p)*7919); a=min(1.55,max(.62,ar(p))); w=h/100*a
    c=[cls] if cls else []; k=r.random()
    if k<.38: c.append("print")
    elif k<.58: c.append("blackf")
    if r.random()<.4: c.append("tape")
    z[0]+=1
    items.append(f'<figure class="{" ".join(c)}" style="left:calc(var(--ph)*{X:.3f});top:{Y:.1f}%;width:calc(var(--ph)*{w:.3f});height:{h:.1f}%;--r:{r.uniform(-3.5,3.5):.2f}deg;--tr:{r.uniform(-8,8):.1f}deg;z-index:{z[0]+r.randint(-3,3)}">'
                 f'<img src="img/{p}.webp" width="{dims[p][0]}" height="{dims[p][1]}" alt="" loading="lazy"{pos(p)}></figure>')
    return w
def sheet(X,w):
    k=rng.choice(["black","grey"])
    items.append(f'<i class="sheet {k}" style="left:calc(var(--ph)*{X:.3f});top:{rng.uniform(8,30):.0f}%;width:calc(var(--ph)*{w:.3f});height:{rng.uniform(40,60):.0f}%;--r:{rng.uniform(-5,5):.1f}deg"></i>')
def flow(ps):
    """lay photos left to right: portraits stand tall alone, landscapes stack in twos; every column overlaps the last"""
    global x
    i=0
    while i<len(ps):
        p=ps[i]
        if rng.random()<.22: sheet(x-.05,rng.uniform(.4,.7))
        if ar(p)<1 or i==len(ps)-1 or rng.random()<.25:
            h=rng.uniform(58,80) if ar(p)<1 else rng.uniform(44,58)
            w=fig(p,x,rng.uniform(4,96-h),h); x+=w*rng.uniform(.72,.9); i+=1
        else:
            h1,h2=rng.uniform(38,48),rng.uniform(36,46); dx=rng.uniform(-.06,.1)
            w1=fig(p,x,rng.uniform(3,10),h1); w2=fig(ps[i+1],x+dx,rng.uniform(52,58),h2)
            x+=max(w1,w2+dx)*rng.uniform(.74,.9); i+=2
        x+=rng.uniform(-.02,.04)
def block(html,w):
    global x
    items.append(f'<div class="blk" style="left:calc(var(--ph)*{x:.3f});width:calc(var(--ph)*{w:.3f})">{html}</div>'); x+=w
# opening: a small taped card, not a spread; the first photos lap over its edge
x=.05
items.append('<div class="card" style="left:calc(var(--ph)*.05)"><div class="mast">board.</div><p class="hand big">not a portfolio. just proof i was there.</p><p class="tiny">utkarsh maurya &middot; 76 photographs &middot; 2026</p><svg class="doodle star" viewBox="0 0 60 60" aria-hidden="true"><path d="M30 4l7 18 19 1-15 12 6 19-17-11-16 11 6-19L4 23l19-1z"/></svg></div>')
x=.6
def label(t):
    # section title on a strip of masking tape, stuck over whatever is underneath
    items.append(f'<span class="lbl" style="left:calc(var(--ph)*{x+.02:.3f});{("top:1.5%","bottom:1.5%")[t%2]};--r:{rng.uniform(-4,4):.1f}deg">{t+1:02d} &middot; {TITLES[t]}</span>')
for t,(style,lines,hero,a,b) in enumerate(themes):
    src=f'<small class="src">&mdash; {SRC[t]}</small>'
    label(t)
    if hero:
        W,Hh=dims[hero]; w=min(1.4,max(.62,W/Hh))*.94; z[0]+=1
        cls=("n-over" if style=="over" else "n-letter")+(" low" if t==7 else "")
        items.append(f'<div class="hw" style="left:calc(var(--ph)*{x:.3f});width:calc(var(--ph)*{w:.3f});--pw:calc(var(--ph)*{w:.3f});z-index:{z[0]}"><figure class="hero{" bw" if style=="letter" else ""}"><img src="img/{hero}.webp" width="{W}" height="{Hh}" alt="" loading="lazy"{pos(hero)}></figure><div class="{cls}">{"<br>".join(lines)}{src}</div></div>')
        x+=w*.92
        flow(a+b)
    else:
        ps=a+b; k=len(ps)//2
        flow(ps[:k])
        # the note lands on top of the photos around it
        z[0]+=1; nx=x-.25
        if style=="highlight":
            body="".join(f'<span style="margin-left:{(i*7)%18}%">{l}</span>' for i,l in enumerate(lines))
            items.append(f'<div class="n-hl" style="left:calc(var(--ph)*{nx:.3f});top:{rng.uniform(56,66):.0f}%;width:calc(var(--ph)*.38);z-index:{z[0]+5}"><i class="dot a"></i>{body}<i class="dot b"></i>{src}</div>')
        else:
            items.append(f'<div class="n-paper" style="left:calc(var(--ph)*{nx:.3f});top:{rng.uniform(58,66):.0f}%;width:calc(var(--ph)*.4);--r:{(-3,2.5)[t%2]}deg;z-index:{z[0]+5}"><span class="no">{t+1:02d}</span>{"<br>".join(lines)}{src}</div>')
        x+=.08
        flow(ps[k:])
x+=.12
block('<div class="intro"><p class="hand big">how does this work.<br>i still mostly just want to know.</p><p class="tiny">&mdash; the lives i didn&rsquo;t live</p><p class="hand more">more words &rarr; <a href="https://utkkarsh.substack.com" target="_blank" rel="noopener">utkkarsh.substack.com</a></p></div>',.7)
print("photos",sum('<img' in i for i in items),"width",round(x,2),file=sys.stderr)
out=f'<div class="roll" style="width:calc(var(--ph)*{x+.06:.3f})">'+"\n".join(items)+'</div>'
open(sys.argv[3],"w").write(open(sys.argv[2]).read().replace('<div class="roll">\n{{BOOK}}\n</div>',out))
