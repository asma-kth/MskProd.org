// A vault with one dial for each character of a password.
import { C, TAU, put, box, mat, glow, puck } from 'studio/kit.js';
import * as P from 'studio/props.js';
import { ways, GUESSES, longTime } from '../models.js';

export default function (k, X) {
  const g = X.world('vault', { mood: 'night', floor: '#1C2A4A' }), v = P.vault(3.5); v.position.set(-5.2, 4.6, -1.6); g.add(v);
  const bug = P.bug(1.9, '#D8432F', true); bug.position.set(-.6, 2.5, 4.2); bug.rotation.y = -.4; g.add(bug);
  const reel = [...Array(14)].map((_, i) => { const r = P.reels(k, 1, .85, .82); r.scale.setScalar(.8); g.add(r); return { r, s: X.glide(0), sp: 1 + (i * 7 % 5) * .3 }; });
  const tube = box(2.2, 9, 2.2, mat('#BFE4EA', { o: .25, rough: .1 }), .2), fill = box(1.8, 1, 1.8, mat('#3DB58A', { uniq: 1, rough: .35, em: '#3DB58A', emi: .5 }), .1); g.add(put(tube, 6.6, 4.7, -1.6), put(fill, 6.6, 1, -1.6), put(puck(1.8, .4, mat('#33454F'), .1), 6.6, .2, -1.6));
  X.tag(g, 'time to crack', [6, 11.6, -1.6], { h: .6 }); const clock = X.screen(5.2, 1.1); clock.position.set(6, 10.4, -1.2); g.add(clock); k.face(clock);
  const e = X.glide(0, 5); let ph = 0;
  X.beat('vault', 'vault', .6, { t: [.4, 5.2, 0], az: 0, el: 12, d: 29 });
  X.live('vault', (st, dt) => {
    ph += k.snap || dt >= 1 ? 0 : dt; const n = st.len, w = Math.min(1.2, 13 / n);
    reel.forEach((q, i) => { const s = q.s.to(i < n ? 1 : 0, dt); q.r.visible = s > .01; q.r.scale.setScalar(w * .9 * Math.max(.01, s)); q.r.position.set((i - (n - 1) / 2) * w - .6, 1.1, 4.2); q.r.children[0].rotation.x = Math.floor(ph * q.sp * 2) * TAU / 10 + i; });
    bug.position.y = 1.15 + w * 1.13; const sec = ways(st) / GUESSES, h = Math.max(.03, Math.min(1, (Math.log10(sec) + 5) / 20)), u = e.to(h, dt); fill.scale.y = Math.max(.1, u * 8.4); fill.position.y = .4 + fill.scale.y / 2;
    clock.words(longTime(sec), '#FDFAF0', '#0E2B34'); const c = sec < 86400 ? '#E2543F' : sec < 31557600 * 100 ? '#FFC857' : '#3DB58A'; fill.material.color.set(c); fill.material.emissive.set(c);
  });
}
