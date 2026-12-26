# ux6.py — تحسينات تجربة العميل المبنية على بيانات الزوار (طلب تغريد ٢٦ ديسمبر ٢٠٢٦)
# يطبّق على live/index.html ونسخه (about, services, publications, calendar)، ثم يولّد صفحات الخدمات الأربع.
# التشغيل: python3 hamed-site/ux6.py   (آمن للتكرار: يتخطى الملف الذي فيه العلامة ux6)
import re, os, sys, urllib.parse
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'live')
WA = 'https://wa.me/966554070212?text='
def wa(t): return WA + urllib.parse.quote(t)

# الخدمات الأربع الأعلى طلبًا (من نقرات واتساب في بيانات الزوار)، ونصوصها من بطاقات الموقع كما هي
SVC = [
 dict(slug='financial-sustainability-plan', name='خطة الاستدامة المالية', g='plans', pan='sp-plans',
      desc='خطة تبني لجهتك مصادر دخل مستقرة ومتنوعة، وتقلل اعتمادها على التبرعات الموسمية.',
      seo='خطة الاستدامة المالية للجمعيات والمنظمات غير الربحية',
      meta='خطة استدامة مالية تبني لجمعيتك مصادر دخل مستقرة ومتنوعة وتقلل اعتمادها على التبرعات الموسمية. ابدأ المحادثة مع حامد الذيابي على واتساب.'),
 dict(slug='consultation-session', name='جلسة استشارية', g='sessions', pan='sp-sessions',
      desc='جلسة استشارية نناقش فيها تحديات جهتك في التسويق والاستدامة المالية، حضوريًا أو عن بُعد.',
      seo='جلسة استشارية في التسويق والاستدامة المالية للجمعيات',
      meta='جلسة استشارية مع حامد الذيابي نناقش فيها تحديات جمعيتك في التسويق والاستدامة المالية ونخرج بخطوات واضحة، حضوريًا أو عن بُعد.'),
 dict(slug='marketing-plan', name='تصميم الخطة التسويقية', g='plans', pan='sp-plans',
      desc='خطة تسويقية واضحة الأهداف والرسائل والقنوات، مبنية على طبيعة جهتك وجمهورها.',
      seo='تصميم الخطة التسويقية للجمعيات والمنظمات غير الربحية',
      meta='خطة تسويقية لجمعيتك واضحة الأهداف والرسائل والقنوات، مبنية على طبيعة جهتك وجمهورها. ابدأ المحادثة مع حامد الذيابي على واتساب.'),
 dict(slug='family-funds-associations', name='تأسيس الصناديق العائلية والجمعيات الأهلية', g='found', pan='sp-found',
      desc='نرافقك من الفكرة إلى الترخيص: النظام الأساسي، والحوكمة ومجلس الأمناء، وملف التسجيل، وخطة الاستدامة المالية من اليوم الأول.',
      seo='تأسيس الصناديق العائلية والجمعيات الأهلية في السعودية',
      meta='نرافقك في تأسيس الصندوق العائلي أو الجمعية الأهلية من الفكرة إلى الترخيص: النظام الأساسي والحوكمة وملف التسجيل وخطة الاستدامة المالية.'),
]
WAMSG = {'تأسيس الصناديق العائلية والجمعيات الأهلية': 'السلام عليكم، أرغب في خدمة: تأسيس صندوق عائلي أو جمعية أهلية'}
def svc_wa(n): return wa(WAMSG.get(n, 'السلام عليكم، أرغب في خدمة: ' + n))

CSS = r'''<style id="ux6-css">
.top-svc{background:var(--cream);padding:64px 0}
.top-svc .ts-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:28px}
.ts-card{background:#fff;border:1px solid var(--line);border-top:3px solid var(--coral);padding:22px 20px;display:flex;flex-direction:column;gap:10px}
.ts-card .ts-tag{font-size:12px;color:var(--coral);font-weight:600}
.ts-card h3{font-size:18px;color:var(--navy);line-height:1.5;margin:0}
.ts-card p{font-size:14px;color:var(--muted);line-height:1.8;margin:0;flex:1}
.ts-card .ts-act{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
.ts-card .ts-act .btn{margin:0;padding:10px 16px}
.ts-card .ts-more{font-size:13px;color:var(--navy);font-weight:600}
.top-svc .ts-foot{display:flex;gap:14px;justify-content:center;flex-wrap:wrap;margin-top:28px}
.top-svc .ts-foot .btn{margin:0}
.nx{background:var(--navy);color:#fff;padding:44px 0;text-align:center}
.nx h2{font-size:24px;margin:0 0 8px;color:#fff}
.nx p{color:#d9dee5;margin:0 auto 20px;max-width:60ch;line-height:1.9}
.nx .nx-act{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
.nx .btn{margin:0}
.nx .btn-ghost{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.55)}
.pub-hl{background:#fff;border:1px solid var(--line);border-right:4px solid var(--coral);padding:22px 22px 20px;margin:0 0 28px}
.pub-hl small{color:var(--coral);font-weight:600}
.pub-hl h2{font-size:22px;color:var(--navy);margin:6px 0 8px;line-height:1.5}
.pub-hl p{color:var(--muted);margin:0 0 16px;line-height:1.9}
.pub-hl .ph-act{display:flex;gap:10px;flex-wrap:wrap}.pub-hl .btn{margin:0}
.svc-land{background:#fff;border:1px solid var(--line);border-top:3px solid var(--coral);padding:26px 24px;margin:0 0 32px}
.svc-land h2{font-size:24px;color:var(--navy);margin:0 0 10px;line-height:1.5}
.svc-land p{color:var(--muted);line-height:1.9;margin:0 0 12px}
.svc-land ul{margin:0 0 18px;padding:0 20px 0 0;line-height:2;color:var(--ink)}
.svc-land .sl-act{display:flex;gap:10px;flex-wrap:wrap}.svc-land .btn{margin:0}
@media(max-width:900px){.top-svc .ts-grid{grid-template-columns:1fr 1fr}}
@media(max-width:768px){
 #totop{display:none!important}
 body{padding-bottom:76px}
 .top-svc{padding:44px 0}.top-svc .ts-grid{grid-template-columns:1fr;gap:12px;margin-top:20px}
 .aw6-grid>.aw6-c:nth-child(n+4){display:none}
 .prods .hp-panel .pub-grid>*:nth-child(n+5),.prods .hp-panel ul>li:nth-child(n+5){display:none}
}
</style>'''

def top_svc_html():
    cards = ''
    for s in SVC:
        cards += ('<article class="ts-card"><span class="ts-tag">الأكثر طلبًا</span><h3>%s</h3><p>%s</p>'
                  '<div class="ts-act"><a class="btn btn-coral" href="%s" target="_blank" rel="noopener">ابدأ المحادثة</a>'
                  '<a class="ts-more" href="/services/%s/">التفاصيل</a></div></article>') % (s['name'], s['desc'], svc_wa(s['name']), s['slug'])
    return ('<section class="top-svc" id="top-svc"><div class="wrap"><div class="sec-head rv"><small>الخدمات</small>'
            '<h2>الخدمات الأكثر طلبًا</h2><p>اختر الخدمة وابدأ المحادثة مباشرة على واتساب، ونحدد التكلفة بعد أن نفهم احتياج منظمتك.</p></div>'
            '<div class="ts-grid">' + cards + '</div><div class="ts-foot"><a class="btn btn-navy" href="#store">كل الخدمات</a>'
            '<a class="btn btn-coral" href="#readiness">لا تعرف من أين تبدأ؟ قِس صمود جمعيتك</a></div></div></section>')

JS = r'''<script id="ux6-js">(function(){
var WA='https://wa.me/966554070212?text=';function wa(t){return WA+encodeURIComponent(t)}
function el(h){var d=document.createElement('div');d.innerHTML=h;return d.firstChild}
var NX={
 about:['اختر ما يناسب جهتك','خبرة أكثر من عشرين عامًا في خدمات تبني استدامة منظمتك المالية.',[['#store','تصفّح الخدمات','btn-coral'],[wa('السلام عليكم، أرغب في معرفة الخدمة المناسبة لجهتنا'),'تحدّث معنا على واتساب','btn-ghost']]],
 store:['لم تجد ما تبحث عنه؟','اكتب لنا احتياج جهتك، ونقترح عليك المسار الأنسب.',[[wa('السلام عليكم، أرغب في معرفة الخدمة المناسبة لجهتنا'),'اكتب لنا على واتساب','btn-coral'],['#readiness','قِس صمود جمعيتك مجانًا','btn-ghost']]],
 cal:['قبل موسمكم القادم، اعرفوا درجة صمود جمعيتكم','عشرة أسئلة في ثلاث دقائق، تعرف بعدها درجة جمعيتك من ١٠٠ وأضعف نقطة لديها.',[['#readiness','قِس صمود جمعيتك مجانًا','btn-coral'],[wa('السلام عليكم، أرغب في خدمة: جلسة استشارية'),'احجز جلسة استشارية','btn-ghost']]],
 pubs:['حوّل ما قرأته إلى خطة لجهتك','نبني معك خطة الاستدامة المالية أو التسويق انطلاقًا من واقع منظمتك.',[['#store','تصفّح الخدمات','btn-coral'],['#readiness','قِس صمود جمعيتك مجانًا','btn-ghost']]]
};
Object.keys(NX).forEach(function(k){var p=document.querySelector('.page[data-page="'+k+'"]');if(!p||p.querySelector('.nx'))return;var n=NX[k];
 var a=n[2].map(function(b){var ext=/^https?:/.test(b[0]);return '<a class="btn '+b[2]+'" href="'+b[0]+'"'+(ext?' target="_blank" rel="noopener"':'')+'>'+b[1]+'</a>'}).join('');
 p.appendChild(el('<section class="nx"><div class="wrap"><h2>'+n[0]+'</h2><p>'+n[1]+'</p><div class="nx-act">'+a+'</div></div></section>'))});
/* بطاقة الإصدار عند الدخول برابط مباشر (#pubs/pubNN) */
function pubHL(){var m=location.hash.match(/^#pubs\/(pub\d+)$/),old=document.querySelector('.pub-hl');if(old)old.remove();if(!m)return;
 var b=document.querySelector('#pubs .read-pub[data-pdf="pubs/'+m[1]+'.pdf"]')||document.querySelector('.read-pub[data-pdf="pubs/'+m[1]+'.pdf"]');if(!b)return;
 var c=b.closest('article')||b.parentNode,t=(c.querySelector('h3')||{}).textContent||'',d=(c.querySelector('.pub-body p, p')||{}).textContent||'',tag=(c.querySelector('.pub-tag')||{}).textContent||'إصدار مجاني';
 var box=el('<div class="pub-hl"><small></small><h2></h2><p></p><div class="ph-act"><button type="button" class="btn btn-navy ph-read">اقرأ الإصدار</button><a class="btn btn-coral" href="#readiness">قِس صمود جمعيتك مجانًا</a><a class="btn btn-ghost-n ph-wa" target="_blank" rel="noopener" style="border:1px solid var(--navy);color:var(--navy)">تحدّث معنا عن تطبيقه</a></div></div>');
 box.querySelector('small').textContent=tag;box.querySelector('h2').textContent=t;box.querySelector('p').textContent=d;
 box.querySelector('.ph-wa').href=wa('السلام عليكم، قرأت «'+t+'» وأرغب في جلسة استشارية لتطبيقه في جهتنا');
 box.querySelector('.ph-read').addEventListener('click',function(){b.click()});
 var w=document.querySelector('#pubs .pubs-top .wrap');if(!w)return;w.insertBefore(box,w.firstChild);
 setTimeout(function(){box.scrollIntoView({block:'start'});scrollBy(0,-90)},60)}
addEventListener('hashchange',function(){setTimeout(pubHL,0)});if(document.readyState==='complete')pubHL();else addEventListener('load',pubHL,{once:true});
/* زر واتساب: من ضغطه لا يرى نافذة المتابعة */
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*="wa.me"],a[href*="whatsapp.com"]');if(a){try{localStorage.setItem('subPop','1')}catch(x){}}},true);
})();</script>'''

POP_OLD = 'window.addEventListener("scroll",function(){var h=document.documentElement;if((h.scrollTop+innerHeight)/h.scrollHeight>.55)show()},{passive:true});setTimeout(show,40000)'
POP_NEW = ('var t0=Date.now();function okPg(){var pg=(location.hash.slice(1)||window.__PAGE||"home").split("/")[0];return ["store","contact"].indexOf(pg)<0}'
           'window.addEventListener("scroll",function(){var h=document.documentElement;try{if(localStorage.getItem("subPop"))return}catch(e){}'
           'if(Date.now()-t0>45000&&okPg()&&(h.scrollTop+innerHeight)/h.scrollHeight>.55)show()},{passive:true})')
EV_OLD = '<a class="ev-svc" href="#store">خدماتنا للاستعداد للفعالية</a><a class="ev-src" target="_blank" rel="noopener">المصدر</a>'
EV_NEW = '<a class="ev-src" target="_blank" rel="noopener">صفحة الفعالية والتسجيل</a><a class="ev-svc" target="_blank" rel="noopener">تستعد جمعيتك لها؟ تحدّث معنا</a>'
EV_HOOK_OLD = "li.querySelector('strong').textContent=e.name;"
EV_HOOK_NEW = EV_HOOK_OLD + "var _sv=li.querySelector('.ev-svc');if(_sv)_sv.href='https://wa.me/966554070212?text='+encodeURIComponent('السلام عليكم، تستعد جهتنا للمشاركة في «'+e.name+'»، ونرغب في جلسة استشارية');"
DL_OLD = "b.scrollIntoView({block:'center'});if(window.pdfjsLib)b.click();}"
DL_NEW = "}"

def must(s, old, new, label):
    if s.count(old) != 1: sys.exit('لم أجد «%s» مرة واحدة (%d)' % (label, s.count(old)))
    return s.replace(old, new)

def patch(path):
    s = open(path, encoding='utf-8').read()
    if 'id="ux6-css"' in s: print('تخطي (مطبّق):', path); return
    s = must(s, '</head>', CSS + '</head>', 'head')
    svc2 = re.search(r'<section class="svc2">.*?</section>', s, re.S)
    if not svc2: sys.exit('svc2 غير موجود')
    s = s[:svc2.start()] + s[svc2.end():]
    sub = re.search(r'<section class="sub-band">.*?</section>', s, re.S).group(0)
    s = must(s, sub, '', 'sub-band')
    hx = re.search(r'<section class="hx".*?</section>', s, re.S)
    s = s[:hx.end()] + top_svc_html() + s[hx.end():]
    prods = re.search(r'<section class="prods">.*?</section>(?=<section class="aw6">)', s, re.S)
    if not prods: sys.exit('prods غير موجود قبل aw6')
    s = s[:prods.end()] + sub + s[prods.end():]
    s = must(s, POP_OLD, POP_NEW, 'popup')
    s = must(s, EV_OLD, EV_NEW, 'ev links')
    s = must(s, EV_HOOK_OLD, EV_HOOK_NEW, 'ev hook')
    s = must(s, DL_OLD, DL_NEW, 'deeplink')
    s = must(s, '</body></html>', JS + '\n</body></html>', 'body')
    open(path, 'w', encoding='utf-8').write(s); print('طُبّق:', path)

patch(os.path.join(ROOT, 'index.html'))

# نسخ الصفحات (about, services, publications, calendar, contact) تُولَّد من index.html نفسه مع بيانات رأسها الخاصة،
# لأنها كانت نسخًا قديمة لم تُحدَّث مع الرئيسية.
idx = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
HEADKEYS = [r'<title>.*?</title>', r'<meta name="description" content="[^"]*">', r'<meta property="og:title" content="[^"]*">',
            r'<meta property="og:description" content="[^"]*">', r'<meta property="og:url" content="[^"]*">', r'<link rel="canonical" href="[^"]*">']
for d in ['about', 'services', 'publications', 'calendar', 'contact']:
    fp = os.path.join(ROOT, d, 'index.html'); old = open(fp, encoding='utf-8').read()
    if 'id="ux6-css"' in old: print('تخطي (مطبّق):', fp); continue
    h = idx
    for k in HEADKEYS:
        a = re.search(k, old, re.S).group(0)
        h = re.sub(k, lambda m: a, h, count=1, flags=re.S)
    pg = re.search(r"<script>window.__PAGE='[^']*'</script>", old).group(0)
    h = h.replace('<meta charset="utf-8">', '<meta charset="utf-8">\n<base href="/">', 1).replace('</head>', pg + '</head>', 1)
    open(fp, 'w', encoding='utf-8').write(h); print('وُلّدت:', fp)

LIS = {  # نقاط من نصوص الموقع نفسها (لوحات الخدمات والأسئلة الشائعة)
 'financial-sustainability-plan': ['تنويع مصادر الدخل بين التبرع الدوري والمنح والشراكات والأوقاف والدخل الذاتي', 'ميزانية متوازنة على مدار العام، لا في رمضان وحده', 'خطة مبنية على طبيعة جهتك وجمهورها'],
 'consultation-session': ['تشخيص واقع الموارد', 'أولويات التسويق', 'الخطوة التالية لجهتك'],
 'marketing-plan': ['أهداف واضحة', 'رسائل مناسبة لجمهور جهتك', 'قنوات مختارة على طبيعة جهتك'],
 'family-funds-associations': ['تأسيس الصناديق العائلية', 'تأسيس الجمعيات الأهلية', 'الحوكمة ومجلس الأمناء', 'خطة الاستدامة من اليوم الأول'],
}
# صفحات الخدمات الأربع (نسخة من صفحة الخدمات بعنوان ووصف وقسم تعريفي خاص)
base = open(os.path.join(ROOT, 'services/index.html'), encoding='utf-8').read()
for s in SVC:
    lis = ''.join('<li>%s</li>' % x for x in LIS[s['slug']])
    url = 'https://hamedalthiabi.com/services/%s/' % s['slug']
    title = '%s | حامد الذيابي' % s['seo']
    h = base
    h = re.sub(r'<title>.*?</title>', '<title>%s</title>' % title, h, count=1, flags=re.S)
    h = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>' + s['meta'], h, count=1)
    h = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\g<1>' + title, h, count=1)
    h = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\g<1>' + s['meta'], h, count=1)
    h = h.replace('https://hamedalthiabi.com/services/"', url + '"')
    land = ('<div class="svc-land"><h2>%s</h2><p>%s</p><ul>%s</ul><div class="sl-act">'
            '<a class="btn btn-coral" href="%s" target="_blank" rel="noopener">ابدأ المحادثة على واتساب</a>'
            '<a class="btn btn-navy" href="#readiness">قِس صمود جمعيتك مجانًا</a></div></div>') % (s['seo'], s['desc'], lis, svc_wa(s['name']))
    h = h.replace('<h1>الخدمات</h1>', '<h1>%s</h1>' % s['name'], 1)
    m = re.search(r'<section class="store">\s*<div class="wrap">', h)
    if not m: sys.exit('بداية قسم الخدمات غير موجودة')
    j = m.end()
    h = h[:j] + land + h[j:]
    ld = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"Service","name":"%s","description":"%s",'
          '"provider":{"@id":"https://hamedalthiabi.com/#org"},"areaServed":"SA","url":"%s"}</script>') % (s['name'], s['meta'], url)
    h = h.replace('</head>', ld + '</head>', 1)
    d = os.path.join(ROOT, 'services', s['slug']); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(h); print('صفحة:', url)

sm = os.path.join(ROOT, 'sitemap.xml'); x = open(sm, encoding='utf-8').read()
for s in SVC:
    u = 'https://hamedalthiabi.com/services/%s/' % s['slug']
    if u not in x:
        x = x.replace('</urlset>', '  <url><loc>%s</loc><lastmod>2026-12-26</lastmod><priority>0.8</priority></url>\n</urlset>' % u)
open(sm, 'w', encoding='utf-8').write(x)
