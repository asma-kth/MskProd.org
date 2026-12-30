// Numbers and words for the sentences under the interactive figures.
export const n = (x, places = 3) => x.toLocaleString('en-GB', { maximumFractionDigits: places }).replace('-', '−'), s = (k, one, many) => n(k) + ' ' + (k === 1 ? one : many || one + 's');
