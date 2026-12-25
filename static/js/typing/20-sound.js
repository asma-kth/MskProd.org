/* Typing Expert: sound, made on the spot so there is nothing to download.

   "keys" is a soft click for each key. "tune" turns typing into music: every
   right key plays the next note, so an even rhythm sounds like a song and a
   mistake is a missed beat. Sound is off until a student asks for it. */
var CHORDS = {
  isles: { root: 60, wave: "triangle", list: [[0, 4, 7, 12, 16, 12, 7, 4], [7, 11, 14, 19, 14, 11, 7, 2], [9, 12, 16, 21, 16, 12, 9, 4], [5, 9, 12, 17, 21, 17, 12, 9]] },
  city: { root: 57, wave: "sawtooth", list: [[0, 3, 7, 10, 15, 10, 7, 3], [5, 8, 12, 15, 20, 15, 12, 8], [8, 12, 15, 19, 24, 19, 15, 12], [7, 10, 14, 17, 22, 17, 14, 10]] },
  space: { root: 62, wave: "sine", list: [[0, 7, 14, 16, 19, 16, 14, 7], [-3, 4, 11, 16, 19, 16, 11, 4], [2, 9, 14, 18, 21, 18, 14, 9], [-5, 2, 11, 14, 19, 14, 11, 2]] }
};
function Sound(mode, voice) {
  var ctx = null, out = null, echo = null, noise = null, step = 0, world = "isles", self = this;
  function ready() {
    if (mode() === "off") return false;
    if (!ctx) {
      var A = window.AudioContext || window.webkitAudioContext;
      if (!A) return false;
      try { ctx = new A(); } catch (e) { return false; }
      out = ctx.createDynamicsCompressor(); var v = ctx.createGain(); v.gain.value = 0.55; out.connect(v); v.connect(ctx.destination);
      echo = ctx.createDelay(1); echo.delayTime.value = 0.27; var g = ctx.createGain(); g.gain.value = 0.28; echo.connect(g); g.connect(echo); g.connect(out);
      noise = ctx.createBuffer(1, ctx.sampleRate * 0.4, ctx.sampleRate); var d = noise.getChannelData(0); for (var i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    }
    if (ctx.state === "suspended") ctx.resume();
    return true;
  }
  function tone(f, at, len, vol, wave, to, wet) {
    var t = ctx.currentTime + at, o = ctx.createOscillator(), g = ctx.createGain(), low = ctx.createBiquadFilter();
    o.type = wave || "sine"; o.frequency.setValueAtTime(f, t); if (to) o.frequency.exponentialRampToValueAtTime(to, t + len);
    low.type = "lowpass"; low.frequency.value = wave === "sawtooth" ? 1500 : 5200;
    g.gain.setValueAtTime(0.0001, t); g.gain.exponentialRampToValueAtTime(vol, t + 0.008); g.gain.exponentialRampToValueAtTime(0.0001, t + len);
    o.connect(low); low.connect(g); g.connect(out); if (wet) g.connect(echo); o.start(t); o.stop(t + len + 0.03);
  }
  function hiss(at, len, vol, from, to) {
    var t = ctx.currentTime + at, s = ctx.createBufferSource(), f = ctx.createBiquadFilter(), g = ctx.createGain();
    s.buffer = noise; f.type = "bandpass"; f.Q.value = 0.9; f.frequency.setValueAtTime(from, t); if (to) f.frequency.exponentialRampToValueAtTime(to, t + len);
    g.gain.setValueAtTime(vol, t); g.gain.exponentialRampToValueAtTime(0.0001, t + len); s.connect(f); f.connect(g); g.connect(out); s.start(t, Math.random() * 0.2, len + 0.02);
  }
  function note(n) { return 440 * Math.pow(2, (n - 69) / 12); }
  function safe(fn) { return function (a, b) { if (!ready()) return; try { fn(a, b); } catch (e) { /* sound is a nicety */ } }; }
  self.world = function (id) { world = CHORDS[id] ? id : "isles"; };
  self.restart = function () { step = 0; };
  self.key = safe(function (space) {
    var k = 0.92 + Math.random() * 0.16;
    hiss(0, 0.035, 0.16, (space ? 1300 : 2600) * k); tone((space ? 120 : 190) * k, 0, 0.06, 0.13, "sine", (space ? 70 : 110) * k);
    if (mode() === "tune") {
      var c = CHORDS[world], chord = c.list[Math.floor(step / 16) % c.list.length], n = c.root + chord[step % 8];
      tone(note(n), 0, 0.42, 0.15, c.wave, 0, true); if (step % 8 === 0) tone(note(c.root - 12 + chord[0]), 0, 0.9, 0.13, "triangle"); step++;
    }
  });
  self.bad = safe(function () { tone(150, 0, 0.13, 0.2, "triangle", 92); });
  self.tick = safe(function (strong) { tone(strong ? 1500 : 1050, 0, 0.035, strong ? 0.12 : 0.07, "square"); });
  self.gate = safe(function () { [72, 79, 84].forEach(function (n, i) { tone(note(n), i * 0.06, 0.4, 0.12, "triangle", 0, true); }); });
  self.star = safe(function (i) { tone(note(72 + [0, 4, 7][i % 3]), 0, 0.6, 0.2, "triangle", 0, true); tone(note(84 + [0, 4, 7][i % 3]), 0.02, 0.5, 0.08, "sine"); });
  self.win = safe(function () { [60, 64, 67, 72, 76, 79, 84].forEach(function (n, i) { tone(note(n), i * 0.075, 0.7, 0.13, "triangle", 0, true); }); });
  self.soft = safe(function () { [64, 60].forEach(function (n, i) { tone(note(n), i * 0.14, 0.4, 0.13, "triangle"); }); });
  self.zap = safe(function (n) { tone(520 + (n || 0) * 40, 0, 0.09, 0.09, "square", 1500); });
  self.boom = safe(function () { hiss(0, 0.32, 0.35, 900, 120); tone(130, 0, 0.3, 0.28, "sine", 45); });
  self.hurt = safe(function () { hiss(0, 0.4, 0.3, 500, 90); tone(98, 0, 0.45, 0.3, "sawtooth", 49); });
  /* The voice is the browser's own. It reads instructions, and the lines in Listen and type. */
  self.canSpeak = function () { return !!(window.speechSynthesis && window.SpeechSynthesisUtterance); };
  self.say = function (text, always, rate) {
    if ((!voice() && !always) || !self.canSpeak() || !text) return;
    try {
      window.speechSynthesis.cancel();
      var u = new window.SpeechSynthesisUtterance(text), all = window.speechSynthesis.getVoices(), en = all.filter(function (v) { return /^en-GB/i.test(v.lang); })[0];
      u.lang = "en-GB"; if (en) u.voice = en; u.rate = rate || 1; window.speechSynthesis.speak(u);
    } catch (e) { /* a voice is a nicety */ }
  };
  self.hush = function () { try { if (self.canSpeak()) window.speechSynthesis.cancel(); } catch (e) { /* nothing to stop */ } };
}
