# يولّد تصميم رسالة القناة ١ ديسمبر (برامجنا التدريبية) بهوية الدليل فقط
cx, cy, s = 400, 520, 46
d = []
for i in range(-3, 4):
    for j in range(-3, 4):
        if abs(i) + abs(j) <= 3:
            x = cx + i * 64; y = cy + j * 64
            fill = '#F8F5EE' if (i, j) == (0, 0) else '#002544'
            d.append(f'<rect x="{x-17}" y="{y-17}" width="34" height="34" fill="{fill}" transform="rotate(45 {x} {y})"/>')
lattice = '\n'.join(d)
html = f'''<!doctype html><html dir="rtl" lang="ar"><head><meta charset="utf-8"><style>
/* هوية حامد الذيابي: كحلي #002544، نحاسي #BB6841، كريمي #F8F5EE، فحمي #292F3B — IBM Plex Arabic وAvenir */
@font-face{{font-family:Ar;src:url(../brand/identity-kit/IBMPlexArabic-SemiBold.ttf);font-weight:600}}
@font-face{{font-family:Ar;src:url(../brand/identity-kit/IBMPlexArabic-Regular.ttf);font-weight:400}}
@font-face{{font-family:La;src:url(../brand/identity-kit/avenir-500.ttf)}}
*{{margin:0;box-sizing:border-box}}html,body{{width:1080px;height:1350px;overflow:hidden}}
body{{font-family:Ar,La;background:#BB6841;color:#F8F5EE;position:relative}}
.logo{{position:absolute;top:62px;right:80px;width:200px}}
.tag{{position:absolute;top:68px;left:80px;font-size:23px;font-weight:600;color:#002544;border:2px solid #002544;border-radius:999px;padding:6px 22px}}
svg.w{{position:absolute;left:0;top:0}}
.cap{{position:absolute;font-size:24px;font-weight:600;color:#002544;text-align:center;width:220px}}
.title{{position:absolute;top:880px;right:80px;left:80px;font-size:74px;font-weight:600;line-height:1.22}}
.title em{{font-style:normal;color:#002544}}
.sub{{position:absolute;top:1090px;right:80px;left:80px;font-size:26px;font-weight:400;line-height:1.5;color:#F8F5EE}}
.foot{{position:absolute;left:80px;right:80px;bottom:44px;display:flex;justify-content:space-between;align-items:center;padding-top:22px;border-top:2px solid #F8F5EE66}}
.url{{font-family:La;font-size:22px;color:#F8F5EE;direction:ltr}}
.slog{{font-size:24px;font-weight:600;color:#002544}}
</style></head><body>
<img class="logo" src="../brand/logo_white.png">
<div class="tag">برامجنا التدريبية</div>
<svg class="w" width="1080" height="1350" viewBox="0 0 1080 1350">
<line x1="830" y1="{cy}" x2="{cx+3*64+40}" y2="{cy}" stroke="#F8F5EE" stroke-width="3" stroke-dasharray="4 10"/>
<rect x="830" y="{cy-30}" width="60" height="60" fill="#F8F5EE" transform="rotate(45 860 {cy})"/>
{lattice}
</svg>
<div class="title">تنمية الموارد<br><em>عمل منظمة، لا جهد فرد</em></div>
<div class="sub">دورات تطبيقية في تنمية الموارد، والاستدامة المالية، والتسويق الخيري، وتجربة المتبرع</div>
<div class="foot"><div class="slog">استدامة العطاء وأثرٌ يمتد</div><div class="url">wa.me/966554070212</div></div>
</body></html>'''
open(__file__.replace('gen_wa_training.py', '2026-12-01-wa-course.html'), 'w').write(html)
