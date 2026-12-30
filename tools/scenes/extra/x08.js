// Type a character and see its code.
import { THREE, C, put, grp, box, mat } from 'studio/kit.js';
import * as P from 'studio/props.js';

const OFF = new THREE.Color('#1F5A62'), GOLD = new THREE.Color('#E9B23E');
export default function (k, X) {
  const g = X.world('code', { mood: 'lab', floor: '#123F47' });
  const key = grp(put(box(5.4, 1.7, 5.4, mat('#FFFDF6', { rough: .4 }), .5), 0, .85, 0), put(box(4.6, .8, 4.6, mat('#FFFDF6', { rough: .4 }), .45), 0, 1.75, 0)), face = X.screen(3.4, 3.4); face.rotation.x = -Math.PI / 2; face.position.y = 2.17; key.add(face); key.position.set(-4.8, 0, 1.6); key.rotation.y = .18; g.add(key);
  const code = X.screen(6.6, 3); code.position.set(3.6, 6.6, -1); g.add(code);
  const bits = [...Array(7)].map((_, i) => { const b = P.bitCube(k, 1.42, 0); b.position.set(-1.2 + i * 1.62, 1, 3.2); b.position.x += .2; g.add(b); return { b, e: X.glide(0, 12) }; });
  bits.forEach((q, i) => { q.b.position.set(-.9 + i * 1.62, 2.2, -.4); });
  g.add(put(box(12, 1.3, 2.6, mat('#1C5C66', { rough: .6 }), .15), 3.96, .65, -.4));
  const push = X.glide(0, 16); let last = null, hold = 0;
  X.tag(g, 'code number', [3.6, 8.6, -1], { h: .6 }); X.tag(g, 'in binary', [3.9, .7, 1.2], { h: .6 });
  X.beat('code', 'code', .6, { t: [.9, 3.4, 0], az: -8, el: 24, d: 25 });
  X.live('code', (st, dt) => {
    const v = st.ch.codePointAt(0), fit = v < 128;
    if (st.ch !== last) { last = st.ch; hold = .12; }
    hold -= dt; key.position.y = -.45 * push.to(hold > 0 ? 1 : 0, dt);
    face.words(v === 32 ? 'space' : st.ch, '#23343B'); code.words(fit ? String(v) : 'too big', fit ? '#FFC857' : '#F8BFA3', '#0E2B34');
    bits.forEach((q, i) => { q.b.visible = fit; const p = q.e.to(fit && (v >> (6 - i)) & 1 ? 1 : 0, dt), [cube, zero, one] = q.b.f.children; q.b.f.rotation.x = P.ON * p; cube.material.color.copy(OFF).lerp(GOLD, p); cube.material.emissiveIntensity = .5 * p; zero.visible = p < .85; one.visible = p > .15; });
  });
}
