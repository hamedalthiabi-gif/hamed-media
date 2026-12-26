# site_links.py — يولّد agent/site_links.json: الرابط المباشر لكل إصدار وكل خدمة في موقع حامد.
# يقرأ hamed-site/live/index.html. المفاتيح تطابق ما يحسبه الموقع في hamed-site/ux7.py.
# الاستعمال: python3 agent/site_links.py  ثم خذ الرابط من الملف وأضف وسوم utm قبل #.
import re, json, html, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = open(os.path.join(ROOT, 'hamed-site/live/index.html'), encoding='utf-8').read()
BASE = 'https://hamedalthiabi.com/'
LANDING = {'خطة الاستدامة المالية': 'financial-sustainability-plan', 'جلسة استشارية': 'consultation-session',
           'تصميم الخطة التسويقية': 'marketing-plan', 'تأسيس الصناديق العائلية والجمعيات الأهلية': 'family-funds-associations'}

def key(s):
    h = 0x811c9dc5
    for b in s.encode('utf-8'):
        h ^= b; h = (h * 0x01000193) & 0xffffffff
    n, out = h, ''
    while n: n, r = divmod(n, 36); out = '0123456789abcdefghijklmnopqrstuvwxyz'[r] + out
    return out.rjust(6, '0')[-6:]
def clean(x): return html.unescape(re.sub(r'<[^>]+>', '', x or '')).strip()

out = {'_note': 'الرابط المباشر لكل عنصر في الموقع. ضع ?utm_source=<المنصة>&utm_medium=social&utm_campaign=site-content بعد / وقبل #.', 'pubs': [], 'services': []}
i, j = S.find('<div class="page" id="pubs"'), S.find('<div class="page" id="contact"')
P = S[i:j]
sec = None
for m in re.finditer(r'<h2[^>]*>(.*?)</h2>|<article class="pub[^"]*"[^>]*>(.*?)</article>|<a class="(?:art|vid)[^"]*" href="([^"]*)"[^>]*>(.*?)</a>|<li><div><b>(.*?)</b>.*?<a href="([^"]*)"', P, re.S):
    if m.group(1) is not None: sec = clean(m.group(1)); continue
    if m.group(2) is not None:
        b = m.group(2); pdf = re.search(r'data-pdf="pubs/(pub\d+)\.pdf"', b)
        a = re.search(r'<a [^>]*href="([^"]*)"', b)
        k = pdf.group(1) if pdf else ('i-' + key(html.unescape(a.group(1))) if a else None)
        title = clean(re.search(r'<h3>(.*?)</h3>', b).group(1))
    elif m.group(3) is not None:
        k = 'i-' + key(html.unescape(m.group(3))); b = m.group(4)
        t = re.search(r'<h3>(.*?)</h3>|<strong>(.*?)</strong>', b); title = clean(t.group(1) or t.group(2)) if t else ''
    else:
        k = 'i-' + key(html.unescape(m.group(6))); title = clean(m.group(5))
    if k: out['pubs'].append({'section': sec, 'title': title, 'url': BASE + '#pubs/' + k})
k0 = S.find('<div class="page" id="store"')
for m in re.finditer(r'<article class="prod" data-g="\w+"><span class="cat">(.*?)</span><h3>(.*?)</h3><p class="pdesc">(.*?)</p>', S[k0:], re.S):
    t = clean(m.group(2)); e = {'category': clean(m.group(1)), 'title': t, 'url': BASE + '#store/s-' + key(t)}
    if t in LANDING: e['page'] = BASE + 'services/' + LANDING[t] + '/'
    out['services'].append(e)
out['tools'] = [{'title': 'مؤشر الصمود المالي', 'url': BASE + '#readiness'}, {'title': 'تقويم القطاع غير الربحي', 'url': BASE + '#cal'}]
json.dump(out, open(os.path.join(ROOT, 'agent/site_links.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(out['pubs']), 'إصدارًا،', len(out['services']), 'خدمة')
