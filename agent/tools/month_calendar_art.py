# تقويم الشهر بتصميم إبداعي على الهوية الجديدة (بطلب تغريد ٢٩ نوفمبر): رأس كحلي بخط كبير، وتقويم مصغّر تظهر فيه الملتقيات
# أشرطةً نحاسية والأيام العالمية دوائر، ثم خط زمني بمعيّنات الهوية.
# python3 agent/tools/month_calendar_art.py data.json out.png
# data.json مثل agent/designs/2026-12-calendar.json: month_label, year, month, touch, events[{date,from,to,name,note?,place}], days[{date,from,name}]
import json, sys, os, base64, calendar, re
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from month_calendar_tpl import DEFS, leaf, R, KIT, b64, NAVY, COP

WD = ['أحد', 'اثنين', 'ثلاثاء', 'أربعاء', 'خميس', 'جمعة', 'سبت']
MONTH_NAME = lambda lbl: lbl.split()[0]


def flake(x, y, s, col, op):
    arm = 'M50 50 L50 6 M50 20 L40 11 M50 20 L60 11 M50 33 L42 26 M50 33 L58 26'
    g = ''.join(f'<path d="{arm}" transform="rotate({k * 60} 50 50)"/>' for k in range(6))
    return (f'<svg class="lf" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;opacity:{op}" viewBox="0 0 100 100">'
            f'<g stroke="{col}" stroke-width="4" stroke-linecap="round" fill="none">{g}</g><circle cx="50" cy="50" r="5" fill="{col}"/></svg>')


def grid(y, m, events, days):
    first = (calendar.weekday(y, m, 1) + 1) % 7  # الأحد = ٠
    n = calendar.monthrange(y, m)[1]
    ev_days = {}
    for i, e in enumerate(events):
        for k in range(e['from'], e.get('to', e['from']) + 1): ev_days[k] = i
    intl = {d['from'] for d in days}
    W, H, top = 128, 70, 84
    out = ''.join(f'<div class="wd" style="right:{30 + c * W}px">{WD[c]}</div>' for c in range(7))
    # أشرطة الملتقيات (تُقطع عند نهاية الأسبوع)
    for i, e in enumerate(events):
        k = e['from']; to = e.get('to', k)
        while k <= to:
            pos = first + k - 1; r, c = divmod(pos, 7); end = min(to, k + (6 - c))
            span = end - k + 1
            out += (f'<div class="bar" style="right:{30 + c * W + 14}px;top:{top + r * H + 11}px;width:{span * W - 28}px"></div>')
            k = end + 1
    for k in range(1, n + 1):
        pos = first + k - 1; r, c = divmod(pos, 7)
        cls = 'n' + (' ev' if k in ev_days else '') + (' in' if k in intl else '') + (' fri' if c == 5 else '')
        out += f'<div class="{cls}" style="right:{30 + c * W}px;top:{top + r * H}px"><span>{k}</span></div>'
    rows = (first + n + 6) // 7
    return out, top + rows * H + 70


def agenda(events, days):
    items = [dict(e, kind='ev') for e in events] + [dict(d, kind='day') for d in days]
    items.sort(key=lambda x: (x['from'], 0 if x['kind'] == 'ev' else 1))
    out = ''
    for it in items:
        num = f"{it['from']}–{it['to']}" if it.get('to') and it['to'] != it['from'] else str(it['from'])
        name = re.sub(r'([0-9]+)', r'<span dir=ltr>\1</span>', it['name'])
        sub = ' · '.join(x for x in (it.get('note'), it.get('place')) if x)
        out += (f'<div class="it {it["kind"]}"><div class="num"><b dir="ltr">{num}</b></div><i class="mk"></i>'
                f'<div class="tx"><div class="nm">{name}</div>'
                + (f'<div class="sb">{sub}</div>' if sub else '') + '</div></div>')
    return out


def html(d):
    g, gh = grid(d['year'], d['month'], d['events'], d['days'])
    leaves = ''
    if d.get('touch') == 'autumn':
        L = [(250, 150, 54, 30, 0, 'maple', 0), (400, 230, 36, -50, 2, 'oak', 1.2),
             (-24, 1700, 96, 20, 1, 'maple', 0), (980, 1690, 60, 110, 3, 'oak', 0)]
        leaves = DEFS + ''.join(leaf(*l) for l in L)
    elif d.get('touch') == 'winter':
        # لمسة الشتاء: ندف ثلج خطّية هادئة بالأبيض فوق الكحلي وبالنحاسي على الخلفية الفاتحة
        F = [(250, 110, 60, '#ffffff', .5), (360, 250, 30, '#ffffff', .35), (130, 280, 24, '#ffffff', .3),
             (40, 1620, 80, COP, .5), (150, 1580, 30, COP, .35), (960, 1560, 52, COP, .45)]
        leaves = ''.join(flake(*f) for f in F)
    f = lambda w, fn: f"@font-face{{font-family:P;font-weight:{w};src:url(data:font/ttf;base64,{b64(os.path.join(KIT, fn))})}}"
    month = MONTH_NAME(d['month_label'])
    return f'''<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>
@font-face{{font-family:L;unicode-range:U+0020-007F,U+2013;src:url(data:font/ttf;base64,{b64(os.path.join(KIT, 'avenir-800.ttf'))})}}
@font-face{{font-family:LN;src:url(data:font/ttf;base64,{b64(os.path.join(KIT, 'avenir-500.ttf'))})}}
{f(300, 'IBMPlexArabic-Light.ttf')}{f(400, 'IBMPlexArabic-Regular.ttf')}{f(600, 'IBMPlexArabic-SemiBold.ttf')}{f(700, 'IBMPlexArabic-Bold.ttf')}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden}}
body{{background:#f8f5ef;font-family:L,P;color:{NAVY};position:relative}}
.hero{{position:absolute;left:0;right:0;top:0;height:420px;background:{NAVY};overflow:hidden}}
.hero:after{{content:"";position:absolute;left:-90px;top:-90px;width:220px;height:220px;background:{COP};transform:rotate(45deg)}}
.yr{{position:absolute;left:58px;top:70px;font-family:L;font-size:44px;color:#fff;z-index:2;letter-spacing:2px}}
.logo{{position:absolute;right:70px;top:64px;width:250px;z-index:2}}
.big{{position:absolute;right:70px;top:120px;font-weight:700;font-size:92px;line-height:1.1;color:#fff;z-index:2}}
.big em{{font-style:normal;color:{COP};font-family:L;font-size:72px;margin-right:22px}}
.sub{{position:absolute;right:72px;top:250px;font-weight:300;font-size:32px;color:#e9dccd;z-index:2}}
.sub b{{font-weight:700;color:#fff}}
.lf{{position:absolute;z-index:3}}
.card{{position:absolute;left:70px;right:70px;top:380px;height:{gh}px;background:#fff;box-shadow:0 18px 40px rgba(0,37,68,.10);z-index:4}}
.card:before{{content:"";position:absolute;right:0;top:0;width:160px;height:8px;background:{COP}}}
.wd{{position:absolute;top:36px;width:128px;text-align:center;font-weight:600;font-size:21px;color:#8a97a3}}
.n{{position:absolute;width:128px;height:70px;display:flex;align-items:center;justify-content:center;font-family:LN;font-size:27px;color:{NAVY};z-index:2}}
.n span{{position:relative;width:50px;height:50px;display:flex;align-items:center;justify-content:center;border-radius:50%}}
.n.fri{{color:#a7b0b8}}
.n.ev{{color:#fff;font-family:L}}
.n.in span{{border:3px solid {COP};color:{COP};font-family:L}}
.n.ev.in span{{border-color:#fff;color:#fff}}
.bar{{position:absolute;height:48px;border-radius:24px;background:{COP};z-index:1}}
.lg{{position:absolute;bottom:24px;right:36px;display:flex;gap:40px;font-size:21px;font-weight:600;color:#55687a}}
.lg span{{display:flex;align-items:center;gap:12px}}
.lg i{{display:block}} .lg .a{{width:44px;height:22px;border-radius:11px;background:{COP}}} .lg .b{{width:24px;height:24px;border-radius:50%;border:3px solid {COP}}}
.ag{{position:absolute;right:70px;left:70px;top:{380 + gh + 70}px}}
.ag:before{{content:"";position:absolute;right:190px;top:20px;bottom:20px;width:2px;background:rgba(185,103,64,.35)}}
.it{{position:relative;display:flex;align-items:flex-start;margin-bottom:48px}}
.num{{width:160px;text-align:left;padding-left:6px}}
.num b{{display:inline-block;font-family:L;font-size:34px;line-height:1.2;color:{NAVY}}}
.it.ev .num b{{color:{COP}}}
.mk{{position:absolute;right:183px;top:14px;width:16px;height:16px;transform:rotate(45deg);background:#f8f5ef;border:3px solid {COP}}}
.it.ev .mk{{background:{COP}}}
.tx{{margin-right:60px;flex:1}}
.tg{{display:inline-block;font-size:18px;font-weight:600;padding:2px 14px;border:2px solid {COP};color:{COP};margin-bottom:6px}}
.it.ev .tg{{background:{COP};color:#fff}}
.nm{{font-size:27px;font-weight:700;line-height:1.4}}
.it.day .nm{{font-weight:400;font-size:26px}}
.sb{{font-size:21px;color:#6b7c8b;margin-top:2px}}
.foot{{position:absolute;bottom:50px;left:70px;right:70px;display:flex;justify-content:space-between;align-items:center;font-size:25px;font-weight:600;direction:ltr;border-top:2px solid rgba(0,37,68,.15);padding-top:44px}}
.foot span{{display:flex;align-items:center;gap:10px}} .foot i{{width:14px;height:14px;transform:rotate(45deg);background:{COP};display:block}}
.foot .ar{{direction:rtl;font-family:P}}
.foot .c{{display:flex;flex-direction:column;gap:10px;font-size:23px}} .flogo{{width:210px}}
</style></head><body>
<div class="hero"></div>
<div class="big">{month}<em>{d['year']}</em></div>
<div class="sub">تقويم <b>القطاع غير الربحي</b></div>
{leaves}
<div class="card">{g}<div class="lg"><span><i class="a"></i>ملتقى</span><span><i class="b"></i>يوم دولي</span></div></div>
<div class="ag">{agenda(d['events'], d['days'])}</div>
<div class="foot"><div class="c"><span><i></i>hamedalthiabi.com</span><span><i></i>@hamedalthiabi</span></div><img class="flogo" src="data:image/png;base64,{b64(os.path.join(R, 'logo_navy.png'))}"></div>
</body></html>'''


if __name__ == '__main__':
    d = json.load(open(sys.argv[1], encoding='utf-8'))
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1920})
        pg.set_content(html(d)); pg.wait_for_timeout(500)
        h = pg.evaluate("document.querySelector('.ag').getBoundingClientRect().bottom")
        if h > 1800: print('تحذير: الخط الزمني يتجاوز التذييل', h)
        pg.screenshot(path=sys.argv[2]); b.close()
