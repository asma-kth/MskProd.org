// Virtual memory: three pages fit in RAM, and the page used longest ago makes room for the next one.
import { scenes, Q, s } from './parts.js';
import { oldest } from './models.js';

export default scenes(add => add('try-paging', { kind: 'board', seed: 7, view: { x: [-13, 13], z: [-8.8, 7.2] }, el: 52, frame: [70, 120, 1390, 850] }, B => {
  const X = [-8.4, 0, 8.4], RAM = -4, DISK = 4.6;
  B.tag('RAM', -11.8, RAM - 3.1, Q.b, 1.7, 'left'); B.tag('page file, on the SSD', -11.8, DISK - 2.9, Q.a, 1.5, 'left');
  for (const x of X) { B.slot(x, RAM, 7.8, 3.7); B.slot(x, DISK, 7.8, 3.7); }
  const pages = [1, 2, 3, 4, 5, 6].map(p => B.chip({ w: 7.4, d: 3.3, h: .7, size: 1.75, mono: false, text: 'page ' + p }));
  const next = B.mover(B.tag('next to leave', 0, 0, Q.hi, 1.15)); pages.forEach((g, i) => B.hit(g, 'open', i + 1));
  let faults = 0; B.words(() => s(faults, 'page fault'), 1372, 150, { size: 66, col: Q.white, al: 'right' });
  return ({ vm }, dt, age) => {
    faults = vm.faults;
    pages.forEach((g, i) => {
      const p = i + 1, r = vm.ram.indexOf(p), inRam = r >= 0, now = vm.last === p && age < 2.4, ago = vm.clock - vm.used[p];
      g.go(X[inRam ? r : vm.disk.indexOf(p)], 0, inRam ? RAM : DISK, { d: .9, arc: p === vm.last ? 4 : 1.6, wait: p === vm.last && vm.out ? .5 : 0 });
      g.say('page ' + p, inRam && vm.last ? (ago ? s(ago, 'page') + ' ago' : 'just opened') : '').light(inRam ? 1 : .35, now ? Q.hi : inRam ? Q.b : Q.a).fade(inRam ? 1 : .7);
    });
    next.go(X[vm.ram.indexOf(oldest(vm))], .05, RAM + 2.65, { d: .5 });
  };
}));
