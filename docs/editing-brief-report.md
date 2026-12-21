# Editing brief: report of changes and checks

All the work is on the branch `claude/mskprod-revision-website-qgstjo`. Nothing has been published: the site deploys only from `main`, and no change was made there. Publication is left to you.

This report does not claim the site is now completely accurate. It records what was changed, what was checked and how, the sources behind decisions that affect student answers, and what is still open.

## 1. Summary

| Area | Result |
| --- | --- |
| Appendix A | All 30 Fix pages corrected and all 54 Clarify pages resolved. Repeated errors were followed into quizzes, flashcards, key terms, model answers, mark schemes, stretch tasks, practice papers and worksheets. |
| Marking | The shared marker in `static/js/quiz.js` was rewritten, with a Python twin in `mskbuild/marker.py`. The build now proves every mark scheme, reading each question exactly as the page prints it. |
| Appendix B | All 177 priority questions now pass: the model answer earns full marks, and copying the question, a blank answer and "I don't know" earn nothing. Before the repair, 176 of the 177 reviewer flags reproduced. |
| Whole bank | All 2,427 written items pass in both markers (925 topic, 626 paper, 876 stretch). All 1,551 topic and paper items also pass inside the built pages in a browser, with 18,612 answers marked. |
| Structure | 796 pages before and after, with the same URLs, navigation, section order, question IDs and item counts. Saved progress keys (`data-exam-id`, `data-quiz-id`, paper slugs) are unchanged. |

## 2. Change log

| Commit | Change | Files |
| --- | --- | --- |
| `d7c77c9` | Repaired the written answer marker and its mark schemes; extended answers labelled as provisional, with self marking | 128 |
| `0aea753` | Fix pages: clock speed, safeguarding, file writes, encoding, frame rates, constants, images, addressing | 42 |
| `832d560` | Remaining Fix pages: iMedia, A Level, Data Analytics, Python, AI | 13 |
| `63524a6` | Clarify pages: KS3, J277, AQA, Pearson, iMedia | 32 |
| `307d962` | Clarify pages: A Level, Data Analytics, Python, AI, plus one new diagram | 22 |
| `b4940e6` | Tightened loose mark points in the Appendix B questions | 18 |
| `8ab5d12` | Build marking made identical to page marking; five paper parts repaired; `tools/check_pages.mjs` added | 7 |

The base for every comparison below is commit `1023f5e`, the last commit before this work.

## 3. Appendix A: the 84 pages

Every row was checked on the rebuilt page against the base build. The visible text differs in each, as described.

| # | Action | Page | What changed |
| --- | --- | --- | --- |
| 1 | Clarify | KS3 Introduction to Python | Underscore allowed at the start, letters advised; `score`, `_score`, `2score` compared; reassignment traced before casting |
| 2 | Clarify | KS3 Programming in Scratch | Sequence within one script; two sprites on one green flag, with a prediction task |
| 3 | Fix | KS3 Understanding computers | 3 GHz means three billion ticks a second; a tick is not a whole cycle; explanation, mark points and model answer changed |
| 4 | Clarify | KS3 Vector graphics | File size also depends on colour depth and compression; bitmap and vector logos enlarged together |
| 5 | Fix | KS3 Digital literacy | Screenshots only for ordinary abusive text when safe; never copy, save or forward a sexual image of anyone under 18; tell a trusted adult, report (Report Remove); find the report button |
| 6 | Clarify | KS3 Networks and cyber security | People and software can both be weak points; one page request traced through the router and DNS |
| 7 | Fix | KS3 Spreadsheets | Without `=` an entry is stored as a value (number, date or text); 42, A1 and =A1 compared; B2 before $B$2 |
| 8 | Clarify | KS3 Web development | `img` and `br` called void elements; a tiny editable page contrasts them with paired `p` tags |
| 9 | Fix | KS3 3D modelling and animation | 60 fps is a common target, not a rule: about 16.7 ms per frame, other games 30 or 120; two animations compared; mark points changed |
| 10 | Clarify | KS3 App development | Unsourced failure claim removed; "easy to use" turned into a testable requirement |
| 11 | Fix | KS3 Data representation | No 16 bit minimum: A is one byte in `UTF-8`, é (U+00E9) two; file size formulas labelled as raw data |
| 12 | Clarify | KS3 Digital literacy and the law | DPA 2018 works with the UK GDPR; one scenario per law; copyright exceptions |
| 13 | Fix | KS3 Python programming | All four file writes end with an escaped newline; parameter and argument corrected; dictionary persistence made an extension |
| 14 | Fix | J277 Additional programming techniques | Three file writes repaired; file contents shown after write, append and read; OCR reference language labelled |
| 15 | Fix | J277 CPU performance | A tick is not a fixed amount of work; same CPU compared at two speeds; GHz alone cannot rank designs |
| 16 | Clarify | J277 Compression | Lossy video is the usual choice, not the only one; lossless editing master contrasted |
| 17 | Clarify | J277 Data types and casting | Leading zero phone example; identifiers usually suit strings; arithmetic is a guide, not a rule |
| 18 | Clarify | J277 Embedded systems | Firmware can be updated, often in flash; washing machine against laptop |
| 19 | Clarify | J277 Ethical, legal, cultural, environmental | UK GDPR with DPA 2018; match the command word; blanket grade ceiling removed |
| 20 | Clarify | J277 Primary storage | Factory ROM against rewritable flash firmware; RAM against firmware after power off |
| 21 | Fix | J277 Programming fundamentals | Python capitals are a convention, `VAT_RATE` can be rebound; OCR `const` cannot |
| 22 | Fix | J277 Character encoding | Seven bit ASCII against OCR's eight bit exam convention; no Unicode minimum; 01000001 is A in both |
| 23 | Fix | J277 Storing images | Lossless compression keeps every pixel; formula labelled as uncompressed pixel data without metadata |
| 24 | Clarify | J277 Storing sound | Doubling duration doubles raw size at fixed settings; precision is not always audibly better |
| 25 | Clarify | J277 Systems software | One print request traced through the OS and driver |
| 26 | Fix | J277 Units of data | 500 × 8 = 4,000 bits = 500 bytes; 1,000 default with 1,024 accepted (1.2.3); seven bit packing only when stated |
| 27 | Fix | J277 Protocols and layers | MAC can be randomised and is used on one link; IP static or dynamic, used for routing; one hop shown |
| 28 | Fix | AQA Character encoding | `UTF-8` variable length; ASCII characters one byte; the difference of 32 limited to English letters |
| 29 | Clarify | AQA Computer networks | WAN defined by geography; often uses providers' links; two campuses compared |
| 30 | Clarify | AQA Cyber security | Unsourced statistic removed; delayed updates against backups |
| 31 | Clarify | AQA Data structures and file handling | Row first stated as this example's convention; labelled seating grid |
| 32 | Clarify | AQA Ethical, legal and environmental | UK GDPR with DPA 2018; law against ethics in a school app |
| 33 | Clarify | AQA Hardware, software and the OS | Hardware usually reached through the OS and drivers; printing traced |
| 34 | Clarify | AQA Programming fundamentals | AQA pseudo-code `CONSTANT`; Python capitals not enforced |
| 35 | Clarify | AQA Representing images | Formula labelled raw pixel payload; same pixels, two file sizes |
| 36 | Fix | AQA Systems architecture | One stage per pulse rule removed; 3 GHz pulse count kept |
| 37 | Clarify | Pearson Decomposition and abstraction | Lossless against lossy compression; abstraction kept separate |
| 38 | Fix | Pearson Hardware and the processor | A pulse need not complete a stage; GHz counts ticks; comparison under stated conditions |
| 39 | Clarify | Pearson Legislation and privacy | UK GDPR with DPA 2018; lawful basis against ethical judgement |
| 40 | Clarify | Pearson Lists, strings and files | Strings immutable; `upper()` result only stored by reassignment; row first as a convention |
| 41 | Fix | Pearson Networks and network security | Randomised MAC, static or dynamic IP; local and routed deliveries |
| 42 | Fix | Pearson Representing text, images and sound | No "Unicode always bigger"; A and é in `UTF-8`; image and sound kept separate |
| 43 | Clarify | Pearson Software and programming languages | OS mediated hardware access; one application, different printers |
| 44 | Clarify | iMedia Job roles in media | Roles grouped by main responsibility; some span stages |
| 45 | Clarify | iMedia Client requirements and the brief | Informal brief can still leave a written record; email exercise |
| 46 | Clarify | iMedia Research methods and sources | Primary data can be commissioned; pupil survey against published figures |
| 47 | Fix | iMedia Legislation and permissions | Employer owns employees' work made in employment unless agreed otherwise; exceptions; licence terms; releases against data protection |
| 48 | Fix | iMedia Work planning and workflow | Adjacent bars show timing only; a dependency needs a link; filming and editing example |
| 49 | Clarify | iMedia Distribution platforms | Print settings as the supplier's requirements; cost of one more copy, printed against streamed |
| 50 | Fix | iMedia File formats and properties | 72 to 144 ppi target removed; pixel dimensions for the display slot (2× example); ppi at final print size |
| 51 | Clarify | iMedia Creating digital graphics | ppi for the image, dpi for the printer; print size chosen first |
| 52 | Clarify | iMedia Interactive digital media | 16 px as a starting point; zoom, focus and contrast tests |
| 53 | Clarify | iMedia Creating and testing interactive media | Relative paths for own files; full web addresses still work; copied project test |
| 54 | Clarify | H446 Algorithms and complexity | Big O as an asymptotic upper bound for a stated case; linear search best and worst; A star kept apart |
| 55 | Fix | H446 Data types and Boolean algebra | No Unicode 16 bit minimum; code point against encoding; OCR mantissa convention labelled |
| 56 | Clarify | H446 Input, output and storage | Simple LCD model; local dimming; independently lit OLED |
| 57 | Clarify | H446 Legal, moral and ethical issues | UK GDPR with DPA 2018; legal duty kept apart from ethical judgement |
| 58 | Clarify | H446 Networks and web technologies | IP addresses against TCP sequence numbers; which layer restores order; mark scheme convention noted |
| 59 | Clarify | H446 Structure and function of the processor | CIR as extra detail in the A Level model; when the MDR is free |
| 60 | Fix | H446 NEA programming project | Analysis 10, design 15, development 25 (15 + 10 testing), evaluation 20 (5 + 15); 70 total, 20% |
| 61 | Clarify | H446 Types of processor | Cycle counts marked as a simplified model; worked total time comparison |
| 62 | Clarify | Data: data across platforms | Removing direct identifiers may not anonymise; linking two tables |
| 63 | Fix | Data: legal considerations | Seven lawful bases including recognised legitimate interests; copyright and database right separated; scraping claim removed |
| 64 | Clarify | Data: big data infrastructure | Throughput usually below capacity; 94% failure framed as restart cost |
| 65 | Clarify | Data: machine learning and AI | Accuracy and recall both calculated for the 100 transactions |
| 66 | Fix | Data: legal and ethical issues | Old prohibition replaced by the 2025 safeguards: information, representations, human intervention, challenge |
| 67 | Clarify | Data: spreadsheet modelling coursework guide | F202 mandatory for both routes; H119 optional NEA units; about 15 assignment hours within 75 GLH |
| 68 | Clarify | Python Big O and complexity | Case stated; best and worst case of one search |
| 69 | Fix | Python Compression, encryption, hashing | One byte baseline stated for the Huffman comparison; encodings vary |
| 70 | Clarify | Python Linked lists and hash tables | Hashability as the rule; tuple holding a list cannot be a key; new collision diagram |
| 71 | Fix | Python Networks and the web | Simulation labelled simplified; IP addresses, TCP sequences bytes |
| 72 | Clarify | Python Classes and objects | `__init__` as the initialiser; `__new__` shown at advanced level |
| 73 | Clarify | Python Sorting algorithms | Early exit behind the O(n) best case; pass counts against a fixed pass version |
| 74 | Clarify | Python Testing and TDD | Statement and branch coverage; a loop shows why paths run out |
| 75 | Fix | Python Programming project | Universal five stage claim removed; OCR's four sections shown |
| 76 | Clarify | Python Trees and graphs | Duplicate policy stated; one search traced |
| 77 | Clarify | AI Activation functions | Two straight line layers collapse; some output layers linear |
| 78 | Clarify | AI Classification and clustering | Basic logistic regression boundary in its feature space; labelled against unlabelled |
| 79 | Clarify | AI Gradient descent | Zeros fine for linear regression; symmetry breaking; one downhill step |
| 80 | Fix | AI How LLMs are built | Decoder only transformer presented as the common design studied here |
| 81 | Clarify | AI How machines learn | Training and inference costs depend on scale |
| 82 | Clarify | AI Neural network layers | Dense example contrasted with a locally connected layer |
| 83 | Clarify | AI Tokens and embeddings | Characters, bytes or larger pieces; two segmentations of one word |
| 84 | Fix | AI What is AI | "In supervised learning, examples come with target answers"; unlabelled grouping contrasted |

### The brief's named corrections, checked on the built pages

| Item | Check |
| --- | --- |
| Seven file writes (two KS3 Year 9 examples, J277 Additional programming techniques) | Code copied from the rendered pages and run with CPython: every record lands on its own line |
| Parameter and argument flashcards | `def greet(name)`: name is the parameter; `greet("Sam")`: "Sam" is the argument |
| Units of Data quiz Q10 | Keeps 1,750 bytes because the question now states 2,000 tightly packed seven bit codes |
| J277 Paper 1 B Q2(f), C Q1(b)(ii), D Q9(a) | 1,000 expected, 1,024 accepted, both shown in the mark schemes |
| J277 Paper 1 C Q6(b) | `UTF-8` 100 bytes, `UTF-16` 200 bytes, no byte order mark |
| KS3 papers A Q10 and B Q11, AQA Paper 2 Q02.3 | No claim that Unicode always takes more space |
| Year 9 binary working (KS3 Data representation Q1) | "8 fits into 11 leaving 3, write 1. 4 does not fit into 3, write 0"; answer 10111011 |
| CPU Performance flashcard 1, written Q1, Paper 1 B Q1(e) | Clock speed counts ticks; instructions can take several ticks and overlap |

## 4. The marking repair

The marker reads an answer as words, numbers and operators:

* negation, numbers, units, operators and order keep their meaning
* "notes" no longer matches "not", and word membership uses a Set, so inherited property names cannot count
* a phrasing must appear close together in one sentence
* points that ask for different examples need different examples
* structured checks cover number and unit pairs, formulae and ordered lists (`pair:`, `all:`, `seq:`)
* questions that ask for words from a brief may quote it, but pasting the brief earns nothing

Extended answers of 4 marks or more, and those with extended command words, show "Provisional mark" with the mark scheme and a self marking control. No answer is sent anywhere: marking runs in the browser.

The brief's regression tests are in `tools/check_marking.mjs` and pass:

| Question | Answer | Marks |
| --- | --- | --- |
| J277 Units of Data Q4 | A nibble has 8 bits and a byte has 4 bits. | 0 of 2 (the correct pair earns 2) |
| J277 CPU Architecture Q1 | The ALU never performs arithmetic or logic. | 0 of 2 |
| J277 Searching and Sorting Q2 | [8, 4, 6, 2] | 0 of 4 (each pass checked in order) |
| F200 Paper A Q2 | I do not know | 0 of 2 (one valid example earns at most 1) |
| F201 Paper B Q6 | I do not know | 0 of 6 (three distinct sources required) |
| F201 Paper D Q8(c) | The model answer for PUE = 1.0, and four paraphrases | 1 of 1 each |

Two further faults were found while testing the built pages, and fixed in `8ab5d12`:

* The page read the question with `textContent`, which ran list items together ("boardexplaining"), so copying R093 Paper D 13(a) earned 1 mark on the page. The page now keeps a space between blocks, and the build reads each question the same way.
* The page includes the scenario an earlier part introduced; the build check did not. Checking with it found five parts where a correct answer could not earn its mark on the live page: R093 Papers D, E and F 11(a) parts (answers must quote the brief, so these now allow quoting, as Papers A and C already did) and H046 Paper 2 A 3(c) (its mark points now match the step described, not the context).

## 5. Appendix B: before and after

| Measure | Before (base marker) | After |
| --- | --- | --- |
| Model answer below full marks (M) | 117 of 117 flagged | 0 |
| Copied question earned full marks (C) | 49 of 49 flagged | 0 |
| "I don't know" earned marks (N) | 14 of 15 flagged | 0 |
| Appendix B questions fully passing | 1 of 177 | 177 of 177 |
| Whole bank items with any of these faults | 195 of 2,427 | 0 of 2,427 |

One reviewer flag did not reproduce on the base build: Python special methods, dataclasses and typing Q4 (N), which already passed there and still passes.

Wrong answer robustness, measured by marking each question with 40 model answers from unrelated questions:

* Appendix B questions where unrelated answers averaged 10% or more of the marks: 26 after the repair, 12 after tightening the mark points.
* Average share of marks earned by an unrelated answer: 4.8% for Appendix B, 6.3% for the whole bank.
* 50 realistic right and wrong answers written for the changed questions all scored within their expected ranges.

## 6. Tests run

| Command | Result |
| --- | --- |
| `python3 build.py` | 794 pages built; every mark scheme, paper and stretch task proved |
| `node tools/check_marking.mjs` | 2,427 questions; models full; copy, blank and "I don't know" 0; 37 set answers exact; both markers agree on 87,223 answers |
| `node tools/check_pages.mjs` (new; needs Playwright) | 1,551 questions on 287 pages, 18,612 answers marked in the browser; every mark saved under its own ID |
| `node tools/check_stretch.mjs` | 146 lessons, 258 typed answers; Code Word 34,186 guesses agree |
| `node tools/check_levelup.mjs` | 124 challenges, 0 problems |
| `node tools/check_ct.mjs` | 45 levels, 0 problems |
| `python3 tools/check_python_examples.py` | 560 blocks: 546 clean, 14 fail on purpose, 14 compile only, 0 problems |
| Structure comparison with the base build | 796 pages both; no page or file added or removed; IDs, counts, navigation, header and footer identical |
| Browser sweep of the 396 pages whose content changed, at 390 px and 1280 px | 792 loads, no script errors, no sideways scrolling; 213 quizzes answered and saved; 213 flashcard decks flip by click and keyboard |

Of the 396 changed pages, 184 carry the content edits, 147 only gained the provisional label, and 65 changed only in hidden answer matching data (57 stretch lessons, 8 topic or paper pages): their visible text is identical.

### Totals reconciled with the brief

| Item | Brief | Base | Now |
| --- | --- | --- | --- |
| Quiz questions | 2,140 | 2,140 | 2,140 |
| Flashcards shown | 1,649 | 1,649 | 1,649 |
| Structured items (tick box, grid, blanks) | 709 | 709 | 709 |
| Python and SQL solutions | 61 | 61 | 61 |
| Written topic and paper items | 1,551 | 1,551 | 1,551 |

The build proves each structured item's answer key and runs each of the 61 solutions: the solution must score full marks, and the starter code and listed wrong answers must not.

## 7. Sources for decisions that affect answers

| Decision | Source and section |
| --- | --- |
| 1,000 bytes default, 1,024 accepted | OCR J277 specification 1.2.3 Units |
| ASCII 7 bit codes, 8 bit exam representation; Unicode | OCR J277 1.2.4 Data storage (characters); AQA 8525 3.3.5 Character encoding; The Unicode Standard (`UTF-8` uses 1 to 4 bytes) |
| Raw image and sound size | OCR J277 1.2.4; AQA 8525 3.3.6 and 3.3.7 |
| Clock speed and performance | OCR J277 1.1.2 CPU performance; AQA 8525 3.4.5 Systems architecture |
| Registers named at GCSE (no CIR) | OCR J277 1.1.1; OCR H446 1.1.1 adds the CIR |
| Constants | OCR J277 exam reference language (`const`); AQA pseudo-code guide (`CONSTANT`) |
| LAN and WAN | AQA 8525 3.5 Fundamentals of computer networks |
| No separate Pearson pseudocode | Pearson 1CP2 specification and its Programming Language Subset (Python) |
| RISC and CISC, LCD and OLED, packet switching, Big O, floating point | OCR H446 1.1.2, 1.1.3, 1.3.3, 2.3.1, 1.4.1 |
| NEA marks 10, 15, 25, 20 | OCR H446 programming project assessment criteria |
| F202 mandatory, 75 GLH, optional NEA units in H119 | OCR Cambridge Advanced National in IT: Data Analytics (H019, H119) specification |
| Safeguarding: never copy or forward a sexual image of anyone under 18; report | UKCIS, Sharing nudes and semi nudes (2024); Childline and IWF Report Remove |
| UK GDPR with DPA 2018; lawful bases; anonymisation | UK GDPR Articles 5 and 6, Recital 26; ICO guidance on lawful basis and anonymisation |
| Recognised legitimate interests; automated decision safeguards | Data (Use and Access) Act 2025: Article 6(1)(ea) with Annex 1, and Articles 22A to 22D UK GDPR, in force 5 February 2026 (SI 2026/82) |
| Monitoring workers | ICO, Employment practices and data protection: monitoring workers (2023) |
| Copyright ownership and exceptions | Copyright, Designs and Patents Act 1988 s11 (employer owns work made in the course of employment), ss29 to 32 and 30A (fair dealing, parody, illustration for instruction) |
| Database right | Copyright and Rights in Databases Regulations 1997 |

## 8. Open items and limits

* **F202 hours.** "Approximately 15 hours" for the F202 assignment follows the brief. I could not confirm it in the current F202 materials; check the current set assignment.
* **Board websites.** ocr.org.uk, aqa.org.uk and pearson.com could not be reached from this environment. OCR facts were checked against OCR's published specifications on its assessment site; AQA and Pearson facts against their specification and guidance documents where available. Please spot check the section references for J834 and 1CP2.
* **Keyword marking limits.** Unrelated answers still earn some marks on some items (467 of 2,427 average 10% or more). Answers to questions in several parts are not matched to part labels, so swapping parts can earn marks. A power copied from the page loses its superscript (1022 for 10^22). The provisional label and self marking cover extended answers.
* **Older Python course examples.** `tools/check_python_examples.py --all` reports 67 problems in older Python course topics, the same 67 as in the base build (mostly `input()` at the top level and deliberate errors). The default scope, which CI runs, is clean.
* **Exam conventions kept.** H446 paper mark schemes still credit a "sequence number" in a packet, as real mark schemes do; the topic page explains that it belongs to the TCP header.
* **Pearson REPEAT ... UNTIL.** The Pearson algorithms page still teaches REPEAT ... UNTIL, in the section now titled "Pseudocode and the older Edexcel style" and in two quiz questions and a grade line. Python, the 1CP2 language, has no such loop. Decide whether to keep it as general knowledge.
* **Edexcel and iMedia.** An earlier request said not to work on Edexcel and iMedia. This brief names Pearson 1CP2 and OCR J834, so both were included.
* **Pearson algorithms page.** One heading was renamed for accuracy ("Pseudocode and the older Edexcel style"), which changes its anchor. Nothing on the site linked to the old anchor.
