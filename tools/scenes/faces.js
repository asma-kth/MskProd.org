// Fonts for the 3D figures that the pages themselves do not use. A file that does not arrive is not a problem: the browser's own font is used.
export const faces = list => Promise.all(list.map(async ([name, weight, file, unicodeRange]) => {
  const f = new FontFace(name, `url(/assets/fonts/${file}.woff2)`, { weight: String(weight), ...(unicodeRange ? { unicodeRange } : {}) });
  try { document.fonts.add(await f.load()); } catch (e) { /* keep going */ }
}));
// what is printed on the real hardware models
export const PRINT = [500, 600, 700].map(w => ['Hanken Grotesk', w, 'scene-hanken-' + w]);
