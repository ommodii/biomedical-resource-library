# Phase II foundations search

Checked 2026-12-22. Five new substantial resources are recorded in `Phase II Foundations Registry.jsonl`. The existing 90-row canonical registry was checked for duplicate names and URLs before adding them.

## Search paths and outcomes

- Course-code search for CMU 03-231 found a 2005 problem-set index, topic quiz index, and old exam keys. Representative Problem Set 2 and Exam 1 key opened. Later problem-set links on the old page appear blank, so the resource is marked partially accessible. [Course problems](https://www.andrew.cmu.edu/course/03-231/psetF05/pset.htm)
- India platform search followed NPTEL from its Biochemistry I precedent into IISER Pune Human Physiology and IIT Kharagpur Immunology. Physiology lists 60 MP4 downloads, and representative hemodynamics and renal lessons opened. Immunology lists 60 lessons and assignment PDFs, with antigen presentation and autoimmunity lessons opened. The immunology downloads page did not list MP4 files. [Physiology](https://nptel.ac.in/courses/102106340) · [Immunology](https://nptel.ac.in/courses/102105083)
- Japanese course discovery found Nagoya Biochemistry I. The official current `ocw.nagoya-u.jp` page loaded along with an enzyme slide PDF and homework answer PDF. An older Nagoya OCW subdomain had a certificate mismatch, so the current page is canonical. [Course](https://ocw.nagoya-u.jp/en/courses/0689-Biochemistry-I-2018/)
- University archive search found Davidson Immunology, with 2000, 2003, and 2006 exams plus keys. A 2006 blank paper and separate explanatory key were opened. [Exam index](https://bio.davidson.edu/Courses/Immunology/ImmWebresources.html)
- A University of Michigan oral-health immunology module offered nine lecture links and old exam files, but sampled lectures did not load through the browser research tool. Keep as a pending lead. [Module](https://websites.umich.edu/~bmsteach/lopatin/Immunology/Immunology.html)

## Remaining leads

- Check the CMU interactive quiz function in a regular browser and identify which legacy question pages still operate.
- Check NPTEL Immunology assignments for answer keys and whether official downloads expose usable video files.
- Search adjacent Nagoya OCW biology modules for full problem sets and lecture archives.
- Verify the University of Michigan immunology PDFs in a browser.
- Seek student-run physiology and immunology repositories through university society links and GitHub Pages.


## Distinct student and GitHub Pages pass

- A search of deployed student-built medical revision apps and GitHub repositories found **MedSchoolAtlas**, an original medical-student Markdown collection. I inspected the actual subject folders and representative metabolism and physiology notes. The linked deployment currently redirects to a lander, so the repository is the usable route. [Source](https://github.com/bjamturley/MedSchoolAtlas)
- **Physio MCQ** has a working GitHub Pages front end and a large transparent source-data file. The data contains 8,965 records, with 1,000 physiology, 800 pathology, 1,605 anatomy, and 778 neurology entries. A deterministic check found 8,894 unique question texts. Sampling shows keyed answers and brief explanations. [App](https://neetikacodes.github.io/physio-mcq/) · [Data](https://github.com/neetikacodes/physio-mcq/blob/main/data.js)
- The [1K Anatomy Questions](https://genolith.github.io/anatomy/index.html) GitHub Pages app links to files described as coming from a student portal and KGMU PDFs. I left it pending because its source permissions and in-app questions need closer review.
- The [OST 520 exam question repository](https://github.com/ChungChung-O-O/ost520-question-bank) appears to incorporate faculty exam questions. I left it out pending provenance confirmation.
- [MCQMED.LK](https://kavididesilva.github.io/mcqmed/index.html) advertises thousands of items, but the sampled site pushes login/subscription. I left it out pending evidence of sustained free use.
- The [Ciel Study biochemistry page](https://ammysterious.github.io/ciel_study/pyt-biochemistry.html) links much of its practice to Telegram and may rely on prior exam items. It remains unverified.

The two added resources are in the same Phase II registry. Further obscure-platform searches produced mainly elementary apps, commercial previews and duplicative site shells.


## International courses and recordings

- IIT Madras [NPTEL Biochemistry](https://nptel.ac.in/courses/102106087) provides 34 lessons over twelve weeks. Its [official downloads tab](https://nptel.ac.in/courses/102106087/downloads) lists individual MP4s through central metabolic pathways. Direct HEAD requests for the glycolysis and oxidative phosphorylation links returned HTTP 200 with `video/mp4`.
- India's [IGNOU past-paper catalog](https://www.ignou.ac.in/studentService/download/questionPapers/June2025) provides course-code access to BSc Biochemistry examination material. BBCCT-109 papers from [2022](https://webservices.ignou.ac.in/pre-question/Question%20Paper%20June%202022/CBCS/BAG-BCOMG-BSCG/BBCCT-109.pdf) and [2023](https://webservices.ignou.ac.in/Pre-Question/Question%20Paper%20December%202023/CBCS/BAG-BCOMG-BSCG/BBCCT-109.pdf) opened, as did the [2026 metabolism assignment](https://www.ignou.ac.in/viewFile/sos/assignments/BBCCT-109-English-2026.pdf). Keys were not located.
- [UNAM Spanish biochemistry material](https://biosensor.facmed.unam.mx/proteinas/recursos_locales.html) spans enzyme kinetics and metabolism, but sampled learning pages launch old frames. Keep as a promising access-limited lead until live usability is checked.
- [Nagoya Biochemistry 2](https://ocw.nagoya-u.jp/en/courses/0421-Biochemistry-2-2013/) has a detailed metabolism syllabus, but the sampled page lacks openly posted course materials.
- [King's College London metabolism e-lectures](https://ehealth.kcl.ac.uk/tel/metabolism-kaltura/01-index.html) list five lessons. The number and access path did not justify inclusion as a large study collection.

Phase II Foundations Registry now has nine new resources. It is stable for canonical merge.
