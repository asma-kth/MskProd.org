# Recall Lab: how it works and how to add to it

`/recall-lab/` helps students remember. A session has three rounds:

1. **Recall**: answer from memory. Nothing is shown until the end.
2. **Review**: the model answer, key terms, why it is right and a common misconception, with a box to rewrite it. No points.
3. **Remember**: the same questions in a new order, compared with Round 1.

It covers every topic in every course: 215 topics and 6911 questions. `RECALL_LAB_CHECKLIST.md` lists them, and `recall-lab-report.md` says what was tested.

## Where everything is

| File | What it is |
|---|---|
| `content/recall/<course>/<topic>.txt` | One question bank per topic |
| `content/recall_page.py` | The page, the homepage card and the card on each topic page. `RECALL_FIRST` in `mskbuild/render.py` lists the courses where the card comes before the stretch tasks |
| `mskbuild/recall.py` | Reads the banks, proves them and writes the data files |
| `static/js/recall.js`, `static/css/recall.css` | The page's script and styles |
| `static/js/shortmark.js` | Marks one short answer, shared with the stretch tasks |
| `static/js/quiz.js`, `mskbuild/marker.py` | The marker shared by the whole site, in JavaScript and in Python |
| `dist/assets/data/recall/<course>/<topic>.json` | Built data: a page loads only the topic it needs |

## Add a question

Open the topic's bank and add the question under a subtopic (`@`), with the next free number.

```
@ Units of data

31 f def
Q How many bits are in a byte?
A A byte is **8 bits**.
P 8 / eight
W pair: nibble / kilobyte ~ 8 bits / eight bits
E Eight bits make one byte.
X A nibble is half a byte: 4 bits.
T c 8
T i 4 bits
```

| Line | Meaning |
|---|---|
| `31 f def` | The number, the difficulty (`f` Foundation, `c` Core, `s` Stretch) and the kind |
| `Q` | The question |
| `A` | The model answer. Words in `**bold**` are the key terms highlighted in Review |
| `P` | One mark point and the ways a student could say it. One `P` line for each mark |
| `W` | Wrong statements. An answer that says one is wrong, whatever else it says |
| `E` | Why the answer is right |
| `X` | A common misconception (optional) |
| `R` | A curriculum reference for this question alone (optional) |
| `T` | A test answer and its verdict: `c` correct, `p` partly correct, `i` incorrect |

Kinds: `def` `term` `explain` `compare` `adv` `calc` `bin` `trace` `output` `misc` `scen` `exam`.

Flags go at the end of the first line:

* `need=2`: any two of the points earn full marks.
* `self`: the student marks it against a checklist, for answers a computer cannot judge.
* `exam=4`: an exam style question worth 4 marks.

### Writing the P and W lines

* Separate alternatives with ` / `, and list what students really write, not only textbook words.
* Punctuation, capitals, plurals, common misspellings and American spellings are handled for you.
* Negatives are handled too: "RAM is not volatile" does not match `volatile`. If the right answer is a negative, write it both ways: `can't be changed / cannot be changed`.
* `pair: nibble ~ 4 bits` needs the value to belong to that word. Use it when an answer could mix two things up.
* `seq: lan & large / big & wan & small` matches words in that order. It is the safest `W` line for a comparison, because it only catches an answer that is the wrong way round.
* `all: storage & keeps` needs every part in one sentence.
* Put ` ; ` between a `pair:`, `seq:` or `all:` phrasing and anything after it.

### Rules

* **Never change or reuse a number once it is live.** Students' review dates are saved against it.
* No dashes in the wording. Code, file names and minus signs go in backticks.
* Each topic needs its minimum number of questions and at least 5 at each difficulty.
* Do not repeat a question from the topic's knowledge check.

## Share questions between topics

```
+ 31-35 = ks4/computer-science/units-of-data#1-5
```

Questions 1 to 5 of that bank appear here as 31 to 35, with this topic's reference.

## Add a topic

1. Add the topic to its course in `content/` as usual.
2. Create `content/recall/<course>/<topic>.txt`, using the same slugs as the page's address.
3. Start it with `! ref OCR J277 1.2.3`. For the subject badges add `! tags binary` or `! tags algorithms`.
4. Write at least the minimum: KS3 20, GCSE 30, iMedia 25, A Level 40, Data Analytics 30, Python 25, AI 25.

The menus, topic page card, data file and checklist follow by themselves. The build stops if a topic has no bank, or a bank is unsound.

## Check your work

```bash
node tools/check_recall.mjs                # every question, model answer and test answer
python3 tools/check_recall_code.py         # runs the code questions and checks their answers
python3 build.py
node tools/check_recall_pages.mjs          # every topic through all three rounds in a browser
python3 tools/recall_checklist.py          # updates the checklist
```

Each names the topic and question to fix. The browser check needs Playwright. The first runs before every deployment.

## How the rest works

**Choosing questions.** Due questions come first, then weak and new ones. Adaptive starts with Foundation and Core and adds Stretch as a student improves.

**Spaced repetition.** A right answer in Round 1 comes back after 1, 3, 7, 14, then 30 days. A partly right answer comes back tomorrow. A wrong one comes back in Round 3 and starts again with a shorter gap. Only Round 1 moves a question on to a longer gap, because Round 3 follows straight after the model answer.

**What is saved.** One item in the browser's local storage, `mskprod:recall`: XP, streak, badges, best scores and review dates by question number. What a student types is never saved or sent. "Session only" saves nothing, and Recall Lab works fully when storage is blocked.
