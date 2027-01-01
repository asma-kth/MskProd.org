// Password sums that more than one course uses. In a file of their own so that no two lists of models need each other.
import { n, s } from './words.js';

export const SETS = { lower: 26, both: 52, digits: 62, all: 94 };
export const GUESSES = 1e10; // a second, on a fast cracking computer
export const ways = st => Math.pow(SETS[st.set], st.len);
export function longTime(sec) {
  if (sec < 1) return 'less than a second';
  const u = [['second', 1], ['minute', 60], ['hour', 3600], ['day', 86400], ['year', 31557600]];
  let k = 0; while (k < 4 && sec >= u[k + 1][1]) k++;
  let v = sec / u[k][1];
  if (k < 4) return s(Math.round(v), u[k][0]);
  const big = [[1e12, ' trillion'], [1e9, ' billion'], [1e6, ' million'], [1e3, ' thousand']].find(b => v >= b[0]);
  if (v >= 1e15) return 'more than a thousand trillion years';
  return big ? n(Math.round(v / big[0])) + big[1] + ' years' : s(Math.round(v), 'year');
}
