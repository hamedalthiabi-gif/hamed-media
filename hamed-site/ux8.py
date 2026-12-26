# ux8.py — من تقرير زوار ١٣–١٩ ديسمبر (طلب تغريد ٢٦ ديسمبر ٢٠٢٦):
# زر مؤشر الصمود تحت عنوان الخدمات، وشريط الكتاب والدراسة في أول الإصدارات، ونتيجة المؤشر تظهر قبل طلب البريد.
# التشغيل: python3 hamed-site/ux8.py (يطبّق على كل الصفحات التي فيها ux7، ويتخطى ما فيه ux8)
import os, glob, sys, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'live')
BOOK = 'https://rushd.sa/products/%D8%A7%D8%B3%D8%AA%D8%AF%D8%A7%D9%85%D8%A9-%D8%A7%D9%84%D8%B9%D8%B7%D8%A7%D8%A1-%D9%80%D9%80-%D9%83%D9%8A%D9%81-%D8%AA%D8%AE%D9%84%D9%82-%D8%A7%D9%84%D8%AA%D8%AC%D8%A7%D8%B1%D8%A8-%D8%A7%D9%84%D9%85%D9%85%D9%8A%D8%B2%D8%A9-%D8%A7%D9%84%D8%A7%D8%B3%D8%AA%D8%AF%D8%A7%D9%85%D8%A9'
STUDY = 'https://rssj.ncss.gov.sa/index.php/rssj/article/view/257'

CSS = '''<style id="ux8-css">
.hr-cta{display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap;background:var(--navy);color:#fff;padding:16px 20px;margin:18px 0 22px;border-right:4px solid var(--coral)}
.hr-cta span{font-weight:600;line-height:1.8}.hr-cta .btn{margin:0}
.pf{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:18px 0 24px}
.pf-card{display:grid;grid-template-columns:96px 1fr;gap:16px;align-items:center;background:#fff;border:1px solid var(--line);border-top:3px solid var(--coral);padding:14px}
.pf-card img{width:96px;height:auto;display:block}.pf-card small{color:var(--coral);font-weight:600;font-size:12.5px}
.pf-card h3{font-size:16px;color:var(--navy);line-height:1.6;margin:4px 0 10px}.pf-card .btn{margin:0;padding:9px 16px}
.hr-pre{margin-bottom:14px}.hr-pre .hr-btns{margin-top:12px}
@media(max-width:700px){.pf{grid-template-columns:1fr}.pf-card{grid-template-columns:72px 1fr}.pf-card img{width:72px}.hr-cta{justify-content:center;text-align:center}}
</style>'''
TEASER_OLD = '<p class="hr-teaser">لا تعرف من أين تبدأ؟ <a href="#readiness-go">قِس صمود جمعيتك المالي مجانًا</a></p>'
TEASER_NEW = ('<div class="hr-cta"><span>لا تعرف من أين تبدأ؟ عشرة أسئلة في ثلاث دقائق تكشف درجة صمود جمعيتك.</span>'
              '<a class="btn btn-coral" href="#readiness-go">قِس صمود جمعيتك مجانًا</a></div>')
PF = ('<div class="pf" aria-label="الأكثر طلبًا">'
      '<div class="pf-card"><img src="pubs/book-480.webp" alt="غلاف كتاب استدامة العطاء" width="96" height="137" loading="lazy"><div><small>كتاب</small><h3>استدامة العطاء</h3>'
      '<a class="btn btn-coral" href="%s" target="_blank" rel="noopener">شراء الكتاب</a></div></div>'
      '<div class="pf-card"><img src="pubs/cover16-480.webp" alt="غلاف الدراسة المحكّمة" width="96" height="128" loading="lazy"><div><small>دراسة محكّمة · ٢٠٢٦</small><h3>تطوير أدوات تمويل مبتكرة لتعزيز الاستدامة المالية للمنظمات غير الربحية</h3>'
      '<a class="btn btn-navy" href="%s" target="_blank" rel="noopener">قراءة الدراسة</a></div></div></div>') % (BOOK, STUDY)
GATE_OLD = ("side.innerHTML='<form class=\"hr-gate\" id=\"hr-gate\" novalidate><span class=\"hr-eye\">نتيجتك جاهزة</span><h3>أين نرسل تقرير جمعيتك؟</h3>'+\n"
            "      '<p>اكتب اسم الجهة وبريدها، لتظهر النتيجة ويصلك التقرير كاملًا على البريد.</p>'+")
GATE_NEW = ("var _r=calc();side.innerHTML='<div class=\"hr-res hr-pre\" aria-live=\"polite\"><span class=\"hr-eye\">مؤشر الصمود المالي</span>'+\n"
            "      '<div class=\"hr-score\">'+num(_r.score)+'<small> من ١٠٠</small></div><h3>'+_r.lvl+'</h3><p>'+_r.txt+'</p>'+\n"
            "      _r.dims.map(function(x){return '<div class=\"hr-ax\"><span>'+x.d.n+'</span><div class=\"hr-bar\"><i style=\"width:'+x.p+'%\"></i></div><b>'+num(x.p)+'٪</b></div>'}).join('')+\n"
            "      '<div class=\"hr-btns\"><a class=\"hr-btn\" href=\"'+wa(_r.weak.d.svc,num(_r.score))+'\" target=\"_blank\" rel=\"noopener\">اطلب خدمة: '+_r.weak.d.svc+'</a></div></div>'+\n"
            "      '<form class=\"hr-gate\" id=\"hr-gate\" novalidate><span class=\"hr-eye\">التقرير المفصّل</span><h3>أين نرسل تقرير جمعيتك المفصّل؟</h3>'+\n"
            "      '<p>أضعف نقطة في موارد جمعيتك، ومصادر الدخل التي تستحق التطوير، وإصدارات تساعدكم، تظهر هنا وتصلك على البريد.</p>'+")
BTN_OLD = "'<button class=\"hr-btn\" type=\"submit\">اعرض النتيجة</button>'"
BTN_NEW = "'<button class=\"hr-btn\" type=\"submit\">اعرض التقرير المفصّل</button>'"

files = [os.path.join(ROOT, 'index.html')] + glob.glob(os.path.join(ROOT, '*/index.html')) + glob.glob(os.path.join(ROOT, 'services/*/index.html'))
for fp in files:
    s = open(fp, encoding='utf-8').read()
    if 'id="ux7-js"' not in s or 'id="ux8-css"' in s: continue
    for o, n, lab in [(TEASER_OLD, '', 'teaser'), (GATE_OLD, GATE_NEW, 'gate'), (BTN_OLD, BTN_NEW, 'btn')]:
        if s.count(o) != 1: sys.exit('لم أجد %s في %s' % (lab, fp))
        s = s.replace(o, n)
    m = re.search(r'<p class="svc-sub">.*?</p>', s, re.S)
    if not m: sys.exit('svc-sub غير موجود في ' + fp)
    s = s[:m.end()] + TEASER_NEW + s[m.end():]
    i = s.find('<div class="page" id="pubs"'); m = re.compile(r'<p class="intro">.*?</p>', re.S).search(s, i)
    if not m: sys.exit('مقدمة الإصدارات غير موجودة في ' + fp)
    s = s[:m.end()] + PF + s[m.end():]
    s = s.replace('</head>', CSS + '</head>', 1)
    open(fp, 'w', encoding='utf-8').write(s); print('طُبّق:', fp)
