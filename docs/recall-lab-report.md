# Recall Lab: testing report

This work is on the branch `claude/mskprod-revision-website-qgstjo`. It has not been published.

## What was built

* `/recall-lab/`, with a card on the homepage and on every topic page.
* 215 topics and 6911 questions: 6708 marked automatically and 203 marked by the student against a checklist.
* Eight modes, four difficulty settings, spaced repetition, results with a PDF, XP, streaks and ten badges.
* A guide to adding questions and topics: `docs/RECALL_LAB.md`.

## What was tested

| Check | Result |
|---|---|
| Every model answer earns full marks | 6911 questions, 0 problems |
| Test answers (correct, partly correct, incorrect) earn the verdict given | 16341 answers, 0 problems |
| Blank, "I don't know" and the copied question earn nothing | every question, 0 problems |
| The cases in the brief, such as "A nibble contains 8 bits" | 40 cases, 0 problems |
| Code questions run in Python, and the real output is marked right | 457 answers, 0 problems |
| Every topic goes through all three rounds in a browser | 215 topics, 0 problems |
| Every question fits a phone 320 pixels wide | 6911 questions, 0 problems |
| Modes, timer, review dates, streak, badges, reset, storage, privacy, keyboard, PDF, links | 73 checks, 0 problems |
| Accessibility rules (axe, WCAG 2.2 AA) on six screens, on a phone, a desktop and in high contrast | 0 problems |

`docs/RECALL_LAB.md` lists the commands that repeat these.

Pages were tested in Chromium only. No test was done on a real iPhone, with a real screen reader or with students. An automatic accessibility check cannot prove full WCAG compliance.

## Problems found and fixed while testing

* **Reversed comparisons.** In 48 questions, an answer the wrong way round, such as "a LAN is large and a WAN is small", earned the marks. It is now wrong.
* **Natural wording.** About 270 mark points now accept more of the ways students really write.
* **Difficulty.** Too few questions were tagged Foundation or Stretch, so choosing one repeated the same few or gave Core questions instead. Every topic now has at least 5 of each, and the build checks it.
* **Mixed** now lets the student choose the topics.
* An answer typed after pressing "I don't know yet" was still shown as "I don't know yet".
* The PDF dropped symbols such as ≥ and ran lines of code together.
* Long lines of code stretched the page on a phone, and could not be scrolled with a keyboard.
* Some small text on badges was too pale.
* The language label above code lost part of its first letter to a rounded corner, on every page.

## Outstanding issues

1. **Marking is not perfect.** In a last sample of 70 natural answers to reasoning questions, 7 got less than they deserved (those 7 are now fixed). Expect roughly 1 in 10 on questions like these, and fewer on definitions and calculations. Every answer marked wrong or partly right has a "mark it myself" link, and the results say which marks were the student's own.
2. **A few wrong answers can still pass**, mostly comparisons that name neither thing clearly. For example, "sort() gives a copy and sorted changes the original" passes, because the marker treats sort and sorted as the same word.
3. **Accuracy.** Questions were written from the lessons on this site and the specification points they cite, and code was run. A teacher has not read all 6911, so please sample each course before publishing.
4. **Edexcel binary.** That topic's bank covers two's complement, binary addition, shifts and overflow, but its lesson page does not teach them yet.
5. **Leaving early.** XP is added at the final results, so a student who leaves after Round 1 keeps their review dates but not the XP.
6. **Adverts.** The site's Google advert script loads on this page as on every other. Recall Lab sends nothing itself.
7. **The shared marker changed.** Fixes made for Recall Lab (Big O notation, "4 for a nibble") also apply to every written question on the site. All 2427 of those were checked again.
