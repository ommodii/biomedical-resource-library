# Phase II Exams Search

Checked 2026-12-22. New verified entries are in `Phase II Exams Registry.jsonl`.

## Search paths

- Platform search across GitHub Pages for MCAT, USMLE, PEBC and UKMLA quiz apps. Exam and student-made sites produced repeat leads, including Practice PEBC and MCAT Study, already covered by the existing library.
- Subject searches for free explained medical banks and UKMLA clinical practice uncovered `Phase II Exams Registry.jsonl` entries MockDocs, SimpleMed+, abeerlearns and Lucan. Opened MockDocs exam-block questions in biochemistry and physiology, SimpleMed's acute coronary syndrome stem with full option reasoning, and abeerlearns autonomic and facial weakness lesson questions.
- At Lucan, the crawler could not render the app, so the deployed browser payload was inspected. It includes individual clinical stems, five options, keys and explanations. This establishes real educational content and public access. A hands-on browser answer-and-feedback check remains worthwhile.
- A second pass searched student initiatives, official archives, Canadian pharmacy exam sources and Australian banks. Existing library already covers PEBC official samples, OpenExamPrep, Tenderpoints, RxMath Lab, RxBoardPrep, M-CATS and the UKMLA exam-board papers.

## Leads and exclusions

- [DrSAQ](https://drsaq.com/) describes a student-written basic and clinical short-answer bank with mock papers. The domain failed to resolve in direct verification, so content and access remain unverified.
- [DrillMed](https://www.drillmed.app/) advertises over 2,000 open medical questions, but direct access returned HTTP 403 and the crawler showed no body. Keep as an access-limited lead.
- [MCAT Mini](https://chiragmirani.github.io/mcat-mini/) claims mixed MCAT four-question tests and CARS passages. The landing page provides no depth count or directly inspectable items, so retained as an unverified lead.
- [Practice PEBC](https://practicepebc.github.io/) advertises over 850 pharmacist MCQs and OSCE cases, but the site says its current app is paid and the old free version is unsupported. Exclude from the main free library.
- [AMC official MCQ preparation app](https://www.amc.org.au/mcq-preparation-app/) is free only for candidates with an AMC MCQ Authorisation. This is conditional access and was not entered into the public main collection.
- [MCAT OpenReview](https://www.brainbrewai.com/mcat) describes a free physician-edited bank. Its hosted app yielded no question text in the crawler, so await interactive verification.
- [The M-CATS](https://themcats.org/) and [WebPath](https://webpath.med.utah.edu/EXAM/EXAMIDX.html) were rediscovered in the second pass and kept as existing canonical entries.

## Second pass and functional check

- Rechecked Lucan in a headless Brave browser on 2026-12-22. Entered a one-question timed exam, selected an answer, opened the review screen, submitted, and inspected the full explanation with alternatives. The bank works in the public browser. The sampled feedback included abbreviated source labels. Kept Tier A pending broader quality review.
- Searched GitHub Pages, GitHub repositories, MCAT Bio/Biochem practice banks and independent course sites. The GitHub Pages results were mostly duplicates or thin mini-quizzes.
- [Premier MCAT Prep question bank](https://premierexamprep.com/mcat/question-bank) exposes four complete public sample questions, including Biology/Biochemistry answer analysis. Its provider lists 3,889 free questions after registration, with 1,295 Biology/Biochemistry items and 339 passages overall. The full bank and diagnostic require a free account, which was not created. Retained Tier A with the verification limit stated.
- [StudyStore MCAT topic drills](https://www.studystore.co/practice/) adds 797 public questions across 91 pages. The enzyme-inhibition set has eight actual items with worked quantitative reasoning. Added Tier A.
- A further COMLEX/PEBC/USMLE/UKMLA search returned mostly existing resources, paid banks, and small free samples. Specific repeats included Bone Wizardry, Tenderpoints, MockDocs, FlashTrack Med, and official exam samples. [Medlearnity QLearn](https://www.medlearnity.com/qlearn-comlex/) has 42 public items but is a smaller supplement than the retained COMLEX collections. [MedStudForty](https://www.medstudforty.com/) still failed direct DNS resolution in this environment. [DrillMD](https://drillmd.com/usmle-step-1) required account access to test the full bank.

## Third pass through student communities and small hosts

- Queried public pharmacy and osteopathic student discussions for creators announcing free question banks, then followed links to the live resources. The COMLEX lead led back to Tenderpoints, which has a canonical entry. The NAPLEX calculation lead led back to RxMath Lab, also already canonical. GitHub Pages searches yielded mainly study plans and thin mini quizzes.
- [RxReady PEBC](https://getrxready.ca/) was found through a [PharmacyCanada discussion](https://www.reddit.com/r/PharmacyCanada/comments/1xugnab/we_built_a_way_to_practise_pebc_osce_stations_out/). In a public browser test the free diagnostic opened at question 1 of 5, despite site text elsewhere describing question 1 of 40. Its larger bank and OSCE station collection are paid or require registration. This small public set did not meet main-library depth.
- [StudyRadar](https://studyradar.ai/) advertises up to 100 free samples for each exam, but the linked OSCE app redirected to sign-in in a live browser. The public homepage displays plan prices. Access to the samples remains unverified.
- A [PEBC Practice GitHub Pages site](https://practicepebc.github.io/) surfaced again. Its currently supported app is paid, so it remains excluded.
- Fourth pass searched MCAT and medical student discussions for author-created banks and GitHub Pages MCAT/COMLEX/NAPLEX/PEBC apps. Results were repeats, generic resource recommendations, ordinary video courses, and small gated demos. No new main-library row met the verification and sustained-use criteria in this pass.
