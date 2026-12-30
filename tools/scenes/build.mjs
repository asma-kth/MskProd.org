// Builds the 3D figures for the lesson pages.
//   node tools/scenes/build.mjs STUDIO ESBUILD
// STUDIO is a checkout of the lesson studio (with its packages installed); the scenes live there.
// ESBUILD is the path of the esbuild program. Writes static/js/scene.js and static/js/scenes/.
import { execFileSync } from 'node:child_process';
import { mkdtempSync, readdirSync, unlinkSync, mkdirSync, statSync, readFileSync, writeFileSync } from 'node:fs';
import { resolve, dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { tmpdir } from 'node:os';
import { gzipSync } from 'node:zlib';

const here = dirname(fileURLToPath(import.meta.url)), root = resolve(here, '../..');
const [studio, esbuild] = process.argv.slice(2).map(p => resolve(p));
const out = join(root, 'static/js/scenes');
mkdirSync(out, { recursive: true });
for (const f of readdirSync(out)) if (f.endsWith('.js')) unlinkSync(join(out, f));
const env = { ...process.env, NODE_PATH: join(studio, 'node_modules') };
const run = (...a) => execFileSync(esbuild, a, { env, stdio: ['ignore', 'inherit', 'inherit'], cwd: here });
// the font loader asks another website for opentype.js; ours comes from the studio's own packages
const ttf = join(mkdtempSync(join(tmpdir(), 'scenes-')), 'TTFLoader.js');
writeFileSync(ttf, readFileSync(join(studio, 'node_modules/three/examples/jsm/loaders/TTFLoader.js'), 'utf8').replace(/'https:[^']*opentype[^']*'/, JSON.stringify(join(studio, 'node_modules/opentype.js/dist/opentype.module.js'))));
const common = ['--bundle', '--minify', '--legal-comments=none', '--log-level=error'];
run('live.js', ...common, '--target=es2022', '--splitting', '--format=esm', `--alias:studio=${join(studio, 'src')}`, `--alias:three/addons/loaders/TTFLoader.js=${ttf}`, '--chunk-names=s-[hash]', `--outdir=${out}`);
run('player.js', ...common, '--target=es2020', '--format=iife', `--outfile=${join(root, 'static/js/scene.js')}`);
// words drawn in the scenes, spelt the way the site spells them
const WORDS = [['no Wi-Fi', 'no WiFi'], ['Wi-Fi isn', 'WiFi isn'], ['"Wi-Fi"', '"WiFi"'], ['40 Blu-rays', '40 Blu rays'], ['"anti-malware"', '"anti malware"'], ['"look-up"', '"look up"'], ['run-time environment', 'run time environment']];
for (const f of readdirSync(out)) { const p = join(out, f), a = readFileSync(p, 'utf8'), b = WORDS.reduce((s, [x, y]) => s.replaceAll(x, y), a); if (a !== b) writeFileSync(p, b); }
for (const f of readdirSync(out)) if (/from\s*"https?:|import\("https?:/.test(readFileSync(join(out, f), 'utf8'))) throw new Error(f + ' loads a script from another website');
const files = readdirSync(out).map(f => [f, statSync(join(out, f)).size, gzipSync(readFileSync(join(out, f))).length]).sort((a, b) => b[1] - a[1]);
console.log(files.length + ' files, largest:', files.slice(0, 4).map(f => `${f[0]} ${Math.round(f[2] / 1024)} KB gz`).join(', '));
writeFileSync(join(out, 'README.txt'), 'Built by tools/scenes/build.mjs. Do not edit these files by hand.\nthree.js is used under the MIT licence, Copyright 2010 to 2025 three.js authors.\nopentype.js is used under the MIT licence, Copyright 2020 Frederik De Bleser.\n');
