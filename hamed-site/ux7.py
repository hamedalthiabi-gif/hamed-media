# ux7.py — روابط مباشرة لكل إصدار وكل خدمة (طلب تغريد ٢٦ ديسمبر ٢٠٢٦)
# #pubs/<مفتاح> يفتح الإصدار نفسه (بطاقة في أعلى الإصدارات)، و#store/<مفتاح> يفتح الخدمة نفسها.
# المفتاح: pubNN لملفات PDF، وإلا i-xxxxxx (من رابط العنصر) للإصدارات، وs-xxxxxx (من اسم الخدمة) للخدمات.
# python3 agent/site_links.py يولّد سجل الروابط الذي يستعمله وكيل المحتوى. التشغيل: python3 hamed-site/ux7.py
import os, glob, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'live')

JS = r'''<script id="ux7-js">(function(){
var WA='https://wa.me/966554070212?text=';function wa(t){return WA+encodeURIComponent(t)}
function key(str){var b=new TextEncoder().encode(str),h=0x811c9dc5;for(var i=0;i<b.length;i++){h^=b[i];h=Math.imul(h,0x01000193)>>>0}return ('000000'+h.toString(36)).slice(-6)}
function txt(e,s){var x=e&&e.querySelector(s);return x?x.textContent.trim():''}
function pubKey(e){var r=e.querySelector('.read-pub[data-pdf]');if(r){var m=r.getAttribute('data-pdf').match(/(pub\d+)\.pdf/);if(m)return m[1]}
 var a=e.tagName==='A'?e:e.querySelector('a[href]');return a?'i-'+key(a.getAttribute('href')):''}
function svcKey(e){return 's-'+key(txt(e,'h3'))}
window.__siteKey={pub:pubKey,svc:svcKey,key:key};
function clear(){[].forEach.call(document.querySelectorAll('.pub-hl,.svc-hl'),function(x){x.remove()});[].forEach.call(document.querySelectorAll('.dl-on'),function(x){x.classList.remove('dl-on')})}
function box(cls,tag,title,desc,btns){var d=document.createElement('div');d.className=cls;d.innerHTML='<small></small><h2></h2><p></p><div class="ph-act"></div>';
 d.querySelector('small').textContent=tag;d.querySelector('h2').textContent=title;d.querySelector('p').textContent=desc;if(!desc)d.querySelector('p').remove();
 btns.forEach(function(b){var a=document.createElement(b.click?'button':'a');a.className='btn '+b.c;a.textContent=b.t;if(b.click){a.type='button';a.onclick=b.click}else{a.href=b.h;if(/^https?:/.test(b.h)){a.target='_blank';a.rel='noopener'}}d.querySelector('.ph-act').appendChild(a)});return d}
function show(d,wrap,card){wrap.insertBefore(d,wrap.firstChild);if(card)card.classList.add('dl-on');setTimeout(function(){d.scrollIntoView({block:'start'});scrollBy(0,-90)},80)}
function go(){clear();var m=location.hash.match(/^#(pubs|store)\/([a-z0-9-]+)/);if(!m)return;
 if(m[1]==='pubs'){var els=document.querySelectorAll('#pubs article.pub, #pubs a.art, #pubs a.vid, #pubs .link-list li'),c=null;
  for(var i=0;i<els.length;i++)if(pubKey(els[i])===m[2]){c=els[i];break}if(!c)return;
  var t=txt(c,'h3')||txt(c,'strong')||txt(c,'b'),tag=txt(c,'.pub-tag')||txt(c,'small')||'إصدار',ds=txt(c,'.pub-body p')||txt(c,'p'),r=c.querySelector('.read-pub'),a=c.tagName==='A'?c:c.querySelector('a[href]');
  var b=[];if(r)b.push({t:'اقرأ الإصدار',c:'btn-navy',click:function(){r.click()}});else if(a)b.push({t:(a.textContent.replace('←','').trim()||'افتح').slice(0,30),c:'btn-navy',h:a.href});
  b.push({t:'قِس صمود جمعيتك مجانًا',c:'btn-coral',h:'#readiness'});b.push({t:'تحدّث معنا عن تطبيقه',c:'btn-line',h:wa('السلام عليكم، اطّلعت على «'+t+'» وأرغب في جلسة استشارية لتطبيقه في جهتنا')});
  var w=document.querySelector('#pubs .pubs-top .wrap');if(w)show(box('pub-hl',tag,t,ds,b),w,c)}
 else{var ps=document.querySelectorAll('#store .prod'),p=null;for(var j=0;j<ps.length;j++)if(svcKey(ps[j])===m[2]){p=ps[j];break}if(!p)return;
  var t2=txt(p,'h3'),wl=p.querySelector('a[href*="wa.me"]');
  var w2=document.querySelector('#store section.store .wrap');if(w2)show(box('svc-hl',txt(p,'.cat')||'خدمة',t2,txt(p,'.pdesc'),[{t:'ابدأ المحادثة على واتساب',c:'btn-coral',h:wl?wl.href:wa('السلام عليكم، أرغب في خدمة: '+t2)},{t:'قِس صمود جمعيتك مجانًا',c:'btn-navy',h:'#readiness'},{t:'كل الخدمات',c:'btn-line',h:'#store'}]),w2,p)}}
addEventListener('hashchange',function(){setTimeout(go,0)});if(document.readyState==='complete')go();else addEventListener('load',go,{once:true});
})();</script>'''
CSS = '''<style id="ux7-css">.svc-hl{background:#fff;border:1px solid var(--line);border-right:4px solid var(--coral);padding:22px;margin:0 0 28px}
.svc-hl small{color:var(--coral);font-weight:600}.svc-hl h2{font-size:22px;color:var(--navy);margin:6px 0 8px;line-height:1.5}.svc-hl p{color:var(--muted);margin:0 0 16px;line-height:1.9}
.svc-hl .ph-act,.pub-hl .ph-act{display:flex;gap:10px;flex-wrap:wrap}.svc-hl .btn,.pub-hl .btn{margin:0}
.btn-line{background:transparent;border:1px solid var(--navy)!important;color:var(--navy)}
.dl-on{outline:3px solid var(--coral);outline-offset:3px}</style>'''
OLD_HOOK = "addEventListener('hashchange',function(){setTimeout(pubHL,0)});if(document.readyState==='complete')pubHL();else addEventListener('load',pubHL,{once:true});"

files = [os.path.join(ROOT, 'index.html')] + glob.glob(os.path.join(ROOT, '*/index.html')) + glob.glob(os.path.join(ROOT, 'services/*/index.html'))
for fp in files:
    s = open(fp, encoding='utf-8').read()
    if 'id="ux6-js"' not in s or 'id="ux7-js"' in s: continue
    if s.count(OLD_HOOK) != 1: sys.exit('لم أجد ربط pubHL في ' + fp)
    s = s.replace(OLD_HOOK, '').replace('</head>', CSS + '</head>', 1).replace('</body></html>', JS + '\n</body></html>', 1)
    open(fp, 'w', encoding='utf-8').write(s); print('طُبّق:', fp)
