"""Merge verified Phase II rows into the existing Obsidian library, idempotently."""
import json
import re
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path('Biomedical Resource Library')
AUDIT = ROOT / '13 - Search Audit'
SOURCE = AUDIT / 'Resource Registry.jsonl'
files = sorted(AUDIT.glob('Phase II *Registry.jsonl'))
rows = [json.loads(line) for file in files for line in file.read_text().splitlines() if line.strip()]
old = [json.loads(line) for line in SOURCE.read_text().splitlines() if line.strip()]
seen = {row['id'] for row in old}
assert len(rows) == len({row['id'] for row in rows})
assert all(row['id'] not in seen for row in rows) or all(row['id'] in seen for row in rows)
assert all(urlsplit(row['url']).scheme == 'https' for row in rows)
assert len({(urlsplit(row['url']).netloc.lower(), urlsplit(row['url']).path.rstrip('/')) for row in old + rows}) == len(old + rows) or all(row['id'] in seen for row in rows)

paths = {p.stem: p for p in ROOT.rglob('*.md')}
def link(row):
    return f"[[{row['section']}#^{row['id']}|{row['name']}]] · Tier {row['tier']} · Level {row['level']}"

def entry(row):
    lines = [f"### {row['name']}", '', f"- **Tier {row['tier']} · Level {row['level']}** · {row['type']}"]
    for key, label in [('creator','Creator'),('subjects','Subjects'),('contents','Contents'),('answers','Answers'),('alignment','Alignment'),('access','Access'),('limitations','Limitations'),('verified','Verified')]:
        value = row.get(key)
        if value:
            if isinstance(value, list): value = ', '.join(value)
            if key == 'creator': value += ' · ' + row.get('region','')
            lines.append(f'- **{label}** · {value}')
    links = [('[Main resource]', row['url'])] + [(f"[{item['label']}]",item['url']) for item in row.get('links',[])]
    lines.append('- **Links** · ' + ' · '.join(f'{label}(<{url}>)' for label,url in links))
    tags = ' '.join('#'+x for x in [re.sub(r'[^a-z0-9]+','-',row['section'].lower()).strip('-'), *row.get('formats',[])])
    lines.extend(['- '+tags, '', '^'+row['id'], ''])
    return '\n'.join(lines)

by_section = {}
for row in rows: by_section.setdefault(row['section'], []).append(row)
for section, items in by_section.items():
    p = paths[section]; txt = p.read_text()
    fresh = [row for row in items if '^'+row['id'] not in txt]
    if fresh:
        marker = '## Verified resources\n'
        assert marker in txt, p
        txt = txt.replace(marker, marker+'\n'+'\n'.join(entry(row) for row in fresh)+'\n', 1)
        p.write_text(txt)

format_pages = {'interactive':'Interactive Question Banks','static':'Static Question Banks','exams':'Examination Archives','courses':'Complete Courses','notes':'Comprehensive Notes','recordings':'Downloadable Lectures','anki':'Anki Collections'}
region_pages = {'United States':'American Repositories','Canada':'Canadian Repositories','United Kingdom':'British Repositories','Australia':'Australian Repositories','New Zealand':'Australian Repositories','India':'Asian Repositories','Singapore':'Asian Repositories','Hong Kong':'Asian Repositories'}
def add_index(page, row):
    p=paths[page]; txt=p.read_text(); item='- '+link(row)
    if item not in txt:
        if page == 'Interactive Question Banks' and '## Interactive lessons with checkpoints' in txt:
            txt=txt.replace('## Interactive lessons with checkpoints',item+'\n\n## Interactive lessons with checkpoints',1)
        elif '[[00 - Master Index|Master Index]]' in txt:
            txt=txt.replace('[[00 - Master Index|Master Index]]',item+'\n\n[[00 - Master Index|Master Index]]',1)
        else: txt+='\n'+item+'\n'
        p.write_text(txt)

for row in rows:
    for tag in row.get('formats',[]):
        if tag in format_pages: add_index(format_pages[tag],row)
    add_index(region_pages.get(row.get('region'),'Other International Repositories'),row)
    if row.get('student'): add_index('Student-Created Collections',row)
    if row.get('university') and any(tag in row.get('formats',[]) for tag in ('courses','exams')): add_index('University Course and Exam Archives',row)

p=paths['Academic Levels']; txt=p.read_text()
for level in range(2,8):
    relevant=[]
    for row in rows:
        numbers=[int(n) for n in re.findall(r'[1-7]',str(row['level']))]
        if numbers and min(numbers)<=level<=max(numbers): relevant.append(row)
    marker=f'## Level {level}\n'
    assert marker in txt
    additions=''.join('- '+link(row)+'\n' for row in relevant if '^'+row['id'] not in txt.split(marker,1)[1].split('\n## ',1)[0])
    if additions: txt=txt.replace(marker,marker+'\n'+additions,1)
p.write_text(txt)

combined=old+[row for row in rows if row['id'] not in seen]
SOURCE.write_text(''.join(json.dumps(row,ensure_ascii=False)+'\n' for row in combined))
count=Counter(row['tier'] for row in combined)
summary=json.loads((AUDIT/'Library Counts.json').read_text())
summary.update({'total':len(combined),'S':count['S'],'A':count['A'],'B':count['B']})
(AUDIT/'Library Counts.json').write_text(json.dumps(summary,indent=2)+'\n')
p=paths['00 - Master Index']; txt=p.read_text()
txt=re.sub(r'\*\*\d+ verified resources\*\* · \d+ Tier S · \d+ Tier A · \d+ Tier B',f"**{len(combined)} verified resources** · {count['S']} Tier S · {count['A']} Tier A · {count['B']} Tier B",txt,count=1)
if '[[12 - Phase II Discoveries|Phase II Discoveries]]' not in txt:
    txt=txt.replace('[[12 - Hidden Gems|Hidden Gems]]', '[[12 - Hidden Gems|Hidden Gems]] · [[12 - Phase II Discoveries|Phase II Discoveries]]',1)
p.write_text(txt)

rank=['open-michigan-medical-curriculum','mit-20201-mechanisms-drug-actions','physio-mcq-physiotherapy','lucan-med-sba','mockdocs-arcom','medschoolatlas-georgetown-notes','nptel-iiser-human-physiology','nptel-iitm-biochemistry','nptel-kharagpur-immunology','pharmaceutical-calculations-hub','studystore-mcat-practice','medshake-french-pharmacy-internat','abeerlearns-step1','cmu-rule-biochem-03231','lyon1-pharmacy-exam-annals']
by_id={row['id']:row for row in rows}
rank=[x for x in rank if x in by_id]
out=['# Phase II Discoveries','','[[00 - Master Index|Master Index]]','','These entries were discovered after the original 86-resource investigation. They were added to the existing subject pages and the canonical registry. Rankings reflect observed depth and independent learning value, with access limits stated on each entry.','','## Fifteen strongest additions','']
for i,id in enumerate(rank,1):
    row=by_id[id]
    out.append(f"{i}. {link(row)} — {row['contents']}")
out+=['','## All Phase II additions','']
for row in rows: out.append('- '+link(row))
out+=['','## Investigation record','','See [[Checkpoint]], [[Coverage Matrix]] and [[Pending Investigation]] for the current gate and remaining leads. Detailed paths and evidence are in [[Phase II Leads Search]], [[Phase II Exams Search]], [[Phase II Foundations Search]] and [[Phase II Pharmacy Search]].','']
(ROOT/'12 - Phase II Discoveries.md').write_text('\n'.join(out))
print('Phase II rows',len(rows),'canonical total',len(combined),dict(count))
