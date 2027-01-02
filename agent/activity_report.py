"""ملخص سجل الأعمال: python3 agent/activity_report.py [السنة] [--week YYYY-MM-DD]
يقرأ agent/company/activity/<السنة>.json ويكتب agent/company/reports/activity-<السنة>.md
مع --week <أول يوم> يطبع أيضًا أعمال الأيام السبعة التي تبدأ به (مادة منشور «مختصر أسبوعنا»)."""
import json, sys, datetime as dt, collections as C, pathlib
R = pathlib.Path(__file__).resolve().parent
args = sys.argv[1:]
year = next((a for a in args if a.isdigit()), str(dt.date.today().year))
week = args[args.index('--week') + 1] if '--week' in args else None
D = json.load(open(R / f'company/activity/{year}.json'))
E = [e for e in D['entries'] if e.get('status', 'done') == 'done']
ids = [e['id'] for e in D['entries']]
dups = [i for i, n in C.Counter(ids).items() if n > 1]
by = C.Counter(e['type'] for e in E)
ben = sum(e['beneficiaries'] for e in E if isinstance(e.get('beneficiaries'), int))
miss = [e for e in E if e['type'] in ('دورة', 'ورشة', 'محاضرة', 'ملتقى', 'جلسة استشارية') and not isinstance(e.get('beneficiaries'), int)]
orgs = sorted({e['org'] for e in E if e.get('org')})
cities = sorted({e['city'] for e in E if e.get('city')})
L = [f'# سجل أعمال {year}', '', f'آخر تحديث: {dt.date.today()}', '',
     '| النوع | العدد |', '| --- | --- |'] + [f'| {t} | {by.get(t, 0)} |' for t in D['types']] + [
     f'| المجموع | {len(E)} |', '',
     f'- المستفيدون (المعروف عددهم): {ben}', f'- أعمال بلا عدد مستفيدين: {len(miss)}',
     f'- الجهات المستفيدة: {len(orgs)}', f'- المدن: {len(cities)} ({"، ".join(cities)})']
(R / f'company/reports/activity-{year}.md').write_text('\n'.join(L) + '\n')
out = {'total': len(E), 'by_type': dict(by), 'beneficiaries': ben, 'orgs': len(orgs), 'cities': len(cities),
       'missing_beneficiaries': [f"{e['date']} {e['title']}" for e in miss], 'duplicate_ids': dups}
if week:
    a = dt.date.fromisoformat(week); b = a + dt.timedelta(7)
    out['week'] = [e for e in E if a <= dt.date.fromisoformat(e['date']) < b]
print(json.dumps(out, ensure_ascii=False, indent=1))
