"""Generate concise cross-linked examination views from canonical resource IDs."""
import json
from pathlib import Path

root = Path('Biomedical Resource Library')
rows = {r['id']: r for r in map(json.loads, (root/'13 - Search Audit/Resource Registry.jsonl').open())}

def ref(key):
    r = rows[key]
    return f"[[{r['section']}#^{key}|{r['name']}]]"

groups = [
 ('MCAT B/B',['tebscribe-mcat-practice','openmcat-github-question-banks','physio-mcq-physiotherapy','uw-pbio376-physiology-exams','biology-problems-oer']),
 ('MCAT C/P',['tebscribe-mcat-practice','openmcat-github-question-banks','wvu-chem233234-organic-exams','udel-sametz-organic-chem321-exams','ccbc-baum-algebra-physics-exams','utaustin-laude-ch302-practice','calgary-chem351353-past-papers']),
 ('MCAT P/S',['tebscribe-mcat-practice','openmcat-github-question-banks']),
 ('MCAT Full-Length and Section Examinations',['tebscribe-mcat-practice','openmcat-github-question-banks','premier-mcat-free-bank','mcat-study-taziz']),
 ('USMLE Step 1',['medlearnity-qlearn-step1-free','choicehub-preclinical-foundations','medical-usmle-makar-step1','abeerlearns-step1','cohort-step1','webpath-utah']),
 ('COMLEX Level 1',['medlearnity-qlearn-comlex-free','mockdocs-arcom','bone-wizardry-omm','tenderpoints-hub']),
 ('Undergraduate Biology',['biology-problems-oer','uw-pbio376-physiology-exams','physio-mcq-physiotherapy']),
 ('Undergraduate Biochemistry',['uwec-chem352-biochemistry-exams','cmu-rule-biochem-03231','uleth-bchm3300','mit-20201-mechanisms-drug-actions']),
 ('Undergraduate Chemistry',['tamu-keeney-chem101102-exams','utaustin-laude-ch302-practice','kahn-umd-exams']),
 ('Undergraduate Organic Chemistry',['wvu-chem233234-organic-exams','brooklyn-horowitz-organic-exams','udel-sametz-organic-chem321-exams','towson-sweeting-organic-old-exams','calgary-chem351353-past-papers']),
 ('Undergraduate Physiology and Anatomy',['uw-pbio376-physiology-exams','physio-mcq-physiotherapy','monash-physiology-quiz-bank']),
 ('Undergraduate Genetics and Molecular Biology',['mit-703-genetics-department-archive','lehigh-bios115-genetics']),
 ('Undergraduate Immunology and Microbiology',['davidson-immunology-exams','calicut-bsc-medical-microbiology-exams','immunopaedia-core-immunology','emory-clinical-micro-cases']),
 ('Undergraduate Physics and Statistics',['ccbc-baum-algebra-physics-exams','syracuse-phy211-practice-exams','york-bland-applied-biostats']),
 ('Pharmacy Examination Practice',['ubc-pharmacology-student-association-problem-sets','pharmaceutical-calculations-hub','pebc-qualifying-official','openexamprep-naplex','tsmu-pharmacy-pharmacology-test-bank']),
 ('Interactive Question Banks',['tebscribe-mcat-practice','openmcat-github-question-banks','medlearnity-qlearn-step1-free','medlearnity-qlearn-comlex-free','choicehub-preclinical-foundations','physio-mcq-physiotherapy']),
 ('Experimental and Passage-Based Reasoning',['tebscribe-mcat-practice','openmcat-github-question-banks','uwec-chem352-biochemistry-exams','biology-problems-oer']),
 ('Clinical Vignette Collections',['medlearnity-qlearn-step1-free','medlearnity-qlearn-comlex-free','choicehub-preclinical-foundations','webpath-utah','mockdocs-arcom']),
 ('University Past Examination Archives',['uw-pbio376-physiology-exams','wvu-chem233234-organic-exams','uwec-chem352-biochemistry-exams','tamu-keeney-chem101102-exams','mit-703-genetics-department-archive','brooklyn-horowitz-organic-exams','udel-sametz-organic-chem321-exams','calicut-bsc-medical-microbiology-exams']),
]

lines=['# Examination Practice Index','','[[00 - Master Index|Master Index]] · [[15 - Top 25 Examination Practice Resources|Top 25 Examination Practice Resources]] · [[16 - Undergraduate to MCAT to Step 1 — Practice Progression|Practice Progression]]','','These are crosslinks to verified canonical entries. Categories overlap; they do not imply an official exam endorsement. The registry and each entry state access and limits.']
for heading, keys in groups:
    lines += ['',f'## {heading}',''] + [f'- {ref(k)} · Tier {rows[k]["tier"]}' for k in keys]
(root/'14 - Examination Practice Index.md').write_text('\n'.join(lines)+'\n')

rank=['physio-mcq-physiotherapy','tebscribe-mcat-practice','openmcat-github-question-banks','tamu-keeney-chem101102-exams','wvu-chem233234-organic-exams','uwec-chem352-biochemistry-exams','uw-pbio376-physiology-exams','mit-703-genetics-department-archive','biology-problems-oer','ccbc-baum-algebra-physics-exams','webpath-utah','ubc-pharmacology-student-association-problem-sets','mockdocs-arcom','medical-usmle-makar-step1','lucan-med-sba','cohort-step1','abeerlearns-step1','pharmaceutical-calculations-hub','medlearnity-qlearn-step1-free','medlearnity-qlearn-comlex-free','choicehub-preclinical-foundations','calgary-chem351353-past-papers','brooklyn-horowitz-organic-exams','udel-sametz-organic-chem321-exams','utaustin-laude-ch302-practice']
assert len(rank)==25 and len(set(rank))==25
lines=['# Top 25 Examination Practice Resources','','[[14 - Examination Practice Index|Examination Practice Index]]','','Ranked by verified practice depth, breadth, question quality and independent use. Older, AI-assisted and course-specific material has limitations in each canonical entry. Rankings are provisional while discovery remains active.','','## Ranked resources','']
lines += [f'{i}. {ref(k)} — {rows[k]["contents"]}' for i,k in enumerate(rank,1)]
lines += ['','## Question-volume summary','','| Evidence class | Verified scope |','| --- | --- |','| Exact accessible question records | TebScribe 902; OpenMCAT 300 across 30 passages; QLearn Step 1 48; QLearn COMLEX 42. These sum to 1,292 item slots across four distinct sites; cross-site textual overlap has not been audited. |','| Exact source dataset, separate | Physio MCQ has 8,965 records and 8,894 distinct question texts; answer accuracy has not been independently audited. |','| Displayed topic counts | ChoiceHub publicly lists 67 Foundations and 26 Mechanisms of Disease items, 93 in total; sampled stems opened, but answer feedback was not tested. |','| Exam forms, not item counts | Texas A&M CHEM 101/102 lists 32 exam forms with keys. UW PBIO 375–376 has 18 exams and 18 keys. WVU CHEM 233/234 lists 28 exam forms with keys. UW–Eau Claire CHEM 352 lists 13 old exams plus three current exams. |','| Partial counts or estimates | Dr Ray Makar first index page labels 98 questions; six index pages exist, but full unique volume is unknown. MIT 7.03 has roughly 200 topic-sorted old problems in addition to multi-year exams; this is approximate. |','| Unknown | Most other collections lack audited unique-question totals. No invented totals are used. |','']
(root/'15 - Top 25 Examination Practice Resources.md').write_text('\n'.join(lines))

lines=['# Undergraduate to MCAT to Step 1 — Practice Progression','','[[14 - Examination Practice Index|Examination Practice Index]]','','A sequence of practice difficulty, using canonical question collections. Move on when you can explain the errors you make; there is no fixed score threshold across these different sources.','','## 1. Undergraduate foundations','']
lines += [f'- {ref(k)}' for k in ['tamu-keeney-chem101102-exams','utaustin-laude-ch302-practice','wvu-chem233234-organic-exams','ccbc-baum-algebra-physics-exams','uwec-chem352-biochemistry-exams','mit-703-genetics-department-archive','uw-pbio376-physiology-exams']]
lines += ['','## 2. MCAT integration and passages','']+[f'- {ref(k)}' for k in ['tebscribe-mcat-practice','openmcat-github-question-banks','biology-problems-oer','mcat-study-taziz']]
lines += ['','## 3. Preclinical mechanisms and vignettes','']+[f'- {ref(k)}' for k in ['webpath-utah','cohort-step1','abeerlearns-step1','medlearnity-qlearn-step1-free','choicehub-preclinical-foundations','medical-usmle-makar-step1','medlearnity-qlearn-comlex-free']]
lines += ['','These sources are supplementary practice. Site-specific questions are not substitutes for official assessment blueprints.']
(root/'16 - Undergraduate to MCAT to Step 1 — Practice Progression.md').write_text('\n'.join(lines)+'\n')
print('Generated exam index, ranked practice page and progression')
