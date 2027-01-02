// The rules behind the Key Stage 3 interactive scenes, kept apart from the drawing so they can be tested.
// read(state) gives the words under the picture. tidy(state) keeps the state sensible.
import { n } from '../words.js';
import { ways, GUESSES, longTime } from '../sums.js';

// what each device does, and a hint for the wrong answers
export const JOBS = {
  keyboard: { jobs: ['Input'], why: 'It sends what you type into the computer.' },
  microphone: { jobs: ['Input'], why: 'It sends sound into the computer.' },
  CPU: { jobs: ['Process'], why: 'It works on the data.' },
  monitor: { jobs: ['Output'], why: 'It shows you the results.' },
  speaker: { jobs: ['Output'], why: 'It plays the results as sound.' },
  printer: { jobs: ['Output'], why: 'It puts the results on paper.' },
  SSD: { jobs: ['Storage'], why: 'It keeps data for later.' },
  'touch screen': { jobs: ['Input', 'Output'], why: 'It does two jobs: it shows results and it feels your finger.' },
};
// where Pixel is after each block. Pixel starts at [0, 0] facing right, and down is towards us
export function stepsFor(st) {
  const at = [0, 0], way = [[1, 0], [0, 1], [-1, 0], [0, -1]]; let d = 0;
  return [st.b1, st.b2, st.b3, st.b4].map(op => { if (op === 'move') { at[0] += way[d][0]; at[1] += way[d][1]; } else d = (d + 1) % 4; return { op, to: [...at] }; });
}
// the corners of the line drawn by: repeat (sides) { move, turn }
export function polygon(sides, turn) { const p = [[0, 0]]; for (let i = 0; i < sides; i++) { const a = i * turn * Math.PI / 180, [x, z] = p[i]; p.push([x + Math.cos(a), z + Math.sin(a)]); } return p; }
export const SHAPE = { 3: 'triangle', 4: 'square', 5: 'pentagon', 6: 'hexagon', 8: 'octagon' };
const EVENTS = { flag: 'The green flag starts one script.', space: 'The space key starts one script.', click: 'Clicking the sprite starts one script.', message: 'The message starts one script.' };
const side = (v, a, b) => (v ? `${Math.abs(v)} ${v > 0 ? a : b}` : '');

export const TYPES = { '7': 'int', '"7"': 'str', '3.14': 'float', '"hello"': 'str', 'True': 'bool', '"True"': 'str', '0': 'int', '3.0': 'float' };
const TYPED = { int: 'a whole number', float: 'a number with a decimal point', str: 'text inside quotation marks', bool: 'True or False, with no quotation marks' };
// the grade program, with its conditions in two orders
export const GATES = { right: [[70, 'Excellent'], [50, 'Good'], [30, 'Keep working']], wrong: [[30, 'Keep working'], [50, 'Good'], [70, 'Excellent']] };
export function grade(mark, order) { const f = o => { const i = GATES[o].findIndex(([v]) => mark >= v); return { i: i < 0 ? 3 : i, word: i < 0 ? 'See your teacher' : GATES[o][i][1] }; }; const r = f(order); return { ...r, right: r.word === f('right').word }; }
// broken programs, what Python says and the repair. bad and good: [line, first character, one after the last]
export const ERRORS = {
  syntax: { code: ['age = 14', 'if age >= 13', '    print("Welcome")'], bad: [1, 12, 13], msg: 'SyntaxError', why: 'The colon at the end of the if line was missing.', fixed: ['age = 14', 'if age >= 13:', '    print("Welcome")'], good: [1, 12, 13], out: 'Welcome' },
  indent: { code: ['age = 14', 'if age >= 13:', 'print("Welcome")'], bad: [2, 0, 5], msg: 'IndentationError', why: 'The line under the if needed four spaces.', fixed: ['age = 14', 'if age >= 13:', '    print("Welcome")'], good: [2, 0, 4], out: 'Welcome' },
  name: { code: ['score = 15', 'print(scroe)'], bad: [1, 6, 11], msg: "NameError: name 'scroe' is not defined", why: 'The name was spelt wrongly, so there was no such box.', fixed: ['score = 15', 'print(score)'], good: [1, 6, 11], out: '15' },
  type: { code: ['score = 15', 'print("You scored " + score)'], bad: [1, 22, 27], msg: 'TypeError: can only concatenate str', why: 'str turns the number into text, so + can join them.', fixed: ['score = 15', 'print("You scored " + str(score))'], good: [1, 22, 32], out: 'You scored 15' },
  value: { code: ['age = int("twelve")', 'print(age + 1)'], bad: [0, 10, 18], msg: 'ValueError: invalid literal for int()', why: 'int needs digits, not a word.', fixed: ['age = int("12")', 'print(age + 1)'], good: [0, 10, 14], out: '13' },
};

// the parts inside a computer: name, job, and a fact worth knowing
export const PARTS = {
  cpu: ['CPU', 'It carries out the instructions and does the calculations.', 'People call it the brain of the computer.'],
  ram: ['RAM', 'It holds the programs and data being used right now.', 'It is emptied when the power goes.'],
  ssd: ['SSD storage', 'It keeps your files, even when the power is off.', 'Some computers use a hard drive instead.'],
  mb: ['Motherboard', 'It is the main circuit board that every other part plugs into.', 'The parts send each other data through it.'],
  psu: ['Power supply', 'It turns mains electricity into the low voltages that the parts need.', 'Never open one: it can give you a shock.'],
  gpu: ['Graphics card', 'It works out the pictures and video on the screen.', 'It matters most for games and video editing.'],
};
const PLACES = [128, 64, 32, 16, 8, 4, 2, 1];
export const bitsOf = st => PLACES.reduce((t, v) => t + (st['b' + v] ? v : 0), 0);

// posts to sort: words on the card, where it belongs, why
export const SHARE = {
  dog: ['A funny photo of my dog', 'fine', 'It gives nothing away about you.'],
  book: ['The book I am reading', 'fine', 'It is not personal information.'],
  school: ['Me in my school uniform', 'private', 'It shows strangers which school you go to.'],
  quiz: ['My first pet was called Rex', 'private', 'That is the answer to a common security question.'],
  place: ['I am at the park right now', 'private', 'It tells strangers where you are.'],
  holiday: ['We are away until Sunday', 'private', 'It tells strangers that your home is empty.'],
  joke: ['A kind joke about me', 'fine', 'You would be happy for a teacher to see it.'],
};
// six warning signs in one email
export const SIGNS = {
  rush: ['It rushes you', 'A threat or a deadline stops you thinking.'],
  hello: ['No real name', 'A real company normally knows your name.'],
  words: ['Spelling and grammar', 'Mistakes like “We has” are a warning sign.'],
  pass: ['Asks for a password', 'No real organisation ever asks for your password.'],
  link: ['A strange link', 'The o in the name is a zero, so it is a different website.'],
  file: ['A surprise attachment', 'You did not ask for it, and it could be malware.'],
};
// two posts to check. Each check: does it pass, and what you find
export const CLAIMS = {
  shark: { by: 'wow_facts_4u', art: 'shark', head: 'SHARK SEEN IN CITY RIVER! Share before they delete this!', checks: [[false, 'An account with no history'], [false, 'No news website reports it'], [false, 'The photo is 9 years old'], [false, 'No source is given'], [false, 'Shocked, so you want to share it']] },
  library: { by: 'Town Library', art: 'library', head: 'The library will stay open until 8 pm in June.', checks: [[true, 'The library’s own account'], [true, 'It is on the council website too'], [true, 'Posted this week'], [true, 'It links to the opening times'], [true, 'Calm: it just tells you something']] },
};

// what a map can show: does a fire drill need it, and what to say when that is wrong
export const MAPS = {
  rooms: [true, 'People need to find their own room, so put the rooms back.'],
  corridor: [true, 'People walk along the corridor, so put it back.'],
  exits: [true, 'Nobody can find the way out, so put the exits back.'],
  colours: [false, 'The colour of the floor does not help anyone to get out.'],
  sockets: [false, 'The plug sockets do not help anyone to get out.'],
  boards: [false, 'The noticeboards do not help anyone to get out.'],
};
// making toast: the steps in the right order, and why each one cannot come later
export const TOAST = [['Put the bread in', 'There is no bread in the toaster yet.'], ['Push the lever down', 'The toaster is not on yet.'], ['Wait for the toast', 'The toast is not ready yet.'], ['Spread the butter', '']];
export const even = v => v % 2 === 0;
// test data for an age from 0 to 120
export const TEST = { 25: 'normal', 0: 'boundary', '"hello"': 'erroneous', 120: 'boundary', 200: 'erroneous', 64: 'normal' };

// range: first number, where it stops, step
export const RANGES = { 'range(5)': [0, 5, 1], 'range(1, 6)': [1, 6, 1], 'range(0, 10, 2)': [0, 10, 2], 'range(3)': [0, 3, 1] };
export const rangeOf = ([a, b, c]) => { const l = []; for (let i = a; i < b; i += c) l.push(i); return l; };
export const SCORES = [12, 45, 3, 78, 20];
// what each built in function prints for SCORES, and what that means
export const BUILTIN = {
  sum: ['158', '12 + 45 + 3 + 78 + 20 = 158.'], max: ['78', '78 is the largest.'], min: ['3', '3 is the smallest.'], len: ['5', 'There are 5 items in the list.'],
  sorted: ['[3, 12, 20, 45, 78]', 'A copy in order, smallest first. The list itself does not change.'], average: ['31.6', '158 shared by 5 items is 31.6.'],
};
// a job (| starts a new line), the loop for it, why
export const WHICH = {
  ten: ['Print Hello|exactly 10 times', 'for', 'You know how many times before you start.'],
  valid: ['Ask until the|input is valid', 'while', 'Nobody knows how many tries it will take.'],
  each: ['Print every|name in a list', 'for', 'A for loop visits every item once.'],
  quit: ['Play until the|player quits', 'while', 'Nobody knows when the player will stop.'],
};
// an age, and the number of the check that stops it. Nothing stops a good one
export const VALID = { 200: 2, nothing: 0, hello: 1, 13: -1, 120: -1 };

// what you type into a cell when A1 holds 7: what the cell shows, and why
export const CELLS = { 42: ['42', 'It is a number, so the cell stores it.'], A1: ['A1', 'There is no equals sign, so it is only text.'], '=A1': ['7', 'It is a formula, so it fetches the value in A1.'], '=A1*2': ['14', 'It is a formula, so it works out 7 × 2.'] };
export const MARKS = [45, 72, 50, 38, 95];
// each function on B2:B6: the answer, the formula, what it means
export const RANGE = {
  SUM: [300, '=SUM(B2:B6)', 'It adds all 5 marks.'], AVERAGE: [60, '=AVERAGE(B2:B6)', '300 shared by 5 marks is 60.'], MAX: [95, '=MAX(B2:B6)', 'It finds the largest mark.'],
  MIN: [38, '=MIN(B2:B6)', 'It finds the smallest mark.'], COUNT: [5, '=COUNT(B2:B6)', '5 cells in the range hold a number.'], COUNTIF: [2, '=COUNTIF(B2:B6,">50")', 'Only 72 and 95 are more than 50. A mark of 50 is not.'],
};
export const used = f => MARKS.map((v, i) => [v, i]).filter(([v]) => (f === 'MAX' ? v === Math.max(...MARKS) : f === 'MIN' ? v === Math.min(...MARKS) : f === 'COUNTIF' ? v > 50 : true)).map(([, i]) => i);
export const passed = (m, two) => (two && m >= 70 ? 'Merit' : m >= 50 ? 'Pass' : 'Fail');
export const MIXED = ['B2', 'C3', 'D4', 'E2', 'B5'];
// a school trip: the coach costs £240 and each ticket costs £6
export const trip = ({ n: k, p }) => { const a = k * p, b = 240 + 6 * k; return { in: a, out: b, left: a - b }; };

export const HARD = {
  router: ['The router joins your network to other networks.', 'Here it links the school to the internet.'],
  switch: ['The switch joins devices in one network.', 'It sends data only to the device that it is for.'],
  nic: ['The NIC is a part inside each device.', 'Without one, the device cannot connect to a network.'],
  wap: ['The WAP sends data by radio waves.', 'A phone or a tablet can connect without a cable.'],
  server: ['The server is a powerful computer.', 'It gives files, web pages and other services to the rest.'],
};
// how good a connection is, from 0 to 4 bars. far is 0 for 2 m, 1 for 10 m, 2 for 20 m and 3 for 40 m
export function signal({ link, far, wall }) { const b = link === 'wired' ? 4 : Math.max(0, 4 - far - (wall ? 1 : 0)); return { bars: b, word: link === 'wired' ? 'Fast and steady' : ['No signal', 'Weak signal', 'Medium signal', 'Good signal', 'Strong signal'][b] }; }
export const PACKET = { to: ['The destination address', 'Routers read it to send the packet the right way.'], from: ['The sender’s address', 'The reply goes back to this address.'], number: ['The packet number', 'It shows where this part belongs, whatever order it arrives in.'], data: ['Part of the data', 'The other three packets carry the rest of the photo.'] };
// six stories: which threat it is, what happened, how it works
export const THREAT = {
  1: ['trojan', 'You install a free game. It secretly lets someone else into your computer.', 'It pretends to be useful software, so you install it yourself.'],
  2: ['worm', 'It spreads from computer to computer. Nobody has clicked anything.', 'It spreads across a network by itself.'],
  3: ['ransomware', 'None of your files will open. A message asks for money.', 'It encrypts your files and asks for payment to unlock them.'],
  4: ['dos', 'So many requests reach a website that nobody can use it.', 'It floods a server with requests.'],
  5: ['brute', 'A program tries 0001, then 0002, then 0003 until it gets in.', 'It tries millions of passwords automatically.'],
  6: ['spyware', 'A hidden program records every key that you press.', 'It secretly records what you do.'],
};
// what happens, and which defences help: 2 is the best one here, 1 helps as well
export const DEFEND = {
  guess: { story: 'A program tries millions of passwords', help: { strong: 2, two: 1 }, why: { strong: 'A long, unusual password takes far too long to guess.', two: 'Even the right password is not enough without the code.' } },
  stolen: { story: 'A thief has stolen your password', help: { two: 2 }, why: { two: 'The thief does not have the code from your phone.' } },
  listen: { story: 'Someone intercepts your data on WiFi', help: { crypt: 2 }, why: { crypt: 'They can take the data, but they cannot read it.' } },
  locked: { story: 'Ransomware has locked all your files', help: { backup: 2 }, why: { backup: 'You can put back your own copies of the files.' } },
  hole: { story: 'Malware uses a fault in an old program', help: { update: 2 }, why: { update: 'The update closes the security hole.' } },
  pupil: { story: 'A pupil tries to open the staff files', help: { access: 2 }, why: { access: 'A pupil account cannot reach files meant for staff.' } },
};

export const TAGS = {
  h1: [['<h1>My cat</h1>', '<h2>Food</h2>', '<h3>Treats</h3>'], 'h1 is the most important heading.', 'Headings go from h1 down to h6.'],
  p: [['<p>My cat is called Pixel.</p>', '<p>Pixel sleeps all day.</p>'], 'p makes a paragraph.', 'Each paragraph starts on a new line.'],
  a: [['<a href="food.html">Food page</a>'], 'a makes a link.', 'href holds the address that the link opens.'],
  img: [['<img src="cat.jpg" alt="A cat">'], 'img shows a picture.', 'src names the file, and alt describes the picture in words.'],
  ul: [['<ul>', '  <li>Fish</li>', '  <li>Chicken</li>', '</ul>'], 'ul makes a list with bullet points.', 'Each li is one item.'],
  ol: [['<ol>', '  <li>Open the tin</li>', '  <li>Fill the bowl</li>', '</ol>'], 'ol makes a numbered list.', 'Use it when the order matters.'],
  table: [['<table>', '  <tr><td>Fish</td><td>3</td></tr>', '  <tr><td>Chicken</td><td>5</td></tr>', '</table>'], 'table holds rows, and each row holds cells.', 'tr is a row and td is a cell.'],
};
// is this HTML right? pairs join the middle of an opening tag to the middle of its closing tag: [from, to, colour, height]
export const NEST = {
  1: { code: '<h1>Hello</h1>', right: true, pairs: [[1.5, 11, '#2F7FD6', 1.9]], why: 'The opening tag has its closing tag.' },
  2: { code: '<h1>Hello', right: false, pairs: [], lone: [[1.5, 'no closing tag', '#D0453A']], why: 'The closing tag is missing.' },
  3: { code: '<p><strong>Hello</strong></p>', right: true, pairs: [[1, 26.5, '#2F7FD6', 2.9], [6.5, 20, '#2E8F63', 1.6]], why: 'The pair that opened last closes first, so the lines do not cross.' },
  4: { code: '<p><strong>Hello</p></strong>', right: false, pairs: [[1, 17.5, '#2F7FD6', 2.2], [6.5, 24, '#D0453A', 2.2]], why: 'The pairs cross. The strong tag opened last, so it must close first.' },
  5: { code: '<img src="cat.jpg" alt="A cat">', right: true, pairs: [], lone: [[15, 'no closing tag needed', '#2E8F63']], why: 'img is a void element, so it stands alone.' },
  6: { code: 'Hello<br></br>', right: false, pairs: [[6.5, 11, '#D0453A', 1.4]], why: 'br is a void element, so it never has a closing tag.' },
};
// how well words stand out from what is behind them, from 1 (invisible) to 21 (black on white)
export const INKS = { black: '#000000', grey: '#6B6B6B', pale: '#BDBDBD', yellow: '#FFD54A', white: '#FFFFFF' }, PAPER = { white: '#FFFFFF', yellow: '#FFD54A', navy: '#17324D' };
const lin = v => ((v /= 255) <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4), lum = h => { const n = parseInt(h.slice(1), 16); return .2126 * lin(n >> 16) + .7152 * lin(n >> 8 & 255) + .0722 * lin(n & 255); };
export const contrast = (a, b) => { const [p, q] = [lum(a), lum(b)].sort((x, y) => y - x); return (p + .05) / (q + .05); };
// two ways to join the same seven pages
export const SITE = { tree: [['Home', 'News'], ['Home', 'Sport'], ['Home', 'Clubs'], ['News', 'Trips'], ['Sport', 'Football'], ['Clubs', 'Coding']], line: [['Home', 'News'], ['News', 'Trips'], ['Trips', 'Sport'], ['Sport', 'Football'], ['Football', 'Clubs'], ['Clubs', 'Coding']] };
export const route = ({ site, page }) => { const way = [page]; while (way[0] !== 'Home') way.unshift(SITE[site].find(([, to]) => to === way[0])[0]); return way; };

// a sports club holds its members' phone numbers. May it do this? [allowed, the rule, why]
export const PROTECT = {
  why: [true, 'Used fairly and lawfully', 'Members know why their number is needed.', 'Tell members why it needs their number'],
  match: [true, 'Used for the stated purpose', 'Members gave their number for match updates.', 'Text match updates to members'],
  sell: [false, 'Used only for the stated purpose', 'Members did not give their number for adverts.', 'Sell the numbers to a phone company'],
  extra: [false, 'Not excessive', 'The club does not need this to send match updates.', 'Ask how much each family earns'],
  old: [false, 'Not kept longer than necessary', 'The club no longer needs the number.', 'Keep a number long after someone leaves'],
  fix: [true, 'Accurate and up to date', 'A wrong number must be put right.', 'Correct a number that is wrong'],
  open: [false, 'Kept secure', 'Anyone could see the numbers.', 'Put the list on an open web page'],
};
// may you put this on the school website?
export const COPY = {
  search: [false, 'Being easy to find does not make it free to use.', 'Ask the creator for permission first.', 'from a search engine'],
  cc: [true, 'The creator has given permission in advance.', 'This licence asks you to credit them, and you did.', 'Creative Commons'],
  nocc: [false, 'This licence says that you must credit the creator.', 'Add a credit and you can use it.', 'Creative Commons'],
  own: [true, 'You are the creator.', 'You can use your own work.', 'my own photo'],
  quote: [true, 'A short quote in a review is an exception in the law.', 'Say whose words they are.', 'from a book'],
};
export const LAWS = { dpa: 'Data Protection Act', cma: 'Computer Misuse Act', cdpa: 'Copyright, Designs and Patents Act', foi: 'Freedom of Information Act' };
export const CASES = {
  1: ['cma', 'Someone guesses a friend’s password and logs in.', 'They got in without permission.'],
  2: ['dpa', 'A club sells its members’ phone numbers.', 'The data was collected for a different purpose.'],
  3: ['cdpa', 'Someone copies a film and shares it.', 'The film is the work of its creators.'],
  4: ['foi', 'A parent asks the council what school buses cost.', 'A public body must normally answer.'],
  5: ['dpa', 'A shop leaves customers’ details on an open web page.', 'Personal data must be kept secure.'],
  6: ['cma', 'Someone spreads a virus on purpose.', 'They changed computers without permission.'],
  7: ['cdpa', 'A website uses your photo without asking.', 'You made the photo, so others need permission.'],
  8: ['foi', 'A reporter asks the NHS about waiting times.', 'The NHS is a public body.'],
};
export const TRACK = { search: ['Searched for', 'football boots'], watch: ['Watched', 'goals for 12 minutes'], walk: ['Was at', 'Hill Park at 4 pm'], chat: ['Talks most to', 'Sam'], shop: ['Almost bought', 'blue boots'] };
// questions with no single right answer: the question, a reason for yes, a reason for no
export const ETHICS = {
  face: ['Should street cameras recognise faces?', 'It can help to find a missing child', 'It watches people who did nothing wrong'],
  job: ['Should a computer choose who gets an interview?', 'It can read many forms quickly', 'It may copy unfair choices from the past'],
  work: ['Should a boss read workers’ messages?', 'It can stop secrets being leaked', 'Workers need some privacy'],
  robot: ['Should a machine take over a job?', 'It can do dangerous work', 'People lose the pay they live on'],
};
export const LACKS = { none: ['Everything is in place.', 'This person can book online.'], net: ['There is no reliable internet here.', 'This happens more in the countryside.'], device: ['There is no suitable device.', 'Some families cannot afford one.'], skill: ['This person has not learned how to book online.', 'This affects some older people.'] };

// which place values fit into a number, tried from the left
export const fit = (num, at = 8) => { const bits = []; let left = num; for (let i = 0; i < at; i++) { const p = 128 >> i; bits.push(p <= left ? 1 : 0); if (bits[i]) left -= p; } return { bits, left }; };
export const hex = v => v.toString(16).toUpperCase().padStart(2, '0'), bin = (v, w = 8) => v.toString(2).padStart(w, '0');
export const nibble = (st, q) => [8, 4, 2, 1].reduce((t, p) => t + (st[q + p] ? p : 0), 0);
// add two 8 bit numbers from right to left. c[i + 1] is what is carried into column i, and c[0] is carried out at the end
export const SUMS = { 1: [106, 53], 2: [77, 54], 3: [58, 23] };
export function adding(p, q) { const a = [], b = [], s = [], c = Array(9).fill(0); for (let i = 7; i >= 0; i--) { a[i] = p >> (7 - i) & 1; b[i] = q >> (7 - i) & 1; const t = a[i] + b[i] + c[i + 1]; s[i] = t % 2; c[i] = t > 1 ? 1 : 0; } return { a, b, c, s }; }
export const UNITS = ['bytes', 'KB', 'MB', 'GB', 'TB'], FILES = { pic: 200000, song: 5292000, film: 4000000000 };
// a number in full, with commas and without spare zeros after the point
export const full = v => { const [i, d] = v.toFixed(12).replace(/\.?0+$/, '').split('.'); return n(+i) + (d ? '.' + d : ''); };
export const size = bytes => bytes >= 1e6 ? full(bytes / 1e6) + ' MB' : full(bytes / 1e3) + ' KB';
export const utf8 = ch => [...new TextEncoder().encode(ch)];
// a picture of 64 pixels in one long list. It only makes sense when the width is 8
export const FACE = '1000000111000011111111111211112111111111111331110111111000111100';

// what someone types when the program asks for a mark, and what the program from the lesson does with it
export const whole = t => /^[0-9]+$/.test(t) && +t <= 100, level = m => (m >= 70 ? 'Distinction' : m >= 50 ? 'Pass' : 'Fail');
// one change to the list [45, 78, 12, 90, 33]: what the list holds afterwards, a copy if one is made, and what Python gives back
export const START = [45, 78, 12, 90, 33], up = L => [...L].sort((a, b) => a - b);
export const LISTOPS = {
  sort: { code: 'scores.sort()', list: up(START), say: ['The list itself is now in order.', 'The old order is gone.'] },
  copy: { code: 'print(sorted(scores))', list: START, copy: up(START), say: ['sorted makes a new list in order.', 'scores itself has not changed.'] },
  append: { code: 'scores.append(60)', list: [...START, 60], say: ['60 goes on the end.', 'Nothing else moves.'] },
  insert: { code: 'scores.insert(0, 5)', list: [5, ...START], say: ['5 goes in at index 0.', 'Everything else moves up one place.'] },
  remove: { code: 'scores.remove(12)', list: START.filter(v => v !== 12), say: ['The value 12 is taken out.', 'The items after it move down one place.'] },
  index: { code: 'print(scores.index(90))', list: START, hit: 90, out: '3', say: ['90 is at index 3.', 'The first index is 0.'] },
  has: { code: 'print(90 in scores)', list: START, hit: 90, out: 'True', say: ['90 is in the list, so Python gives True.', 'It does not tell you where.'] },
};
export const GRIDS = { board: [['X', 'O', 'X'], ['O', 'X', 'O'], ['X', 'O', 'X']], seats: [['Ali', 'Zoe', 'Sam', 'Mia'], ['Leo', 'Eva', 'Max', 'Ivy']] };
export const DICT = {
  get: { code: ['print(student["name"])'], open: 'name', out: ['Aisha'], say: ['The key "name" gives the value "Aisha".', 'You do not need to know its position.'] },
  set: { code: ['student["score"] = 90'], open: 'score', out: [], say: ['The key "score" is already there, so its value changes.', '82 is replaced by 90.'] },
  add: { code: ['student["house"] = "Blue"'], open: 'house', out: [], say: ['The key "house" is new, so a new pair is added.', 'The dictionary now has 4 pairs.'] },
  miss: { code: ['print(student["age"])'], open: '', out: ["KeyError: 'age'"], bad: true, say: ['There is no key "age".', 'Python stops with a KeyError.'] },
  all: { code: ['for key in student:', '    print(key, "=", student[key])'], open: 'all', out: ['name = Aisha', 'year = 9', 'score = 82'], say: ['The loop visits every key in turn.', 'student[key] gives the value for each one.'] },
};
export const MODES = {
  w: { now: ['Chloe,91'], say: ['Write mode erases the file first.', 'Aisha and Ben are gone.'] },
  a: { now: ['Aisha,82', 'Ben,64', 'Chloe,91'], say: ['Append mode adds to the end.', 'Aisha and Ben are still there.'] },
  r: { now: ['Aisha,82', 'Ben,64'], say: ['Read mode only looks at the file.', 'The file does not change.'] },
};

// requirements: can you test it, and why
export const REQS = {
  good: [['Make it good'], false, 'Two people could disagree about what good means.'],
  taps: [['The user can add', 'a task in two taps'], true, 'You can count the taps.'],
  list: [['Completed tasks move', 'to a separate list'], true, 'You can complete a task and look at the list.'],
  nice: [['It looks nice'], false, 'Nice to one person is not nice to another.'],
  easy: [['It is easy to use'], false, 'It does not say how you would check.'],
  keep: [['Tasks are still there', 'when the app reopens'], true, 'You can close the app, open it and look.'],
};
// five design principles: what happens in a poor design and in a better one
export const UI = {
  same: [['The back button is in a different place on each screen.', 'You have to look for it every time.'], ['The back button is always in the same place.', 'You find it without thinking.']],
  feed: [['You tap Save and nothing seems to happen.', 'You cannot tell if it worked.'], ['You tap Save and the app says Saved.', 'Now you know that it worked.']],
  clear: [['The button says OK.', 'It does not say what will happen.'], ['The button says Save changes.', 'You know what it does before you tap it.']],
  undo: [['You tap the bin and the task is gone at once.', 'There is no way back from a mistake.'], ['The app asks before it deletes anything.', 'You can stop a mistake in time.']],
  simple: [['There are 12 buttons on one screen.', 'Every extra button is another decision.'], ['There is one main button.', 'It is easy to see what to do next.']],
};
export const EASE = { big: 'The button is still too small for some people to tap.', bold: 'The pale words are still hard to see.', text: 'The words are still too small for some people.', label: 'A screen reader still cannot say what the button does.', turn: 'The app still does not turn with the phone.' };
// test data for an age from 13 to 19, and an app whose code has a mistake at the edge
export const AGES = { 16: 'normal', 13: 'boundary', 19: 'boundary', 12: 'erroneous', 20: 'erroneous', ten: 'erroneous' };
export const teen = (v, bug) => (bug ? +v > 13 : +v >= 13) && +v <= 19;

// a tiny machine that really learns. Every fruit has two measurements: how tall it is for its width and how green it is. The fruit is made up
const dice = s => () => { s = (s * 1664525 + 1013904223) >>> 0; return s / 4294967296; };
export const FRUIT = (() => { const r = dice(2980), g = (m, s) => m + s * (r() + r() + r() - 1.5) / .5, cut = v => +Math.max(.02, Math.min(1, v)).toFixed(2), make = (k, n) => [...Array(n)].map(() => (k === 'apple' ? [k, +g(.98, .07).toFixed(2), cut(g(.38, .17))] : [k, +g(1.2, .09).toFixed(2), cut(g(.62, .15))])); return { apples: make('apple', 18), pears: make('pear', 10), testA: make('apple', 10), testP: make('pear', 10) }; })();
// it gives a new fruit the same name as most of the three training fruits that are most like it
export const named = (train, [, a, b]) => train.map(t => [Math.hypot((t[1] - a) / .22, (t[2] - b) / .24), t[0]]).sort((p, q) => p[0] - q[0]).slice(0, 3).filter(q => q[1] === 'pear').length > 1 ? 'pear' : 'apple';
export const trained = n => { const T = [...FRUIT.apples.slice(0, 20 - n), ...FRUIT.pears.slice(0, n)]; return { T, apples: FRUIT.testA.map(f => named(T, f) === 'apple'), pears: FRUIT.testP.map(f => named(T, f) === 'pear') }; };
// a machine that writes by choosing the word it has seen most often after the last one. Everything it has read is true
export const READ = ['Paris is the capital of France', 'Rome is the capital of Italy', 'Canberra is the capital of Australia', 'Sydney is the largest city of Australia'];
export const after = w => { const c = {}; for (const t of READ) { const q = t.split(' '); q.forEach((x, i) => { if (x === w && q[i + 1]) c[q[i + 1]] = (c[q[i + 1]] || 0) + 1; }); } return Object.entries(c).sort((a, b) => b[1] - a[1]); };
export const write = (first, n) => { const o = [first]; for (let i = 0; i < n; i++) { const a = after(o[o.length - 1]); if (!a.length) break; o.push(a[0][0]); } return o; };
export const MEET = {
  next: ['what many people watched before', 'suggest what you may like next'], voice: ['recordings of many people talking', 'turn your speech into words'], face: ['pictures of many faces', 'tell your face from other faces'],
  spam: ['emails that people marked as spam', 'spot new spam'], nav: ['how fast traffic moved on each road', 'predict the quickest way'], lang: ['texts that people had already translated', 'translate new sentences'],
};
export const BLAME = {
  owner: ['The owner chose to use the car.', 'But the owner could not see how it makes decisions.'], maker: ['The maker sold the car and said it was safe.', 'But the maker did not choose where it was used.'],
  coder: ['The programmer wrote the code.', 'But the car learned how to drive from data.'], data: ['The data company sold the training data.', 'But it did not build or test the car.'], rules: ['The regulator allowed the car on the road.', 'But the regulator may not have known about the fault.'],
};
export const FOUR = ['who', 'cost', 'chose', 'ok'];

// the dragon of the 3D lesson is built from simple shapes. This counts its triangles when a full circle has `s` corners
export const LEVELS = [5, 8, 14, 26, 48];
export const faces = s => { const n = f => Math.max(4, Math.round(s * f)), ball = f => 2 * n(f) * (Math.max(3, Math.round(n(f) * .6)) - 1); return 4 * ball(1) + 6 * ball(.6) + 4 * ball(.4) + 18 * Math.max(3, Math.round(s / 2)) + 2 * Math.max(4, s) * n(.5) + 4 * (1 + 3 * Math.max(1, Math.round(s / 6))); };
const big = n => n.toLocaleString('en-GB');
export const AXES = { x: ['across', 'wide'], y: ['depth', 'deep'], z: ['height', 'tall'] };
// where the ball is in frame f of 48, from 0 to 1. Easing starts and stops gradually
export const between = (f, ease) => { const u = (f - 1) / 47; return ease ? .5 - .5 * Math.cos(Math.PI * u) : u; };
export const FARM = { frames: 24 * 60, minutes: 30, hours: n => 24 * 60 * 30 / 60 / n };
const LIGHT = { point: 'A point light shines in every direction from one spot, like a bulb.', sun: 'The light comes from far away, so its rays are parallel.', spot: 'A spot light shines in a cone, like a stage light.', area: 'The light comes from a whole surface, like a window, so it is soft.' };
const LOOK = { metal: ['polished metal', 'brushed metal', 'dull metal'], clear: ['clear glass', 'frosted glass', 'frosted glass'], plain: ['shiny plastic', 'smooth plastic', 'rubber'] };
export const SHOT = { low: 'A low angle makes the dragon look powerful.', eye: 'At eye level the dragon looks natural.', high: 'A high angle makes the dragon look small.' };
export const LIFE = { ease: 'easing', squash: 'squash and stretch', antic: 'anticipation', follow: 'follow through' };
const listed = a => (a.length > 1 ? a.slice(0, -1).join(', ') + ' and ' + a[a.length - 1] : a[0]), title = t => t[0].toUpperCase() + t.slice(1);

// a new question clears the last answer
const fresh = (key, ...clear) => st => { if (st.last !== st[key]) { if (st.last !== undefined) for (const c of clear) st[c] = ''; st.last = st[key]; } };

export const KS3 = {
  kpoly: { read: ({ q }) => { const n = faces(LEVELS[q]); return { text: [`This dragon has ${big(n)} faces.`, `A game at 60 frames a second draws ${big(n * 60)} faces every second.`] }; } },
  kaxes: { read({ op, axis, n }) {
    const [way, size] = AXES[axis], t = op === 'move' ? `The car has moved ${n} ${n === 1 ? 'step' : 'steps'} along ${axis}.` : op === 'turn' ? `The car has turned ${n * 30} degrees around ${axis}.` : `The car is ${n ? [1, 1.25, 1.5, 1.75, 2][n] + ' times as ' + size : 'its normal size'}.`;
    return { text: [t, axis === 'x' ? 'Here x goes across.' : `Here ${axis} is the ${way}.`] };
  } },
  kmat: { read: ({ rough, metal, clear }) => ({ text: [metal && clear ? 'No real metal is transparent, but a computer can draw one.' : `It looks like ${LOOK[metal ? 'metal' : clear ? 'clear' : 'plain'][rough < 2 ? 0 : rough < 3 ? 1 : 2]}.`, 'The shape is the same. Only the material has changed.'] }) },
  kbeam: { read: ({ kind }) => ({ text: [LIGHT[kind]] }) },
  klights: { read({ key, fill, back }) {
    const n = key + fill + back; if (!n) return { text: ['No lights, so the camera sees almost nothing.', 'Start with the key light.'] };
    if (n === 3) return { text: ['This is three point lighting.', 'The shape is clear, the shadows are soft and the edge is bright.'] };
    return { text: [key ? 'The key light is the main light.' : 'The main light is missing.', fill && key ? 'The fill light lifts the shadows on the other side.' : back && key ? 'The back light separates the dragon from the background.' : key ? 'One side is still dark.' : fill && back ? 'The shape is hard to see.' : fill ? 'The fill light alone is weak.' : 'The back light alone shows only an edge.'] };
  } },
  kcam: { read: ({ high, lens }) => ({ text: [SHOT[high], lens === 'wide' ? 'A short focal length shows more of the scene.' : 'A long focal length shows less, so the dragon fills the picture.'] }) },
  kkeys: { read: ({ f, ease }) => ({ text: [f === 1 || f === 48 ? `Frame ${f} is a keyframe. The animator sets it.` : `Frame ${f} is one of the 46 frames that the software makes.`, ease ? 'Easing: it starts and stops gradually.' : 'No easing: it moves at a constant speed.'] }) },
  kmove: { read(st) { const on = Object.keys(LIFE).filter(q => st[q]); return { text: [on.length ? title(listed(on.map(q => LIFE[q]))) + (on.length > 1 ? ' are on.' : ' is on.') : 'Nothing is on yet.', ['The jump looks like a machine.', 'It looks a little more real.', 'It looks more real.', 'Nearly there.', 'Now the jump looks alive.'][on.length]] }; } },
  kfarm: { read({ n }) { const h = FARM.hours(n), t = h >= 24 ? (h === 24 ? '1 day' : `${h / 24} days`) : h === 1 ? '1 hour' : `${h} hours`; return { text: ['One minute of film is 1440 frames. At 30 minutes each, that is 720 hours of work.', n === 1 ? `One computer needs ${t}.` : `${n} computers share the work and need ${t}.`] }; } },
  kmeet: { read: ({ use }) => ({ text: [`It learned from ${MEET[use][0]}.`, `Now it can ${MEET[use][1]}.`] }) },
  kbias: { read({ pears }) { const r = trained(pears), n = q => r[q].filter(Boolean).length; return { text: [`It names ${n('apples')} of 10 apples and ${n('pears')} of 10 pears correctly.`, pears < 6 ? 'It has seen few pears, so it is bad at pears.' : pears < 10 ? 'With more pears to learn from, it makes fewer mistakes.' : 'With equal training data it is good at both.'] }; } },
  kblame: { read: ({ who }) => ({ text: BLAME[who] }) },
  knext: { read({ first, n }) {
    const o = write(first, n); if (n > 4) return { text: [`“${o.join(' ')}.”`, first === 'Canberra' ? 'It is true, but the machine only counted words.' : 'It sounds sure, but it is false.'] };
    const a = after(o[o.length - 1]), t = c => (c === 1 ? 'once' : c === 2 ? 'twice' : `${c} times`); return { text: [`After “${o[o.length - 1]}” it has seen ${a.map(([w, c]) => `“${w}” ${t(c)}`).join(', ').replace(/, ([^,]*)$/, ' and $1')}.`, a.length > 1 ? `It chooses “${a[0][0]}”, the one it has seen most.` : `So it chooses “${a[0][0]}”.`] };
  } },
  kfour: { read(st) { const n = FOUR.filter(q => st[q]).length; return { text: [`${n} of 4 questions answered.`, n < 4 ? 'The argument does not stand up yet.' : 'Now it is an argument and not just an opinion.'] }; } },
  kreq: { tidy: fresh('req', 'do'), read(st) {
    const [, ok, why] = REQS[st.req]; if (!st.do) return { text: ['Could you test this requirement?', 'Choose one.'] };
    return { text: [(st.do === 'test') === ok ? (ok ? 'Yes, it can be tested.' : 'Yes, it is too vague to test.') : 'Look again.', (st.do === 'test') === ok ? why : 'Think about how you would check it.'] };
  } },
  kui: { read: ({ p, v }) => ({ text: UI[p][v] }) },
  kaccess: { read(st) { const all = Object.keys(EASE), off = all.find(q => !st[q]); return { text: [`${all.filter(q => st[q]).length} of 5 changes made.`, off ? EASE[off] : 'Now many more people can use the app.'] }; } },
  kage: { read({ v, bug }) {
    const t = AGES[v], want = teen(v), got = teen(v, bug), why = { normal: 'It is a typical value.', boundary: 'It is right at the edge of what is allowed.', erroneous: v === 'ten' ? 'It is not a number.' : 'It is outside the range.' };
    return { text: [`${v} is ${t} data. ${why[t]}`, want === got ? (bug ? 'This test passes, so it does not find the mistake in the code.' : `The app ${got ? 'accepts' : 'rejects'} it, so this test passes.`) : 'The app rejects it by mistake. This test found the mistake.'] };
  } },
  kmark: { read: ({ typed }) => ({ text: whole(typed) ? [`get_valid_mark returns ${+typed}.`, `grade_for then returns ${level(+typed)}.`] : [`${typed} is not a whole number from 0 to 100.`, 'get_valid_mark asks again and returns nothing yet.'] }) },
  kops: { read: ({ op }) => ({ text: LISTOPS[op].say }) },
  kboard: { read({ g, r, c }) {
    const G = GRIDS[g], R = G.length, W = G[0].length, upto = q => [...Array(q).keys()].join(', ').replace(/, (\d)$/, ' and $1');
    if (r >= R) return { text: [`Python stops with an IndexError. There is no row ${r}.`, `The rows are ${upto(R)}.`] }; if (c >= W) return { text: [`Python stops with an IndexError. There is no column ${c}.`, `The columns are ${upto(W)}.`] };
    return { text: [`${g}[${r}][${c}] is "${G[r][c]}".`, `Go to row ${r} first, then along to column ${c}.`] };
  } },
  kdict: { read: ({ op }) => ({ text: DICT[op].say }) },
  kfile: { read: ({ mode }) => ({ text: MODES[mode].say }) },
  kfit: { read(st) {
    const { bits, left } = fit(st.num, st.at), p = 128 >> (st.at - 1), before = st.at ? left + (bits[st.at - 1] ? p : 0) : 0;
    if (!st.at) return { text: [`Make ${st.num} from the place values.`, 'Start with the biggest one, 128.'] };
    return { text: [bits[st.at - 1] ? `${p} fits into ${before}. Write 1 and ${left ? `${left} is left` : 'nothing is left'}.` : before ? `${p} does not fit into ${before}. Write 0.` : `Nothing is left, so write 0 for ${p}.`, st.at < 8 ? `So far: ${bits.join('')}.` : `${st.num} in binary is ${bits.join('')}.`] };
  } },
  kpaint: { read: ({ r, g, b }) => ({ text: [`The code ${hex(r)}${hex(g)}${hex(b)} has 6 digits. In binary it has 24.`, r === g && g === b ? 'Equal amounts make black, grey or white.' : 'FF is the most of a colour and 00 is none of it.'] }) },
  khex: { read(st) { const a = nibble(st, 'h'), b = nibble(st, 'l'), h = hex(a * 16 + b), w = v => v > 9 ? `${v} is ${hex(v)[1]}` : `${v} stays ${v}`; return { text: [`${w(a)} and ${w(b)}, so ${bin(a, 4)} ${bin(b, 4)} is ${h}.`, `In denary: ${a} × 16 + ${b} = ${a * 16 + b}.`] }; } },
  krule: { read(st) { const a = +!!st.a, b = +!!st.b, c = +!!st.c, t = a + b + c; return { text: [`${a} + ${b}${c ? ' + 1' : ''} = ${t}`, t < 2 ? `Write ${t}.` : `${t} in binary is ${bin(t, 2)}, so write ${t % 2} and carry 1.`] }; } },
  kadd: { read(st) {
    const [p, q] = SUMS[st.sum], { a, b, c, s } = adding(p, q), i = 8 - st.done; if (!st.done) return { text: ['Start with the column on the right.', 'Work from right to left.'] };
    const t = a[i] + b[i] + c[i + 1], now = `${a[i]} + ${b[i]}${c[i + 1] ? ' + 1 carried' : ''}: write ${t % 2}${t > 1 ? ' and carry 1' : ''}.`; return { text: [now, st.done < 8 ? `${8 - st.done} column${st.done < 7 ? 's' : ''} to go.` : `The answer is ${s.join('')}, which is ${p + q}.`] };
  } },
  kunit: { read(st) { const v = FILES[st.file] / 1000 ** st.unit, u = UNITS[st.unit]; return { text: [`${full(v)} ${u}`, v >= 1000 ? 'Still a long number. Divide by 1000 again.' : v >= 1 ? 'This is the easiest way to write it.' : 'Too far. The number is now less than 1.'] }; } },
  kchar: { tidy(st) { st.ch = [...String(st.ch)].pop() || 'A'; }, read(st) { const v = st.ch.codePointAt(0), k = utf8(st.ch).length, name = st.ch === ' ' ? 'A space' : /[0-9]/.test(st.ch) ? `The character ${st.ch}` : st.ch; return { text: [`${name} has the number ${n(v)}.`, k === 1 ? 'It is in ASCII, so it is stored in 1 byte.' : `It is not in ASCII, so it is stored in ${k} bytes.`] }; } },
  kpic: { read({ w, d }) { const h = w * .8, bits = w * h * d; return { text: [`${w} × ${h} × ${d} = ${n(bits)} bits`, `Divide by 8 to get ${n(bits / 8)} bytes, which is ${size(bits / 8)}.`] }; } },
  kmeta: { read: ({ w }) => ({ text: w === 8 ? ['With a width of 8 every row starts in the right place.', 'Now you can see the picture.'] : [`With a width of ${w} the rows start in the wrong place.`, 'The pixels are the same. Only the metadata is wrong.'] }) },
  kclip: { read({ rate, d, s }) { const bits = rate * d * s; return { text: [`${n(rate)} × ${d} × ${s} = ${n(bits)} bits`, `Divide by 8 to get ${n(bits / 8)} bytes, which is ${size(bits / 8)}.`] }; } },
  kprotect: { read({ act }) { const [ok, rule, why] = PROTECT[act]; return { text: [`This ${ok ? 'follows' : 'breaks'} the rule: ${rule.toLowerCase()}.`, why] }; } },
  kcopy: { read({ pic }) { const [ok, a, b] = COPY[pic]; return { text: [`${ok ? 'Yes' : 'No'}. ${a}`, b] }; } },
  klaw: { tidy: fresh('story', 'a'), read(st) { const [law, , why] = CASES[st.story]; if (!st.a) return { text: ['Read the story.', 'Which law is it about?'] }; return { text: st.a === law ? [`Yes, the ${LAWS[law]}.`, why] : ['Not that law.', 'Think about what was taken, used or asked for.'] }; } },
  ktrack: { read(st) { const n = Object.keys(TRACK).filter(q => st[q]).length; return { text: n ? [`The service now knows ${n} thing${n > 1 ? 's' : ''} about you.`, n > 2 ? 'Together they say far more than one of them alone.' : 'Add more and watch the profile grow.'] : ['The profile is empty.', 'The service knows nothing about you yet.'] }; } },
  kcookie: { read: ({ pick }) => ({ text: pick === 'all' ? ['A tracking cookie follows you from site to site.', 'One company now knows all three visits.'] : ['Only the necessary cookie is stored.', 'The shop still remembers your basket, but nobody follows you.'] }) },
  kethics: { tidy: fresh('ask', 'say'), read(st) { const [, y, n] = ETHICS[st.ask]; return { text: !st.say ? ['Both sides have a good reason.', 'Which one matters more to you?'] : [`Your reason: ${(st.say === 'yes' ? y : n).replace(/^./, c => c.toLowerCase())}.`, `Someone else could say: ${(st.say === 'yes' ? n : y).replace(/^./, c => c.toLowerCase())}.`] }; } },
  kdivide: { read(st) { const [a, b] = LACKS[st.who]; return { text: st.who === 'none' ? [a, b] : [a, st.phone ? 'The telephone line lets them book another way.' : `${b} They cannot book.`] }; } },
  kwaste: { read({ y }) { const n = 12 / y; return { text: [`Keep each phone for ${y} years and you use ${n} phones in 12 years.`, n > 2 ? 'Each one needs metals from mines and later becomes waste.' : 'Fewer phones means less mining and less waste.'] }; } },
  ktag: { read: ({ tag }) => ({ text: TAGS[tag].slice(1) }) },
  knest: { tidy: fresh('post', 'do'), read(st) { const q = NEST[st.post]; if (!st.do) return { text: ['Look at the tags.', 'Is this HTML right or wrong?'] }; return { text: [(st.do === 'right') === q.right ? 'Yes, you are correct.' : `Look again. It is ${q.right ? 'right' : 'wrong'}.`, q.why] }; } },
  kcss: { read(st) { const n = ['bg', 'col', 'mid', 'hi'].filter(q => st[q]).length; return { text: n ? [`${n} CSS rule${n > 1 ? 's are' : ' is'} switched on.`, 'The HTML has not changed, only the look.'] : ['With no CSS, the page looks plain.', 'The structure is all there.'] }; } },
  kselect: { read: ({ s }) => ({ text: { p: ['p selects every paragraph.', 'There are 3 on this page.'], '.highlight': ['The dot means a class.', '2 elements share it, and they are different kinds of element.'], '#header': ['The hash means an id.', 'Only 1 element on the page can have it.'] }[s] }) },
  kbox: { read: ({ p, m }) => ({ text: [p ? `Padding of ${p}px makes space inside the box.` : 'There is no padding, so the words touch the edge.', m ? `Margin of ${m}px pushes the other boxes away.` : 'There is no margin, so the boxes touch.'] }) },
  kalt: { read({ alt, see }) { return { text: see === 'picture' ? [alt === 'none' ? 'You can see the picture, but the code has no alt text.' : 'You can see the picture. The alt text waits in the code.', 'Now try it without the picture.'] : see === 'broken' ? { none: ['The picture is missing and nothing explains it.', 'Nobody knows what it was.'], short: ['It only says image.', 'That does not tell you what the picture shows.'], good: ['The words take the place of the picture.', 'You still know what it showed.'] }[alt] : { none: ['With no alt text, it may read out the file name.', 'That does not describe the picture.'], short: ['It says image twice.', 'The listener learns nothing new.'], good: ['The listener knows what the picture shows.', 'This is good alt text.'] }[alt] }; } },
  kcontrast: { read({ t, b }) { const r = Math.floor(contrast(INKS[t], PAPER[b]) * 10) / 10; return { text: [`The contrast is ${r} to 1.`, r === 1 ? 'The words are invisible.' : r >= 4.5 ? 'That is at least 4.5 to 1, so most people can read it.' : 'That is under 4.5 to 1, so many people will struggle.'] }; } },
  kclicks: { read(st) { const n = route(st).length - 1; return { text: [`${st.page} is ${n} click${n > 1 ? 's' : ''} from the home page.`, st.site === 'tree' ? 'No page is more than 2 clicks away.' : 'Visitors must open every page on the way.'] }; } },
  khard: { read: ({ d }) => ({ text: HARD[d] }) },
  kstar: { read: ({ n: k, cut }) => ({ text: cut === 'cable' ? ['Only computer 2 is cut off.', `The other ${k - 1} still work.`] : cut === 'switch' ? ['The switch is broken, so every computer is cut off.', 'All the data goes through the switch.'] : [`${k} computers need ${k} cables.`, 'Each one has its own cable to the switch.'] }) },
  kwifi: { read(st) { const q = signal(st); return { text: st.link === 'wired' ? ['A cable is fast and steady.', 'Distance and walls make no difference here, but the computer cannot move.'] : [q.word + '.', st.far && st.wall ? 'The distance and the wall both make it weaker.' : st.wall ? 'The wall makes it a little weaker.' : st.far ? 'The signal gets weaker as you move away.' : 'You are close, with nothing in the way.'] }; } },
  kpacket: { read: ({ part }) => ({ text: PACKET[part] }) },
  khttps: { read: ({ p }) => ({ text: p === 'https' ? ['The message is encrypted before it is sent.', 'The spy can still intercept it, but cannot read it.'] : ['The message is sent just as it is.', 'The spy can intercept it and read it.'] }) },
  kthreat: { tidy: fresh('story', 'a'), read(st) { const [n, , how] = THREAT[st.story]; if (!st.a) return { text: ['Read the story.', 'Which threat is it?'] }; return { text: st.a === n ? ['Yes, that is right.', how] : ['Not that one.', 'Read the story again.'] }; } },
  kdefend: { read(st) { const a = DEFEND[st.att], g = a.help[st.def]; return { text: g ? [g === 2 ? 'Yes, this is the best choice.' : 'Yes, this helps too.', a.why[st.def]] : ['That does not help here.', 'Try another defence.'] }; } },
  kcell: { read: ({ t }) => ({ text: [`The cell shows ${CELLS[t][0]}.`, CELLS[t][1]] }) },
  kref: { read: ({ p }) => ({ text: p === 45 ? ['Both show £9.', 'Now change the price.'] : [`B2 is now £${p}, so the cell reference shows £${p * .2}.`, 'The typed number still shows £9, which is wrong.'] }) },
  ksum: { read: ({ f }) => ({ text: [`${f} gives ${RANGE[f][0]}.`, RANGE[f][2]] }) },
  kif: { read({ m, how }) { const two = how === 'two', r = passed(m, two); return { text: [two ? (m >= 70 ? `${m} is 70 or more, so the second test is not needed.` : m >= 50 ? `${m} is not 70 or more, but it is 50 or more.` : `${m} is less than 50, so both tests say No.`) : m >= 50 ? `${m} is 50 or more, so the test says Yes.` : `${m} is less than 50, so the test says No.`, `The cell shows ${r}.`] }; } },
  kdollar: { read: ({ ref }) => ({ text: ref === 'E1' ? ['E1 becomes E2, then E3, and those cells are empty.', 'The tax for the book and the bag is wrong.'] : ['The dollar signs lock the reference.', 'Every row uses the 0.2 in E1, so the tax is right.'] }) },
  kmixed: { read({ c }) { const r = +c[1] - 1, q = 'ABCDE'.indexOf(c[0]); return { text: [`${c} holds =$A${c[1]}*${c[0]}$1, which is ${r} × ${q} = ${r * q}.`, '$A always looks in column A, and $1 always looks in row 1.'] }; } },
  kmodel: { read(st) { const r = trip(st); return { text: [`Money in is £${r.in} and money out is £${r.out}.`, r.left > 0 ? `There is £${r.left} left over.` : r.left ? `The trip is £${-r.left} short.` : 'The trip pays for itself exactly.'] }; } },
  kchart: { read: ({ c }) => ({ text: { bar: ['A bar chart compares separate categories.', 'The tallest bar is easy to see.'], line: ['A line graph shows change over time.', 'The line shows the plant growing from week to week.'], pie: ['A pie chart shows parts of one whole.', 'It works best with only 3 or 4 slices.'], scatter: ['A scatter graph shows whether two things are related.', 'Each dot is one pupil.'] }[c] }) },
  krange: { read({ r }) { const l = rangeOf(RANGES[r]); return { text: [`i is ${l.join(', ')}.`, `The loop runs ${l.length} times, and i never reaches ${RANGES[r][1]}.`] }; } },
  kforever: { read: ({ fix }) => ({ text: fix ? ['count goes up by 1 each time: 1, 2, 3, 4.', '4 is not less than 4, so the loop stops.'] : ['count is always 1, so the condition is always true.', 'This is an infinite loop.'] }) },
  kwhich: { tidy: fresh('job', 'loop'), read(st) {
    const [t, home, why] = WHICH[st.job]; if (!st.loop) return { text: [t.replace('|', ' ') + '.', 'Which loop fits?'] };
    return { text: [st.loop === home ? `Yes, use a ${home} loop.` : 'Think again.', st.loop === home ? why : 'Do you know how many times before you start?'] };
  } },
  klist: { read: ({ i }) => ({ text: i > 4 ? ['There is no index 5, so the program stops with an error.', '5 items use the indexes 0 to 4.'] : [`scores[${i}] is ${SCORES[i]}.`, ['The first item is always at index 0.', 'This is the second item, because counting starts at 0.', 'This is the third item, because counting starts at 0.', 'This is the fourth item, because counting starts at 0.', 'This is the last item.'][i]] }) },
  kfunc: { read: ({ fn }) => ({ text: [`The output is ${BUILTIN[fn][0]}.`, BUILTIN[fn][1]] }) },
  karea: { read: ({ w, h }) => ({ text: [`The arguments are ${w} and ${h}, so width is ${w} and height is ${h}.`, `The function returns ${w} × ${h} = ${w * h}.`] }) },
  kvalid: { read({ val }) {
    const bad = VALID[val]; if (bad < 0) return { text: [`${val} passes all three checks.`, val === 120 || val === '120' ? '120 is on the edge, and it is allowed.' : 'The program can use it.'] };
    return { text: [['Nothing was typed.', 'hello is not a whole number.', '200 is not between 0 and 120.'][bad], `The ${['presence', 'type', 'range'][bad]} check stops it, so the program asks again.`] };
  } },
  kfire: { read(st) {
    const gone = Object.keys(MAPS).find(q => MAPS[q][0] && !st[q]), extra = Object.keys(MAPS).filter(q => !MAPS[q][0] && st[q]);
    if (gone) return { text: ['You left out something that matters.', MAPS[gone][1]] };
    if (extra.length) return { text: [extra.length === 1 ? 'There is still 1 thing to leave out.' : `There are still ${extra.length} things to leave out.`, MAPS[extra[0]][1]] };
    return { text: ['That is abstraction.', 'The map shows only what a fire drill needs.'] };
  } },
  korder: { tidy(st) { const k = ['a', 'b', 'c', 'd'], i = +st.swap - 1; if (st.a === undefined) Object.assign(st, { a: 1, b: 0, c: 3, d: 2 }); else if (i >= 0) [st[k[i]], st[k[i + 1]]] = [st[k[i + 1]], st[k[i]]]; st.swap = 0; }, read(st) {
    const o = [st.a, st.b, st.c, st.d], bad = o.findIndex((q, i) => q !== i);
    return { text: bad < 0 ? ['The order is right, so you get toast.', 'An algorithm is clear steps in the right order.'] : [`Step ${bad + 1} is in the wrong place.`, TOAST[bad][1]] };
  } },
  keven: { read({ num }) { const r = num % 2; return { text: [`${num} divided by 2 leaves a remainder of ${r}, so ${num} MOD 2 = ${r}.`, r ? 'The answer is No, so the output is Odd.' : 'The answer is Yes, so the output is Even.'] }; } },
  kdata: { tidy: fresh('val', 'kind'), read(st) {
    if (!st.kind) return { text: [`The value is ${st.val}. What kind of test data is it?`, 'Choose one.'] };
    const t = TEST[st.val], why = { normal: 'It is a typical value that should work.', boundary: 'It is right at the edge of what is allowed.', erroneous: /"/.test(st.val) ? 'It is text, and an age must be a number.' : 'It is outside the range, so it must be rejected.' };
    return { text: [t === st.kind ? `Yes, ${st.val} is ${t} data.` : `Not ${st.kind}.`, t === st.kind ? why[t] : /"/.test(st.val) ? 'Could an age ever look like that?' : 'Compare it with 0 and 120.'] };
  } },
  kshare: { tidy: fresh('post', 'do'), read(st) {
    const [t, home, why] = SHARE[st.post]; if (!st.do) return { text: [`“${t}”`, 'Fine to share, or private?'] };
    return { text: [st.do === home ? 'Yes.' : 'Think again.', why] };
  } },
  kphish: { read: ({ sign }) => ({ text: SIGNS[sign] }) },
  kpass: { read(st) {
    const sec = ways(st) / GUESSES, t = longTime(sec); return { text: [`A fast computer could try every one in ${t}.`, sec < 86400 ? 'That is far too weak.' : sec < 31557600 * 100 ? 'Better, but make it longer.' : 'Strong, if you use it for one account and never share it.'] };
  } },
  kclaim: { read(st) {
    const c = CLAIMS[st.claim].checks, asked = ['who', 'else', 'when', 'proof', 'feel'].map((q, i) => st[q] && c[i]).filter(Boolean), bad = asked.filter(([ok]) => !ok).length;
    if (!asked.length) return { text: ['Nothing is checked yet.', 'Press a question.'] };
    return { text: [asked.length === 5 ? 'You have asked all 5 questions.' : `You have asked ${asked.length} of 5 questions.`, asked.length < 5 ? 'Keep checking before you decide.' : bad ? 'It fails every check, so do not share it.' : 'It passes every check, so you can trust it.'] };
  } },
  kzoom: { read: ({ zoom }) => ({ text: zoom === 1 ? ['At normal size they look almost the same.', 'Zoom in to see the difference.'] : [`${zoom} times bigger: the bitmap shows its square pixels.`, 'The vector is drawn again from its instructions, so it stays sharp.'] }) },
  kcombine: { read: ({ op }) => ({ text: { union: ['Union merges the two circles into one shape.', 'Nothing is lost.'], difference: ['Difference cuts the top circle out of the one beneath.', 'That leaves a crescent moon.'], intersection: ['Intersection keeps only the part where they overlap.', 'The rest has gone.'], exclusion: ['Exclusion keeps everything except the overlap.', 'The middle is a hole.'] }[op] }) },
  klogo: { read: ({ size, one }) => ({ text: [size > 100 ? `At ${size} pixels wide there is room for detail.` : size > 20 ? `At ${size} pixels wide the small words are hard to read.` : 'This is the size of the picture on a browser tab.', one ? 'In one colour the simple logo still works. The detailed one is a blob.' : size > 100 ? 'Now make them smaller.' : 'The simple logo is still easy to recognise.'] }) },
  kpc: { read: ({ part }) => ({ text: [PARTS[part][1], PARTS[part][2]] }) },
  kspeed: { read(st) {
    return { text: [`The clock ticks ${n(st.ghz)} billion times every second.`, st.cores === 1 ? 'One core works on one thing at a time.' : st.split ? `${st.cores} cores work on ${st.cores} things at once.` : `The program uses 1 core, so the other ${st.cores - 1 === 1 ? 'one waits' : st.cores - 1 + ' wait'}.`] };
  } },
  kbits: { read(st) {
    const v = bitsOf(st), on = PLACES.filter(p => st['b' + p]), gap = st.goal - v;
    return { text: [on.length ? `${on.join(' + ')}${on.length > 1 ? ' = ' + v : ''}` : 'Every switch is off, so the number is 0.', gap === 0 ? `Yes. ${v.toString(2).padStart(8, '0')} is ${v}.` : gap > 0 ? `You need ${gap} more.` : `That is ${-gap} too many.`] };
  } },
  kimage: { read: ({ res, depth }) => ({ text: [`${res} × ${res} = ${n(res * res)} pixels, with ${depth === 24 ? 'over 16 million' : 2 ** depth} colours to choose from.`, `The file stores ${n(res * res * depth)} bits.`] }) },
  ksound: { read: ({ rate }) => ({ text: [`The wave is measured ${rate} times.`, rate < 12 ? 'The steps do not follow the wave closely.' : rate < 40 ? 'The steps follow the wave better, and the file is bigger.' : 'The steps are close to the real wave, and the file is the biggest.'] }) },
  type: { tidy: fresh('val', 'ty'), read(st) {
    if (!st.ty) return { text: [`The value is ${st.val}. What type is it?`, 'Choose one.'] };
    const t = TYPES[st.val]; return t === st.ty ? { text: [`Yes. ${st.val} is ${/^[aeiou]/.test(t) ? 'an' : 'a'} ${t}.`, `It is ${TYPED[t]}.`] } : { text: [`Not ${st.ty}.`, /"/.test(st.val) ? 'Look at the quotation marks.' : t === 'bool' ? 'It can only be True or False.' : 'Is there a decimal point?'] };
  } },
  grade: { read({ mark, order }) {
    const r = grade(mark, order), [v] = GATES[order][r.i] || []; if (r.i === 3) return { text: [`${mark} is below 30, so no condition is true.`, 'Python runs the else line.'] };
    return { text: [`${mark} >= ${v} is true, so Python prints ${r.word}.`, r.right ? 'Then it skips the rest.' : 'Python stopped at the first true condition. A high mark got the wrong message.'] };
  } },
  error: { read: ({ err, fix }) => ({ text: fix ? ['Fixed. The program runs.', ERRORS[err].why] : [ERRORS[err].msg.split(':')[0] + '. Look at the red part.', 'Say the repair out loud, then press Fix it.'] }) },
  path: { read(st) {
    const [x, z] = stepsFor(st)[3].to, last = st.b4 === 'move';
    if (x === 2 && z === 1 && last) return { text: ['Pixel reaches the star.', 'Right blocks, right order.'] };
    return { text: [x || z ? `Pixel stops ${[side(x, 'right', 'left'), side(z, 'down', 'up')].filter(Boolean).join(' and ')} from the start.` : 'Pixel is back at the start.', 'The star is 2 right and 1 down.'] };
  } },
  fork: { read({ score: v }) { return { text: v > 10 ? [`${v} > 10 is true, so Pixel says You win!`, 'The else path is skipped.'] : [`${v} > 10 is false, so Pixel says Keep going.`, v === 10 ? '10 is not greater than 10.' : 'The first path is skipped.'] }; } },
  shape: { read({ sides: n, turn: t }) {
    const all = n * t, sum = `${n} turns of ${t} make ${all} degrees.`;
    return { text: [sum, all === 360 ? `That is a full turn, so the ${SHAPE[n]} is closed.` : all < 360 ? 'That is less than a full turn, so there is a gap.' : 'That is more than a full turn, so Pixel goes over old lines.'] };
  } },
  event: { tidy(st) { st.did ||= ''; st.n ||= 0; if (st.act) { st.did = st.act; st.n++; st.act = 0; } }, read: ({ did }) => ({ text: did ? [EVENTS[did], 'The other three keep waiting.'] : ['All four scripts are waiting.', 'Choose an event.'] }) },
  sortjob: { tidy: fresh('dev', 'job'), read(st) {
    const d = JOBS[st.dev], the = 'The ' + st.dev;
    if (!st.job) return { text: [`What job does the ${st.dev} do?`, 'Choose one.'] };
    return d.jobs.includes(st.job) ? { text: [`Yes. ${the} is ${st.job === 'Process' ? 'for processing' : st.job.toLowerCase()}.`, d.why] } : { text: [`Not ${st.job.toLowerCase()}.`, 'Does it bring data in, work on it, send it out or keep it?'] };
  } },
};
