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
