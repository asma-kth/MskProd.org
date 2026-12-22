"""Make the site's bionic style reading fonts from its own copies of Inter and Poppins.

    pip install fonttools brotli
    python3 tools/make_focus_font.py

The new fonts show the first letters of every word in a heavier weight by
themselves, using the "contextual alternates" that fonts use to choose a
letter's shape from its neighbours. The page's text is never changed, so screen
readers, copying, searching, marking and the games all see ordinary words.

Each font gets a second, heavier copy of its letters, and rules that pick it
for the start of a word.

  Inter (text)       Ordinary text starts each word at weight 700. Bold text
                     starts at 900, so it still stands out as bold.
  Poppins (headings) Words start at 700 and carry on at 500. Numbers and
                     symbols stay at 700.

Both are under the SIL Open Font License 1.1, which allows changed copies: see
static/fonts/OFL.txt.

The service worker keeps a font for good under its URL, so if the rules
change, change VERSION and the names in static/css/fonts.css and
mskbuild/render.py.
"""

import copy
import os

from fontTools.ttLib import TTFont
from fontTools.ttLib.tables import otTables as ot
from fontTools.ttLib.tables.TupleVariation import TupleVariation
from fontTools.varLib import instancer
from fontTools.varLib.hvar import add_HVAR
from fontTools.varLib.models import normalizeLocation, piecewiseLinearMap

HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "static", "fonts")
VERSION = 1

# letters in the word: how many of them are heavy. Longer words use the last row.
HEADS = {1: 1, 2: 1, 3: 1, 4: 2, 5: 3, 6: 3, 7: 4, 8: 4, 9: 5, 10: 5}


def load(name):
    return TTFont(os.path.join(HERE, name))


def letters_of(font):
    out = []
    for code, name in sorted(font.getBestCmap().items()):
        if chr(code).isalpha() and code not in (0xAA, 0xBA, 0xB5) and not 0x2B0 <= code <= 0x2FF and name not in out:
            out.append(name)
    return sorted(out, key=font.getGlyphID)


def with_parts(font, names):
    """The glyphs, and the pieces their accents are built from."""
    names = list(names)
    for name in names:
        g = font["glyf"][name]
        if g.isComposite():
            names += [c.glyphName for c in g.components if c.glyphName not in names]
    return sorted(names, key=font.getGlyphID)


def add_copies(font, source, names, suffix):
    """Add source's drawing of each glyph to font under a new name."""
    new = {name: name + suffix for name in names}
    glyf, order = font["glyf"], list(font.getGlyphOrder())
    kinds = font["GDEF"].table.GlyphClassDef.classDefs if "GDEF" in font and font["GDEF"].table.GlyphClassDef else {}
    for name in names:
        g = copy.deepcopy(source["glyf"][name])
        if g.isComposite():
            for c in g.components:
                c.glyphName = new[c.glyphName]
        order.append(new[name])
        glyf.glyphs[new[name]] = g
        font["hmtx"].metrics[new[name]] = source["hmtx"][name]
        if name in kinds:
            kinds[new[name]] = kinds[name]
        if "gvar" in font:
            font["gvar"].variations[new[name]] = []
    font.setGlyphOrder(order)
    glyf.glyphOrder = order
    font["maxp"].numGlyphs = len(order)
    return new


def space_like(font, new):
    """Space the new letters against their neighbours as the ordinary ones are."""
    if "GPOS" not in font:
        return
    rank = {n: i for i, n in enumerate(font.getGlyphOrder())}
    for lookup in font["GPOS"].table.LookupList.Lookup:
        for st in lookup.SubTable:
            st = getattr(st, "ExtSubTable", st)
            if type(st).__name__ != "PairPos":
                continue
            first = [n for n in st.Coverage.glyphs if n in new]
            if st.Format == 1:
                for ps in {id(p): p for p in st.PairSet}.values():
                    extra = [copy.copy(r) for r in ps.PairValueRecord if r.SecondGlyph in new]
                    for r in extra:
                        r.SecondGlyph = new[r.SecondGlyph]
                    ps.PairValueRecord = sorted(ps.PairValueRecord + extra, key=lambda r: rank[r.SecondGlyph])
                    ps.PairValueCount = len(ps.PairValueRecord)
                sets = dict(zip(st.Coverage.glyphs, st.PairSet))
                sets.update({new[n]: sets[n] for n in first})
                st.Coverage.glyphs = sorted(sets, key=rank.get)
                st.PairSet = [sets[n] for n in st.Coverage.glyphs]
                st.PairSetCount = len(st.PairSet)
            else:
                for cd in (st.ClassDef1.classDefs, st.ClassDef2.classDefs):
                    cd.update({new[n]: k for n, k in list(cd.items()) if n in new})
                st.Coverage.glyphs = sorted(st.Coverage.glyphs + [new[n] for n in first], key=rank.get)


def add_rules(font, letters, head):
    """Pick the heavy letters for the start of each word."""
    gsub, cmap = font["GSUB"].table, font.getBestCmap()
    lookups = gsub.LookupList.Lookup

    def coverage(glyphs):
        c = ot.Coverage()
        c.glyphs = sorted(glyphs, key=font.getGlyphID)
        return c

    def lookup(kind, tables):
        lk = ot.Lookup()
        lk.LookupType, lk.LookupFlag, lk.SubTable, lk.SubTableCount = kind, 0, tables, len(tables)
        lookups.append(lk)
        return len(lookups) - 1

    single = ot.SingleSubst()
    single.mapping = {n: head[n] for n in letters}
    swap = lookup(1, [single])

    def rule(back, word, heavy):
        r = ot.ChainContextSubst()
        r.Format = 3
        r.BacktrackCoverage, r.BacktrackGlyphCount = [coverage(b) for b in back], len(back)
        r.InputCoverage, r.InputGlyphCount = [coverage(letters) for _ in range(word)], word
        r.LookAheadCoverage, r.LookAheadGlyphCount = [], 0
        r.SubstLookupRecord = []
        for i in range(heavy):
            rec = ot.SubstLookupRecord()
            rec.SequenceIndex, rec.LookupListIndex = i, swap
            r.SubstLookupRecord.append(rec)
        r.SubstCount = heavy
        return r

    quotes = [cmap[c] for c in (0x27, 0x2019) if c in cmap]
    digits = [cmap[c] for c in range(0x30, 0x3A)]
    both = letters + [head[n] for n in letters]
    # the inside of a word, and what follows its apostrophe, are left alone
    chain = lookup(6, [rule([both + digits], 1, 0), rule([quotes, both], 1, 0)] +
                   [rule([], n, HEADS[n]) for n in sorted(HEADS, reverse=True)])
    gsub.LookupList.LookupCount = len(lookups)

    # calt is where browsers look. rclt is the same rule for those that turn
    # calt off in text with letter spacing. Running it twice changes nothing.
    records = gsub.FeatureList.FeatureRecord
    systems = []
    for s in gsub.ScriptList.ScriptRecord:
        systems += [s.Script.DefaultLangSys] if s.Script.DefaultLangSys else []
        systems += [l.LangSys for l in s.Script.LangSysRecord]
    for tag in ("calt", "rclt"):
        for sysm in systems:
            mine = [records[i] for i in sysm.FeatureIndex if records[i].FeatureTag == tag]
            if not mine:
                rec = ot.FeatureRecord()
                rec.FeatureTag, rec.Feature = tag, ot.Feature()
                rec.Feature.FeatureParams, rec.Feature.LookupListIndex = None, []
                records.append(rec)
                sysm.FeatureIndex.append(len(records) - 1)
                mine = [rec]
            for rec in mine:
                if chain not in rec.Feature.LookupListIndex:
                    rec.Feature.LookupListIndex.append(chain)
                rec.Feature.LookupCount = len(rec.Feature.LookupListIndex)
    # features are kept in tag order
    was = list(records)
    records.sort(key=lambda r: r.FeatureTag)
    at = {id(r): i for i, r in enumerate(records)}
    for sysm in {id(s): s for s in systems}.values():
        sysm.FeatureIndex = sorted(at[id(was[i])] for i in sysm.FeatureIndex)
        sysm.FeatureCount = len(sysm.FeatureIndex)
        if sysm.ReqFeatureIndex != 0xFFFF:
            sysm.ReqFeatureIndex = at[id(was[sysm.ReqFeatureIndex])]
    gsub.FeatureList.FeatureCount = len(records)


def save(font, family, name):
    for rec in font["name"].names:
        if rec.nameID in (1, 3, 4, 6, 16):
            rec.string = str(rec).replace(family, family + ("Focus" if rec.nameID == 6 else " Focus"))
    font.flavor = "woff2"
    path = os.path.join(HERE, name)
    font.save(path)
    print("%s: %d KB" % (name, round(os.path.getsize(path) / 1024)))


def inter():
    src = "inter-400-700-latin.woff2"
    font = load(src)
    heavy, black = (instancer.instantiateVariableFont(load(src), {"wght": w}) for w in (700, 900))
    letters = letters_of(font)
    names = with_parts(font, letters)
    head = add_copies(font, heavy, names, ".head")
    # from 700 beside ordinary text to 900 beside bold text
    axis = font["fvar"].axes[0]
    at = normalizeLocation({"wght": 700}, {"wght": (axis.minValue, axis.defaultValue, axis.maxValue)})["wght"]
    at = piecewiseLinearMap(at, font["avar"].segments["wght"])
    for name in names:
        a, b = (f["glyf"]._getCoordinatesAndControls(name, f["hmtx"].metrics)[0] for f in (heavy, black))
        moves = [(round(q[0] - p[0]), round(q[1] - p[1])) for p, q in zip(a, b)]
        font["gvar"].variations[head[name]] = [TupleVariation({"wght": (0, at, 1)}, moves)]
    space_like(font, head)
    add_rules(font, letters, head)
    del font["HVAR"]
    add_HVAR(font)
    save(font, "Inter", "inter-focus-%d-latin.woff2" % VERSION)


def poppins():
    font, light = load("poppins-700-latin.woff2"), load("poppins-500-latin.woff2")
    letters = letters_of(font)
    names = with_parts(font, letters)
    head = add_copies(font, load("poppins-700-latin.woff2"), names, ".head")
    # the letters themselves take the lighter weight; everything else stays at 700
    parts = [n for n in with_parts(light, letters) if n not in letters]
    lite = add_copies(font, light, parts, ".lite")
    for name in letters:
        g = copy.deepcopy(light["glyf"][name])
        if g.isComposite():
            for c in g.components:
                c.glyphName = lite.get(c.glyphName, c.glyphName)
        font["glyf"].glyphs[name] = g
        font["hmtx"].metrics[name] = light["hmtx"][name]
    space_like(font, head)
    add_rules(font, letters, head)
    save(font, "Poppins", "poppins-focus-%d-latin.woff2" % VERSION)


if __name__ == "__main__":
    inter()
    poppins()
