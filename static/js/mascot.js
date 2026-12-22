/* Pixel, the MskProd robot cat. Encouragement, study tips and fun facts.
   Pixel is fully local: no network calls, no tracking, nothing leaves the device. */
(function () {
  "use strict";
  var store = window.MskStore || { get: function (k, f) { return f; }, set: function () {} };

  var FACTS = [
    "Thomas Edison called faults bugs in 1878, so the moth taped into a Harvard logbook in 1947 was a joke on an old word.",
    "Ada Lovelace published what is often called the first computer program in 1843, for a machine that was never built.",
    "According to a well known joke, the two hard things in computer science are cache invalidation, naming things and off by one errors.",
    "Brain, the first virus for IBM PCs, was written in 1986 by two brothers in Lahore who put their real phone number in the code.",
    "Gottfried Leibniz described binary numbers in 1703, about 240 years before the first electronic computers.",
    "The QWERTY keyboard was designed in the 1870s and has never been replaced, a perfect example of a legacy system.",
    "One petabyte is about 500 billion pages of typed text.",
    "The Apollo 11 guidance computer had about 4 KB of RAM, far less than a single photo on your phone.",
    "Grace Hopper pushed for programs written in English words instead of machine code, and her work led to COBOL, which still runs in many banks.",
    "The internet is the network of networks, and the World Wide Web is just one service that runs on it.",
    "Python is named after Monty Python's Flying Circus, not the snake.",
    "A GIF can use only 256 colours at once, which is why old GIFs look grainy.",
    "The first webcam watched a coffee pot in Cambridge, so researchers could check it was full before walking over.",
    "On a million items, bubble sort can take hours where merge sort takes seconds.",
    "Over HTTPS, your device and the server agree a shared secret in the open without ever sending it, using public key cryptography.",
    "The QR code was invented in 1994 to track car parts in a Japanese factory, and it can still be read with up to 30 per cent damaged.",
    "Moore's Law is not a law of physics but an observation Gordon Moore made in 1965 about transistor counts.",
    "A typical smartphone runs more lines of code than the Space Shuttle did.",
    "RAM is volatile, so it loses its contents when the power goes off, and that is the exam answer every time.",
    "The 8 bit byte became standard largely thanks to IBM's System/360 in 1964.",
    "Denary, decimal and base 10 mean the same thing, and exam boards mostly say denary.",
    "A hash function turns any data into a fixed size fingerprint, and changing one character changes the hash completely.",
    "Pygame, first released in 2000, is still one of the quickest ways to make your code draw something.",
    "In 1996, converting a 64 bit number to 16 bits caused an overflow that destroyed the first Ariane 5 rocket.",
    "Compression removes redundancy, so predictable English text shrinks well and truly random data hardly shrinks at all.",
    "Deleting a file usually just removes the pointer to it and marks the space as free, which is why deleted files can often be recovered.",
    "The word algorithm comes from the name of a Persian mathematician who died around 850, whose book also gave us the word algebra.",
    "Vector graphics store instructions, not pixels, so an SVG logo stays sharp on a billboard where a JPEG blurs.",
    "Machine learning models find statistical patterns rather than understanding anything, and knowing that earns marks."
  ];

  var TIPS = [
    "Rereading feels productive, but closing the page and writing what you remember works far better.",
    "Spacing beats cramming: twenty minutes today, in three days and next week beats an hour tonight.",
    "Underline the command word first, because describe, explain, compare and justify all want different things.",
    "Four marks means four separate points, so count yours before you move on.",
    "When a question says explain, give each point a because or a so that.",
    "Revise the topics you avoid, not the ones you enjoy.",
    "Write code by hand sometimes, because many exams test programming on paper.",
    "If a definition takes more than one sentence, compress it until it fits.",
    "Do at least three whole past papers, timed and in one sitting, before the real exam.",
    "Mark your own work against the mark scheme to learn why each point earns a mark.",
    "Draw the diagram, because networks, trees and logic circuits are faster to recall as pictures.",
    "Teach a topic out loud, and the place you stumble is the gap to close.",
    "Keep a mistakes book with one line per error and its fix, and read it on exam morning."
  ];

  var PRAISE = [
    "You turned up and did the work, and that is most of it.",
    "Every topic you finish is one fewer thing to panic about in May.",
    "Nobody starts good at this: they start confused and keep going.",
    "Another one banked, and small sessions add up fast.",
    "You are building the habit, and the habit is what produces the grade."
  ];

  var facts = FACTS.slice(), tips = TIPS.slice();
  function pull(pool, source) {
    if (!pool.length) { Array.prototype.push.apply(pool, source); }
    var i = Math.floor(Math.random() * pool.length);
    return pool.splice(i, 1)[0];
  }

  var btn = document.getElementById("mascotBtn");
  var bubble = document.getElementById("mascotBubble");
  if (!btn || !bubble) return;
  var titleEl = bubble.querySelector("[data-bubble-title]");
  var textEl = bubble.querySelector("[data-bubble-text]");
  var hideTimer = null;

  function say(text, title, sticky) {
    if (hideTimer) { clearTimeout(hideTimer); hideTimer = null; }
    titleEl.textContent = title || "Pixel says";
    textEl.textContent = text;
    bubble.hidden = false;
    btn.classList.add("is-talking");
    btn.setAttribute("aria-expanded", "true");
    var ping = btn.querySelector(".mascot-ping");
    if (ping) ping.remove();
    setTimeout(function () { btn.classList.remove("is-talking"); }, 2400);
    if (!sticky) hideTimer = setTimeout(hide, 16000);
  }
  function hide() {
    bubble.hidden = true;
    btn.setAttribute("aria-expanded", "false");
    if (hideTimer) { clearTimeout(hideTimer); hideTimer = null; }
  }
  window.MskCat = { say: say, hide: hide };

  var modes = [
    function () { say(pull(facts, FACTS), "Fun fact"); },
    function () { say(pull(tips, TIPS), "Revision tip"); },
    function () { say(PRAISE[Math.floor(Math.random() * PRAISE.length)], "Pixel says"); }
  ];
  var modeIx = 0;
  function next() { modes[modeIx % modes.length](); modeIx++; }

  btn.addEventListener("click", function () {
    if (!bubble.hidden) { hide(); return; }
    next();
  });
  bubble.addEventListener("click", function (e) {
    if (e.target.closest(".bubble-close")) { hide(); return; }
    var act = e.target.closest("[data-cat]");
    if (!act) return;
    var kind = act.getAttribute("data-cat");
    if (kind === "fact") say(pull(facts, FACTS), "Fun fact");
    else if (kind === "tip") say(pull(tips, TIPS), "Revision tip");
    else if (kind === "quiet") { store.set("mascot", { quiet: Date.now() }); say("Understood. I will stay out of the way. Tap me any time you want a fact or a nudge.", "Pixel says"); }
  });

  /* Pixel does not speak first. He used to open a bubble on every page load,
     a second and a half in, which landed on top of the thing the reader had
     just started reading. He is still there to tap for a fact or a tip; he
     simply waits to be asked. */
  var pref = store.get("mascot", {});
  if (!(pref.quiet && (Date.now() - pref.quiet) < 86400000)) {
    var ping = document.createElement("span");
    ping.className = "mascot-ping";
    btn.appendChild(ping);
  }
})();
