import math,random
random.seed(7)
N,C,K,R="#002544","#BB6841","#F8F5EE","#292F3B"
def leaf(cx,cy,ang,L,W,a,b):
    t=math.radians(ang); ux,uy=math.cos(t),math.sin(t); px,py=-uy,ux
    tip=(cx+ux*L,cy+uy*L); base=(cx,cy)
    m=(cx+ux*L*0.45,cy+uy*L*0.45)
    s1=(m[0]+px*W,m[1]+py*W); s2=(m[0]-px*W,m[1]-py*W)
    f=lambda pts,fill:f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)}" fill="{fill}" stroke="{N}" stroke-width="2" stroke-linejoin="round"/>'
    return f([base,s1,tip],a)+f([base,tip,s2],b)
parts=[]
# الجذع والأغصان (أوجه أوريغامي)
trunk=[((470,917),(500,560),(515,917),R),((515,917),(500,560),(560,917),N),((430,917),(480,860),(480,917),R),((510,917),(510,860),(610,917),N)]
for a,b,c,col in trunk: parts.append(f'<polygon points="{a[0]},{a[1]} {b[0]},{b[1]} {c[0]},{c[1]}" fill="{col}"/>')
branches=[((500,700),(380,560)),((505,660),(640,520)),((500,600),(470,430)),((505,620),(580,420)),((480,760),(330,700)),((520,740),(690,660)),((390,575),(320,470)),((630,530),(720,470))]
for (x1,y1),(x2,y2) in branches:
    parts.append(f'<path d="M{x1},{y1} L{x2},{y2}" stroke="{R}" stroke-width="12" stroke-linecap="round"/>')
pal=[(C,N),(K,K),(N,R),(K,K),(C,K),(K,K),(N,C)]
pts=[(380,560,-130),(320,470,-110),(470,430,-95),(580,420,-70),(640,520,-40),(720,470,-30),(330,700,-160),(690,660,-15),(400,520,-60),(600,470,-120),(520,480,-85),(350,620,-150),(660,590,-35),(450,500,-150),(560,540,-20),(300,560,-135),(740,560,-10),(420,640,-170),(620,640,-5),(500,400,-80),(430,470,-120),(550,380,-60),(370,600,-170),(700,600,-20),(470,560,-140),(540,600,-30),(410,410,-105),(620,400,-55),(760,520,-5),(280,640,-165)]
for i,(x,y,a) in enumerate(pts):
    p=pal[i%len(pal)]; L=random.randint(85,115)
    parts.append(leaf(x,y,a,L,L*0.28,p[0],p[1]))
tree="\n".join(parts)
# الأعمدة والسهم
bars="".join(f'<rect x="{x}" y="{915-h}" width="38" height="{h}" fill="{K}" stroke="{N}" stroke-width="3"/>' for x,h in [(110,70),(160,110),(210,150),(260,195)])
arrow=f'<polyline points="100,880 160,840 210,860 270,770 300,720" fill="none" stroke="{C}" stroke-width="14" stroke-linejoin="round" stroke-linecap="round"/><polygon points="275,700 330,690 312,745" fill="{C}"/>'
# صندوق التبرع بقلب
box=f'''<polygon points="640,915 640,800 760,800 760,915" fill="{K}" stroke="{N}" stroke-width="3"/>
<polygon points="640,800 680,770 800,770 760,800" fill="{K}" stroke="{N}" stroke-width="3"/>
<polygon points="760,800 800,770 800,885 760,915" fill="{N}"/>
<rect x="675" y="780" width="70" height="8" fill="{N}" transform="skewX(-40) translate(650,0)"/>
<path d="M700,840 C700,822 680,822 680,840 C680,855 700,868 700,875 C700,868 720,855 720,840 C720,822 700,822 700,840Z" fill="{C}"/>'''
# شتلة وكفّان
sprout=f'''<polygon points="880,915 905,880 930,915" fill="{N}"/><path d="M905,880 L905,820" stroke="{R}" stroke-width="5"/>
{leaf(905,825,-150,55,15,C,N)}{leaf(905,835,-30,55,15,K,K)}'''
hands=f'''<polygon points="1010,915 1030,850 1050,915" fill="{K}" stroke="{N}" stroke-width="3"/>
<polygon points="1050,915 1060,860 1080,915" fill="{N}"/>
<polygon points="1080,915 1100,860 1110,915" fill="{N}"/>
<polygon points="1110,915 1130,850 1150,915" fill="{K}" stroke="{N}" stroke-width="3"/>
<circle cx="1080" cy="845" r="14" fill="{C}"/>'''
svg=f'''<svg class="art" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg">
<line x1="60" y1="917" x2="1240" y2="917" stroke="{N}" stroke-width="4"/>
{tree}{bars}{arrow}{box}{sprout}</svg>'''
html=f'''<!doctype html><html dir="rtl" lang="ar"><head><meta charset="utf-8"><style>
/* غلاف مقال النشرة 1920×1080 بهوية حامد الذيابي: كحلي #002544، نحاسي #BB6841، كريمي #F8F5EE، فحمي #292F3B. إعادة تصميم غلاف «المؤشرات الخمسة» بطلب تغريد ٧ ديسمبر */
@font-face{{font-family:Ar;src:url(../brand/identity-kit/IBMPlexArabic-SemiBold.ttf);font-weight:600}}
@font-face{{font-family:Ar;src:url(../brand/identity-kit/IBMPlexArabic-Regular.ttf);font-weight:400}}
@font-face{{font-family:La;src:url(../brand/identity-kit/avenir-500.ttf)}}
*{{margin:0;box-sizing:border-box}}html,body{{width:1920px;height:1080px;overflow:hidden}}
body{{font-family:Ar,La;background:{K};color:{N};position:relative}}
.art{{position:absolute;inset:0;width:1920px;height:1080px}}
.logo{{position:absolute;top:80px;left:110px;width:260px}}
.title{{position:absolute;top:300px;right:130px;width:820px;font-size:84px;font-weight:600;line-height:1.35}}
.title em{{font-style:normal;color:{C};display:block;font-size:64px;margin-top:14px}}
.tag{{position:absolute;top:780px;right:130px;font-size:40px;font-weight:600;color:{R}}}
.foot{{position:absolute;left:110px;right:130px;bottom:60px;display:flex;justify-content:space-between;align-items:center}}
.url{{font-family:La;font-size:30px;direction:ltr}}
.slog{{font-size:34px;font-weight:600;color:{C}}}
</style></head><body>
{svg}
<img class="logo" src="../brand/logo_navy.png">
<div class="title">المؤشرات الخمسة<br>للاستدامة المالية:<em>كيف تعرف أين تقف منظمتك؟</em></div>
<div class="tag">#مقال_الاستدامة</div>
<div class="foot"><div class="slog">استدامة العطاء وأثرٌ يمتد</div><div class="url">hamedalthiabi.com</div></div>
</body></html>'''
open('agent/designs/2026-12-07-nl-cover-5-indicators-v2.html','w').write(html)
