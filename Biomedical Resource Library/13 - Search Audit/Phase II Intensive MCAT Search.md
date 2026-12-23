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
