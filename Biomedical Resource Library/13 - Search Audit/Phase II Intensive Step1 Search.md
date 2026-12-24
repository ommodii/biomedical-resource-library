# Phase II Intensive Step 1 and COMLEX Search

Checked 2026-12-23. New rows are in `Phase II Intensive Step1 Registry.jsonl`; all URLs and names were checked against the canonical registry.

## Verified additions

- [QLearn Step 1](https://www.medlearnity.com/qlearn-step-1/) gives exactly 48 public vignettes in 16 domains, three per domain. I read full biochemistry/genetics questions and four overview questions, including answer keys, distractor explanations and references. The four overview examples duplicate domain items. The separate app redirects to login and its larger catalogue is not included in the count.
- [Dr Ray Makar Step 1 archive](https://medical-usmle.com/category/usmle-step-1/) shows six category pages. The first lists ten question articles with labelled volumes totaling **98 questions**; this is a verified index sum for the first page only. I opened the full eight-item [reproductive pharmacology article](https://medical-usmle.com/reproductive-prostate-drugs-usmle-questions/) and inspected question stems, answers and distractor notes. The author says he writes the material; no evidence of confidential exam copying was seen. The similarly attributed qbankusmle.com must be compared before counting separately.

## Rejected or conditional leads

- [NBOME COMLEX practice resources](https://www.nbome.org/assessments/comlex-usa/practice-resources/) officially advertises a 40-question Level 1 simulator with rationales. The publisher page and redirected Pearson Vue shell open signed out, but individual questions were not inspected; eligibility remains conditional.
- [MedStudForty](https://www.medstudforty.com/) advertises hundreds of free Step/Level 1 questions, but the host did not resolve in direct access and web open failed. Do not count the advertised size.
- [MedBrane](https://medbrane.com/) describes a broad free app, but actual questions were not reachable from the landing page in this pass.
- [PracticeQuiz COMLEX](https://practicequiz.com/comlex-osteopathic-physician-exam-prep) lists 30 free review items; breadth is modest and actual items need inspection before inclusion.
- OMM GOAT, Bone Wizardry, MockDocs, Cohort, USMLE official samples and Tenderpoints are already represented in the canonical library.

## Second pass: international preclinical bank

- [FMU Past Papers Quiz](https://fmu-quiz.netlify.app/) is a large student-built first-year MBBS app. The live home exposes sample anatomy, physiology and biochemistry stems and explanations. Its public `questions.js?v=20261123` holds 2,933 main-bank rows plus 180 practice-bank rows, or **3,112 distinct normalized question texts** after one duplicate. Every row has an explanation. The app's [About page](https://fmu-quiz.netlify.app/about) says questions were built from old paper topics and patterns rather than reproduced verbatim. However, source metadata names batch send-up/professional exam PDFs and textbook chapters, and displayed counts on the site conflict. Conditional until the inclusion decision considers original-question provenance; do not present the underlying FMU papers as officially released.
- [Ottawa Question Bank](https://www.theottawaquestionbank.ca/about) claims 4,200-plus MCQs, 60 CDMQs, and student-led peer review; its own page says the bank is purchased. No countable free questions inspected.
- [Passmed UK Years 1–3](https://www.passmed.uk/exam/ms-1-3) advertises 4,872 questions but lists a paid subscription; excluded from free-access counts.
- [MCQMED Sri Lanka](https://mcqmed.lk/) explicitly says it uses recalled Final MBBS and ERPM exam questions; excluded for provenance and outside this pass's preclinical scope.
- [Medical Educator UK](https://medicaleducator.co.uk/question-bank/) markets a free broad bank, but sampled clinical chemistry and immunology categories chiefly surface sparse article/OSCE listings and generic descriptions. No substantial measured preclinical question volume established; reject for now.
- **FMU provenance decision:** The About page describes topic-based reconstruction, but the live quiz lists batches as “PDF questions” with “merged matches,” and JSON `source` fields name batch send-up and professional exam PDFs. No official authorization for reproducing those papers was found. Exact sample-stem searches found no external match, which does not establish originality. Keep the 3,112-unique-question app in the lead ledger only; do not promote to canonical practice until the provenance conflict is resolved.

- [QLearn COMLEX/OMM](https://www.medlearnity.com/qlearn-comlex/) provides exactly 42 public vignettes across 14 domains, separate content from its 48-item Step 1 set. I opened the three-question [viscerosomatics section](https://www.medlearnity.com/qlearn-comlex/viscerosomatics-autonomics/) and verified full stems, choices, correct answers and distractor explanations. Four overview examples repeat domain questions and are not added to 42. Added one distinct A row.
- [ChoiceHub medical-school foundations](https://www.choicehub.co/practice?stage=foundations&track=medschool) lists 67 foundations and 26 mechanisms-of-disease items with public five-choice stems, 5/10/20-question set controls, and a timer. Sampled both stage pages and a distinct biomedical-science track (only 13 items), while the large clinical-rotation set is outside this phase. Student authorship is claimed. Answer feedback needs a live UI test; keep conditional until scored/review behavior and item distinctness are confirmed.
- [DrSAQ](https://drsaqdotcom.wordpress.com/) advertises free student-written SAQs and mock papers, but sampled preclinical and mock pages both display “coming soon” and no questions. Excluded.

- **ChoiceHub retained with qualification:** Public Foundations and Mechanisms stage counts are 67 and 26, and separate question pages expose actual original five-choice items with student contributor names. It meets the question-content requirement despite the untested answer reveal; record 93 relevant preclinical items and no verified rationale count. The larger clinical tracks are deliberately excluded.

## Fourth pass: original university papers

- [University of Calicut Medical Microbiology](https://scholar.uoc.ac.in/items/4c7ed944-62a0-4f45-a10a-7c8c62ff53a2/full): official open DSpace item with original 6-page and 8-page scans of years 2/4 BSc Medical Microbiology papers dated 2019–2021. Visually read sampled first/interior pages with institutional library stamps. No keys; counted Tier B due modest volume and some specialized year-4 content. Question count unverified; 14 pages verified.
- [AIIMS Kalyani NDLI MBBS papers](https://www.ndl.iitkgp.ac.in/he_document/aiims_kalyani/aiimskalyanilibrary/IN__A_I_I_o_M_S_K__1_M_P__3_4) lists official first- through fourth-year subject papers and labels them open. Individual biochemistry records show 2-page PDF metadata, but the embedded PDF.js viewer did not expose paper text or a verifiable direct file in sampled access. Keep conditional; do not count listing alone.
- [Kerala University of Health Sciences model papers](https://kuhs.ac.in/kuhs_new/index.php?catid=2&id=3026&view=article) appeared in search but the original host timed out from direct access; no paper inspected.

## Fifth pass: original Step 1 practice

- [Argonaut free Step 1](https://argonautusmle.com/free-usmle-step-1-questions) reports 98 public questions across 18 organ systems, 58 of them past daily challenges, and states questions are original and clinician approved. I opened a [full biochemistry vignette](https://argonautusmle.com/practice-questions/step-1/aq-1055-fat-soluble-vitamins) with choices, answer, option-by-option rationale and educational objective. Its [free test](https://argonautusmle.com/free-usmle-step-1-practice-test) offers 5/10/20 mixed or subject blocks and tutor/timed controls. The 1,090-question paid bank is excluded. Retained A.
- [khanmdhere Step 1](https://www.khanmdhere.com/) advertises 74 original questions, but full question access requires creating a free account. A preview area is visible, yet sustained access and item interiors were not confirmed; conditional.
- [MedLib](https://medlib.top/) advertises free textbooks and 1,000+ USMLE questions; possible third-party copies and question provenance were not resolved, so excluded.
- [Ciel Study FMGE microbiology](https://ammysterious.github.io/ciel_study/pyt-microbiology.html) relies on past-question topics and Telegram; no verified substantial original open bank was established.
