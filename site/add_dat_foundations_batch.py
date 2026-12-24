"""Record the verified DAT-transfer foundational biology batch."""
import json
from pathlib import Path

root = Path('Biomedical Resource Library/13 - Search Audit')
target = root / 'Phase II DAT Registry.jsonl'
rows = [
    dict(
        id='kenz-dat-science-chapter-quizzes',
        name='Kenz Test Prep DAT Science Chapter Quizzes', tier='S', level='2–5',
        section='DAT and cDAT', creator='Kenz Test Prep independent education team',
        region='United States', type='DAT and OAT science chapter quiz and study-summary ecosystem',
        subjects=['DAT Biology','DAT General Chemistry','DAT Organic Chemistry','Canadian DAT Biology','Canadian DAT General Chemistry','Cell biology','Genetics','Human physiology','Immunology','Organic reaction mechanisms'],
        formats=['interactive','exams','notes'],
        contents='Thirty public science question chapters and corresponding review-summary chapters: ten Biology, ten General Chemistry, ten Organic Chemistry. Direct browser DOM audit of all 30 question pages found 61 timed quiz forms and 1,078 question positions (394 Biology, 284 General Chemistry, 400 Organic Chemistry). Sampled five-choice Biology and Organic Chemistry items. The linked study summaries include substantial diagrams and detailed concept explanations.',
        answers='Quiz pages state that See Result marks answers and shows explanations. Opened and started the 16-item Nervous System form and read its five-choice first item; the end-of-form scoring/review route was not completed. The sampled Organic Chemistry page embeds full solution text and distractor explanations.',
        alignment='American DAT Biology, General Chemistry and Organic Chemistry; Biology and General Chemistry also transfer to cDAT and foundational MCAT B/B and C/P.',
        access='All 30 question pages fetched in a normal browser without signup; the separate lab subdomain hosts open chapter summaries. Some automated text clients encounter an anti-bot interstitial on the quiz domain.',
        limitations='Question positions are exact DOM counts, not audited unique items: 19 image-only question elements have no extractable prompt text and some generic stems recur with potentially different figures. Test quality and complete score-review flow were sampled, not comprehensively graded. The AI Tutor is optional and daily-limited.',
        verified='2026-12-23. Browser opened and parsed all 30 public chapter quiz pages (HTTP 200), counted 61 actual forms and 1,078 question elements, opened a five-choice Nervous System form, and inspected solution-bearing Organic Chemistry pages. Opened linked Biology, General Chemistry and Organic Chemistry review summaries and creator About page.',
        url='https://kenztestprep.com/i-cellq-2/',
        links=[{'label':'Biology quiz index','url':'https://kenztestprep.com/biology-questions/'}, {'label':'General Chemistry quiz index','url':'https://kenztestprep.com/chemistry-questions/'}, {'label':'Organic Chemistry quiz index','url':'https://kenztestprep.com/organic-chemistry-questions/'}, {'label':'Study summaries','url':'https://lab.kenztestprep.com/i-cells/'}],
        question_styles=['Factual recall','Conceptual application','Quantitative problem-solving','Timed assessment']
    ),
    dict(
        id='arizona-biology-project-problem-sets',
        name='University of Arizona Biology Project Problem Sets', tier='A', level='2–5',
        section='Biology', creator='University of Arizona Biology Project faculty and staff',
        region='United States', type='Interactive foundational biology problem-set ecosystem',
        subjects=['Cell biology','Biochemistry','Metabolism','Enzymology','Genetics','Molecular biology','Immunology','Developmental biology','Human biology','DAT Biology'],
        formats=['interactive','exams','notes'],
        contents='University-hosted site map lists 42 named problem-set/tutorial strands across biochemistry, cell and molecular biology, genetics, development, human biology, immunology, and chemical health, plus activities. Sampled the 16-question Energy, Enzymes, and Catalysis set and the 10-problem meiosis tutorial. Five-choice problem links provide correct-answer feedback and an explanatory tutorial for an incorrect choice.',
        answers='Opened an enzyme-kinetics item, its Correct page and the linked multi-paragraph tutorial explaining the allosteric inhibitor graph. Feedback depth varies by strand.',
        alignment='Foundational DAT/cDAT Biology and MCAT B/B; some biochemistry, pH and genetics also support General Chemistry and preclinical work.',
        access='Open university-hosted HTML; no sign-in for sampled problems and feedback.',
        limitations='Legacy material dates mainly from 1996–2004; some older molecular-visualization activities require unavailable software. Check dated clinical or molecular details against current teaching. Total unique item count was not audited.',
        verified='2026-12-23. Opened the University of Arizona project and site map, enzyme problem-set index, actual five-choice question, correct response page and explanatory tutorial; opened meiosis problem list. Site identifies its university authorship.',
        url='https://biology.arizona.edu/site.html',
        links=[{'label':'Enzymes and catalysis problems','url':'https://biology.arizona.edu/biochemistry/problem_sets/energy_enzymes_catalysis/energy_enzymes_catalysis.html'}, {'label':'Meiosis self-test','url':'https://biology.arizona.edu/cell_bio/tutorials/meiosis/problems.html'}, {'label':'Human genetics problems','url':'https://biology.arizona.edu/human_bio/problem_sets/human_genetics/human_genetics.html'}],
        university=True,
        question_styles=['Factual recall','Conceptual application','Experimental interpretation']
    ),
    dict(
        id='mit-701sc-fundamentals-biology-practice',
        name='MIT 7.01SC Fundamentals of Biology Practice Course', tier='S', level='2–5',
        section='Biology', creator='MIT OpenCourseWare Biology faculty and teaching assistants',
        region='United States', type='Complete self-study introductory biology course with practice',
        subjects=['Biochemistry','Macromolecules','Enzymes','Respiration','Photosynthesis','Molecular biology','Genetics','Recombinant DNA','DAT Biology'],
        formats=['courses','interactive','exams','notes','recordings'],
        contents='Four self-study units—biochemistry, molecular biology, genetics and recombinant DNA—with faculty lecture videos, session-level interactive concept checks, practice problem PDFs with solutions, teaching-assistant problem-solving videos and four unit exams with keys. The opened enzyme/ATP session includes three actual concept-check questions plus separate practice problems and solutions.',
        answers='Interactive concept checks mark selected answers; practice problems and four exams have separate solutions/keys on the course pages.',
        alignment='Foundational DAT/cDAT Biology and MCAT B/B; a step from factual recall to university-level experimental reasoning.',
        access='Open MIT OCW course pages and downloadable teaching files without login.',
        limitations='Introductory rather than DAT-formatted; some 2011 teaching examples may need current-context checks. Separate MIT 7.014 and 7.016 exam archives are crosslinked, with possible topical overlap; no shared-item count is claimed.',
        verified='2026-12-23. Opened four-unit course index, enzyme/ATP session with three actual four/five-choice concept checks and problem/solution links, and Exam 1 page; publisher lists keys and instructional videos.',
        url='https://ocw.mit.edu/courses/7-01sc-fundamentals-of-biology-fall-2011/',
        links=[{'label':'Enzyme and ATP concept checks','url':'https://ocw.mit.edu/courses/7-01sc-fundamentals-of-biology-fall-2011/pages/biochemistry/biochemical-reactions-enzymes-and-atp/'}, {'label':'Biochemistry Exam 1','url':'https://ocw.mit.edu/courses/7-01sc-fundamentals-of-biology-fall-2011/pages/biochemistry/exam-1/'}],
        university=True,
        question_styles=['Factual recall','Conceptual application','Experimental interpretation']
    ),
    dict(
        id='mit-intro-biology-exam-archives',
        name='MIT Introductory Biology Released Exam Archives', tier='A', level='2–5',
        section='Biology', creator='MIT Department of Biology course teams',
        region='United States', type='Released university biology examinations and solution PDFs',
        subjects=['Biochemistry','Cell biology','Genetics','Molecular biology','Ecology','DAT Biology'],
        formats=['exams','static'],
        contents='Bundled related MIT OCW introductory-biology assessment archives as one resource: 7.014 (2005) has three practice quizzes, three course quizzes, three solution files and a cumulative practice final; 7.016 (2018) has three exams with separate solutions. The opened 13-page 7.014 practice quiz includes protein/membrane, photosynthesis, metabolism and enzyme-energy problems with solutions in the same PDF.',
        answers='Practice quizzes include solutions; course quiz and 7.016 exam pages link separate solution PDFs.',
        alignment='University prerequisite practice that transfers to DAT/cDAT Biology and MCAT B/B concept application.',
        access='Public MIT OCW PDF links without login.',
        limitations='Mostly free-response and diagram-based work rather than DAT multiple choice. The 7.014 and 7.016 courses are related but different offerings; question-level overlap with MIT 7.01SC was not audited.',
        verified='2026-12-23. Opened the 7.014 and 7.016 exam tables and actual 13-page 7.014 quiz PDF, including problem text and solution pages; 7.016 Exam 1 PDF opened.',
        url='https://ocw.mit.edu/courses/7-014-introductory-biology-spring-2005/pages/exams/',
        links=[{'label':'7.016 exams and solutions','url':'https://ocw.mit.edu/courses/7-016-introductory-biology-fall-2018/pages/exams/'}, {'label':'7.014 unit questions','url':'https://ocw.mit.edu/courses/7-014-introductory-biology-spring-2005/pages/unit-questions/'}],
        university=True,
        question_styles=['Conceptual application','Experimental interpretation','Free response']
    ),
    dict(
        id='practise-ground-biology-weekly-quizzes',
        name='The Practise Ground Biology Weekly Recall Quizzes', tier='A', level='2–3',
        section='Biology', creator='The Practise Ground independent education project',
        region='India', type='Large free foundational biology recall quiz collection',
        subjects=['Cell biology','Biomolecules','Enzymes','Genetics','Evolution','Ecology','Human physiology','Photosynthesis','DAT Biology'],
        formats=['interactive','exams'],
        contents='The public Biology index offers 52 Grade 11 and 52 Grade 12 weekly quizzes of 25 four-choice items each: 2,600 advertised question positions across biology classification, cell processes, macromolecules, metabolism, human systems, reproduction, genetics, microbes and ecology. Opened live enzyme, endocrine, molecular-technique and cumulative mixed pages with actual stems; exact cross-week uniqueness was not audited.',
        answers='Quiz pages publish an answer key with short explanations for all 25 items and provide on-page answer checking and score tracking.',
        alignment='Factual-recall bridge for DAT/cDAT Biology before more complex MCAT passages; wide DAT biology scope includes plant and organismal material.',
        access='Public and free without sign-up; weekly pages return HTTP 200.',
        limitations='Indian Grades 11–12 level, often simpler than college DAT or MCAT questions; four answer options rather than the DAT five. Index topic labels and live weekly page titles can differ, so use the live week page for the current topic. The 2,600 positions are publisher-reported, not deduplicated.',
        verified='2026-12-23. Opened the Biology and Grade 11/12 indexes, live Grade 11 enzyme quiz with all 25 keyed/explained stems, and fetched additional current weekly pages confirming distinct topic pages and actual questions.',
        url='https://www.thepractiseground.in/quiz/biology',
        links=[{'label':'Grade 11 biology weeks','url':'https://www.thepractiseground.in/quiz/biology/11'}, {'label':'Grade 12 biology weeks','url':'https://www.thepractiseground.in/quiz/biology/12'}, {'label':'Enzyme quiz sample','url':'https://www.thepractiseground.in/quiz/biology/11/26'}],
        question_styles=['Factual recall','Conceptual application']
    )
]
existing = {json.loads(line)['id'] for line in target.read_text().splitlines() if line.strip()}
with target.open('a') as file:
    for row in rows:
        if row['id'] not in existing:
            file.write(json.dumps(row, ensure_ascii=False)+'\n')
print('DAT foundational rows now', len(target.read_text().splitlines()))
