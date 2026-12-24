# Phase II intensive MCAT search

Checked 2026-12-23. Compared candidates with canonical MCAT entries (TAziz05, M-CATS, OpenReview, Premier, StudyStore); no duplication.

## Verified addition

- [TebScribe MCAT practice](https://tebscribe.com/mcat/) publishes a 38-file [manifest](https://tebscribe.com/mcat/data/manifest.json) totaling exactly 902 questions (C/P 234, CARS 198, B/B 236, P/S 234). Opened original [B/B](https://tebscribe.com/mcat/data/mcat-bb-1.json) and [C/P](https://tebscribe.com/mcat/data/mcat-cp-1.json) data: each contains 26 questions and four passages, with keyed answers, four distractors and prose explanations. The public site states no login, full-length timing, section mode, custom sets, local progress and offline use. Publisher explicitly says AI-assisted questions have not had expert content review, so this is Tier A supplemental practice, not Tier S or a predictive score. Browser scoring itself was not exercised.

## Conditional or rejected leads

- [FlashTrack Med MCAT](https://flashtrackmed.com/questions/mcat) claims 3,715 AI-authored questions and three 230-question timed exams. Three original sample questions per topic are visible with full explanations, but the remaining bank is in a JavaScript app; signed-out access to the full 3,715 and timing was not confirmed. Do not count the advertised volume.
- [IvyMed MCAT](https://ivymed.net/mcat-practice-questions) claims 1,021 items on 143 passages but states the full bank needs an account. A single original sample opened; full scope unverified.
- [Just Another Exam](https://www.justanotherexam.com/mcat) claims three free 230-question simulations; the exam route exposes an app shell in web research, without directly visible questions. Hold until a real exam session is sampled.
- [Proton Guru MCAT](https://www.proton.guru/mcat) describes a free full-length exam but the page does not link to that exam; the paid course advertises MCAT Ladder exams separately.
- [TestPrepPal biochemistry drill](https://testpreppal.com/mcat/tools/free-mcat-biochemistry-practice-questions) describes 25 free questions in four passages plus discretes, but sampled rendered text did not expose the question stems or working assessment flow. Small and unverified as practice.
- [WozPrep library](https://www.wozprep.org/mcat/practice) has actual public C/P and CARS passages with 6–7 questions each. Sampled C/P question was elementary recall and CARS passage was broad expository writing. Scope and depth uncertain; no Tier A addition yet.

## Distinct GitHub Pages and student-society pass

- [OpenMCAT](https://github.com/Zushah/OpenMCAT) is an original open-source app with bundled [B/B](https://github.com/Zushah/OpenMCAT/blob/main/src/data/bank/bb.json), [C/P](https://github.com/Zushah/OpenMCAT/blob/main/src/data/bank/cp.json) and P/S JSON banks. Directly fetched all three: exactly 100 questions and ten passages per section, 300 questions and 30 passages total. Sampled original application and quantitative stems, full distractors, keys and explanations. Deployed [GitHub Pages app](https://zushah.github.io/OpenMCAT/) returned HTTP 200. AI-assisted generation and no independent scoring-flow test keep it Tier A.
- Premedical society searches yielded many directories, paid Kaplan partnerships and general study plans, but no new original, public society question set in this pass. The existing University of Kentucky M-CATS library was already canonical.
- MKit was excluded because it is a companion tool for AAMC and UWorld content, not an independent question bank.
- [mbaffour/mcat-prep](https://github.com/mbaffour/mcat-prep) advertises a 100,000-item sharded bank. Its manifest reports 40 shards of 2,500 and the repository includes a programmatic `generateQuestionBank.mjs` with bulk template logic. A large nominal count alone does not establish 100,000 distinct, high-quality exam questions; held out pending a deduplication and representative-quality audit. The project is not counted.

## Third pass: full-length exam claims and passage practice

- [Pagine MCAT](https://www.pagineapp.com/mcat) advertises eight free 230-question full-length tests without login. The public exam engine loads [eight original JSON files](https://www.pagineapp.com/test-prep/data/mcat-1.json). I directly read all eight: 1,840 item slots, but only **877 distinct question stems** (less than half the advertised slots). Sample C/P and B/B questions were basic standalone recall/calculation, and the site itself acknowledges that most science items are standalone unlike the real exam. This is a poor MCAT simulation despite extensive timing controls; rejected from the high-value collection rather than counting eight exams or 1,840 unique questions.
- [ViralScopeHub MCAT](https://viralscopehub.com/exams/mcat/practice-tests/) advertises two original free full-lengths but acknowledges many standalone science questions. The question body is JavaScript-loaded and direct fetch was denied, so not counted.
- [Rounds MCAT](https://myrounds.app/features/mcat) now states its tutor-verified original section tests require a free account, full lengths 1–3 were removed from sale pending review, and today's free four are account-gated. No full question set could be sampled signed out; held.
- Rechecked [FlashTrack](https://flashtrackmed.com/try/mcat/exams), [IvyMed](https://ivymed.net/mcat-practice-questions) and [Just Another Exam](https://www.justanotherexam.com/mcat/exam/A): JavaScript or sign-in shell for the full sessions. Visible sample questions or publisher counts do not establish that the advertised banks are freely usable at claimed scope. Held, not counted.
- University premedical mock searches mainly returned official AAMC free exams, study guides or paid commercial partnerships, with no additional original public university mock verified.

## Fourth pass: prerequisite transfer practice

- [Brooklyn College G. Horowitz Organic I–II archive](https://userhome.brooklyn.cuny.edu/ghorowitz/index.htm) has twelve 2010–12 lecture exam PDFs, three 2017 lecture exams, five 2014–16 laboratory finals, and many chapter-ordered instructor problem sets. Opened the 6-page [2010 Midterm I](https://userhome.brooklyn.cuny.edu/ghorowitz/documents/fall10midterm1.pdf) and 8-page [2010 Final](https://userhome.brooklyn.cuny.edu/ghorowitz/documents/fall10final.pdf) and visually checked first-question and marked-key pages in scanned PDFs. Strong exact scope of at least 20 exams; question count unknown. Already retained in the concurrent undergraduate registry as Tier A; this MCAT pass added evidence on five lab finals and the 2017 exam set, with no duplicate entry. Not MCAT passage style.
- [Purdue old general chemistry testbank](https://chemed.chem.purdue.edu/genchem/testbank.html) advertises dozens of historical tests, but three sampled exam destinations returned HTTP 404; no inclusion.
- [UVM Chem 36 1999 exams](https://www.uvm.edu/~jgoldber/courses/chem36/NewFiles/OldExams.html) has four signed-out original exams and answer keys. Sampled a 3-page exam with quantitative thermodynamics, equilibrium and osmotic-pressure questions. It is useful but too small relative to stronger course archives for a new high-priority entry.
- MIT OpenCourseWare introductory biology exams were excluded under original instructions despite accessible keys.

- [University of Delaware Sametz CHE 321](https://www1.udel.edu/chem/sametz/321Fall09/321-09.html) adds a distinct Organic I archive: seven linked 2007–08 old exams, six 2009 exam-key versions, and two original problem packets with separate keys. Opened 4-page 2007 Exam 1 and 6-page Exam 2 scans and a 4-page practice packet; visually checked first and marked-answer pages of Exam 1. Retained A for MCAT C/P prerequisite transfer.

## Fifth pass: peer mock and experimental biology assessment

- Premedical society searches found external prep links, paid partnerships, campus mock-test events using bring-your-own commercial exam, and advice. None exposed an original full MCAT mock with signed-out question access.
- [Davidson Bio 304 Molecular Biology](https://bio.davidson.edu/courses/molbio/) indexes exams across eight cohorts from 1997 to 2010. Opened original [2005 Exam 1](https://bio.davidson.edu/molecular/Exams/2005/MolExam1_05.PDF) and [key](https://bio.davidson.edu/molecular/Exams/2005/MolExam1_key05.PDF), plus [Exam 2 key](https://bio.davidson.edu/courses/molbio/Exams/2005/MolExam2_Key_005.pdf). Verified real Northern-blot evidence interpretation, protein-gel molecular-weight graphing and experimental-control prompts with instructor answers. Some figure-bearing PDFs are explicitly access-restricted and several historic links are uneven; only verified public files support the Tier A entry. Exact full accessible-exam count remains unknown.
- [Maryland Kahn biochemistry prior exams](https://www.biochem.umd.edu/kahn/previous_exams/) surfaced in enzyme-kinetics searches but is already canonical and was not duplicated.
