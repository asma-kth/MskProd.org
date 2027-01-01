// Which scenes each lesson page can load. Every line becomes its own small file.
import { faces, PRINT } from './faces.js';

// a lesson with real hardware models waits for the letters that are printed on them
let print = null;
const real = load => () => Promise.all([load(), print || (print = faces(PRINT))]).then(([m]) => m);

export const LESSONS = {
  '01': () => import('studio/lessons/01.js'),
  '02': () => import('studio/lessons/02.js'),
  '03': () => import('studio/lessons/03.js'),
  '04': () => import('studio/lessons/04.js'),
  '05': () => import('studio/lessons/05.js'),
  '06': () => import('studio/lessons/06.js'),
  '07': () => import('studio/lessons/07.js'),
  '08': () => import('studio/lessons/08.js'),
  '09': () => import('studio/lessons/09.js'),
  '10': () => import('studio/lessons/10.js'),
  '11': () => import('studio/lessons/11.js'),
  '12': () => import('studio/lessons/12.js'),
  '13': () => import('studio/lessons/13.js'),
  '14': () => import('studio/lessons/14.js'),
  '15': () => import('studio/lessons/15.js'),
  '16': () => import('studio/lessons/16.js'),
  '17': () => import('studio/lessons/17.js'),
  '18': () => import('studio/lessons/18.js'),
  '19': () => import('studio/lessons/19.js'),
  '20': () => import('studio/lessons/20.js'),
  '21': () => import('studio/lessons/21.js'),
  '22': () => import('studio/lessons/22.js'),
  '23': () => import('studio/lessons/23.js'),
  '24': () => import('studio/lessons/24.js'),
  '25': () => import('studio/lessons/25.js'),
  ...Object.fromEntries([...Array(17)].map((_, i) => ['k' + String(i + 1).padStart(2, '0'), async () => ({ default() {} })])), // Key Stage 3: every scene is one of the extra ones
};
export const EXTRA = {
  '01': real(() => import('./extra/x01.js')),
  '02': real(() => import('./extra/x02.js')),
  '04': real(() => import('./extra/x04.js')),
  '05': real(() => import('./extra/x05.js')),
  '07': () => import('./extra/x07.js'),
  '08': () => import('./extra/x08.js'),
  '09': () => import('./extra/x09.js'),
  '10': () => import('./extra/x10.js'),
  '11': () => import('./extra/x11.js'),
  '12': real(() => import('./extra/x12.js')),
  '13': () => import('./extra/x13.js'),
  '14': () => import('./extra/x14.js'),
  '19': () => import('./extra/x19.js'),
  '23': () => import('./extra/x23.js'),
  '24': () => import('./extra/x24.js'),
  k01: real(() => import('./ks3/k01.js')), // using computers
  k02: () => import('./ks3/k02.js'), // programming in Scratch
  k03: real(() => import('./ks3/k03.js')), // introduction to Python
  k04: real(() => import('./ks3/k04.js')), // understanding computers
  k05: () => import('./ks3/k05.js'), // vector graphics
  k06: () => import('./ks3/k06.js'), // digital literacy
  k07: () => import('./ks3/k07.js'), // computational thinking
  k08: () => import('./ks3/k08.js'), // Python loops and lists
  k09: () => import('./ks3/k09.js'), // spreadsheets
  k10: () => import('./ks3/k10.js'), // networks and cyber security
  k11: () => import('./ks3/k11.js'), // web development
  k12: () => import('./ks3/k12.js'), // digital literacy and the law
  k13: () => import('./ks3/k13.js'), // data representation
  k14: () => import('./ks3/k14.js'), // Python programming
  k15: () => import('./ks3/k15.js'), // app development
  k16: () => import('./ks3/k16.js'), // artificial intelligence
  k17: () => import('./ks3/k17.js'), // 3D modelling and animation
};
