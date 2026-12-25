"""Scratch scripts written as text, and turned into real Scratch projects.

A script is written the way it reads in the editor, one block a line, with
the blocks inside a loop or an if indented and closed with `end`:

    when flag clicked
    set [score] to (0)
    forever
      if <touching (Apple)> then
        change [score] by (1)
      end
    end

Square brackets hold text or a choice from a menu, round brackets hold a
number, a menu or another round block, and pointed brackets hold a pointed
block, just as in Scratch. project() builds the project.json of a real
Scratch 3 project, which the screenshot tool opens in the real editor, and
which the tests mark in the same way as a student's saved file.
"""
import re

# ------------------------------------------------------------------ blocks
# opcode, how it reads, and its shape: h hat, s stack, c wraps one stack,
# e wraps two (if else), f forever (nothing can follow), z stops the script,
# r round, b pointed. A slot is written [NAME] for text, (NAME) for a number,
# <NAME> for a pointed block, [NAME!] or (NAME!) for a menu that is part of
# the block, and (NAME~menu) for a menu a round block can be dropped on.
TABLE = [
    ("motion_movesteps", "s", "move (STEPS) steps"),
    ("motion_turnright", "s", "turn right (DEGREES) degrees"),
    ("motion_turnleft", "s", "turn left (DEGREES) degrees"),
    ("motion_goto", "s", "go to (TO~motion_goto_menu)"),
    ("motion_gotoxy", "s", "go to x: (X) y: (Y)"),
    ("motion_glideto", "s", "glide (SECS) secs to (TO~motion_glideto_menu)"),
    ("motion_glidesecstoxy", "s", "glide (SECS) secs to x: (X) y: (Y)"),
    ("motion_pointindirection", "s", "point in direction (DIRECTION)"),
    ("motion_pointtowards", "s", "point towards (TOWARDS~motion_pointtowards_menu)"),
    ("motion_changexby", "s", "change x by (DX)"),
    ("motion_setx", "s", "set x to (X)"),
    ("motion_changeyby", "s", "change y by (DY)"),
    ("motion_sety", "s", "set y to (Y)"),
    ("motion_ifonedgebounce", "s", "if on edge, bounce"),
    ("motion_setrotationstyle", "s", "set rotation style [STYLE!]"),
    ("motion_xposition", "r", "x position"),
    ("motion_yposition", "r", "y position"),
    ("motion_direction", "r", "direction"),
    ("looks_sayforsecs", "s", "say [MESSAGE] for (SECS) seconds"),
    ("looks_say", "s", "say [MESSAGE]"),
    ("looks_thinkforsecs", "s", "think [MESSAGE] for (SECS) seconds"),
    ("looks_think", "s", "think [MESSAGE]"),
    ("looks_switchcostumeto", "s", "switch costume to (COSTUME~looks_costume)"),
    ("looks_nextcostume", "s", "next costume"),
    ("looks_switchbackdropto", "s", "switch backdrop to (BACKDROP~looks_backdrops)"),
    ("looks_switchbackdroptoandwait", "s", "switch backdrop to (BACKDROP~looks_backdrops) and wait"),
    ("looks_nextbackdrop", "s", "next backdrop"),
    ("looks_changesizeby", "s", "change size by (CHANGE)"),
    ("looks_setsizeto", "s", "set size to (SIZE) %"),
    ("looks_changeeffectby", "s", "change [EFFECT!] effect by (CHANGE)"),
    ("looks_seteffectto", "s", "set [EFFECT!] effect to (VALUE)"),
    ("looks_cleargraphiceffects", "s", "clear graphic effects"),
    ("looks_show", "s", "show"),
    ("looks_hide", "s", "hide"),
    ("looks_gotofrontback", "s", "go to [FRONT_BACK!] layer"),
    ("looks_goforwardbackwardlayers", "s", "go [FORWARD_BACKWARD!] (NUM) layers"),
    ("looks_costumenumbername", "r", "costume [NUMBER_NAME!]"),
    ("looks_backdropnumbername", "r", "backdrop [NUMBER_NAME!]"),
    ("looks_size", "r", "size"),
    ("sound_playuntildone", "s", "play sound (SOUND_MENU~sound_sounds_menu) until done"),
    ("sound_play", "s", "start sound (SOUND_MENU~sound_sounds_menu)"),
    ("sound_stopallsounds", "s", "stop all sounds"),
    ("sound_changeeffectby", "s", "change [EFFECT!] sound effect by (VALUE)"),
    ("sound_seteffectto", "s", "set [EFFECT!] sound effect to (VALUE)"),
    ("sound_cleareffects", "s", "clear sound effects"),
    ("sound_changevolumeby", "s", "change volume by (VOLUME)"),
    ("sound_setvolumeto", "s", "set volume to (VOLUME) %"),
    ("sound_volume", "r", "volume"),
    ("event_whenflagclicked", "h", "when flag clicked"),
    ("event_whenkeypressed", "h", "when [KEY_OPTION!] key pressed"),
    ("event_whenthisspriteclicked", "h", "when this sprite clicked"),
    ("event_whenstageclicked", "h", "when stage clicked"),
    ("event_whenbackdropswitchesto", "h", "when backdrop switches to [BACKDROP!]"),
    ("event_whengreaterthan", "h", "when [WHENGREATERTHANMENU!] > (VALUE)"),
    ("event_whenbroadcastreceived", "h", "when I receive [BROADCAST_OPTION!]"),
    ("event_broadcast", "s", "broadcast (BROADCAST_INPUT~broadcast)"),
    ("event_broadcastandwait", "s", "broadcast (BROADCAST_INPUT~broadcast) and wait"),
    ("control_wait", "s", "wait (DURATION) seconds"),
    ("control_repeat", "c", "repeat (TIMES)"),
    ("control_forever", "f", "forever"),
    ("control_if", "c", "if <CONDITION> then"),
    ("control_if_else", "e", "if <CONDITION> then"),
    ("control_wait_until", "s", "wait until <CONDITION>"),
    ("control_repeat_until", "c", "repeat until <CONDITION>"),
    ("control_stop", "z", "stop [STOP_OPTION!]"),
    ("control_start_as_clone", "h", "when I start as a clone"),
    ("control_create_clone_of", "s", "create clone of (CLONE_OPTION~control_create_clone_of_menu)"),
    ("control_delete_this_clone", "z", "delete this clone"),
    ("sensing_touchingobject", "b", "touching (TOUCHINGOBJECTMENU~sensing_touchingobjectmenu)"),
    ("sensing_touchingcolor", "b", "touching color (COLOR)"),
    ("sensing_coloristouchingcolor", "b", "color (COLOR) is touching (COLOR2)"),
    ("sensing_distanceto", "r", "distance to (DISTANCETOMENU~sensing_distancetomenu)"),
    ("sensing_askandwait", "s", "ask [QUESTION] and wait"),
    ("sensing_answer", "r", "answer"),
    ("sensing_keypressed", "b", "key (KEY_OPTION~sensing_keyoptions) pressed"),
    ("sensing_mousedown", "b", "mouse down"),
    ("sensing_mousex", "r", "mouse x"),
    ("sensing_mousey", "r", "mouse y"),
    ("sensing_setdragmode", "s", "set drag mode [DRAG_MODE!]"),
    ("sensing_loudness", "r", "loudness"),
    ("sensing_timer", "r", "timer"),
    ("sensing_resettimer", "s", "reset timer"),
    ("sensing_current", "r", "current [CURRENTMENU!]"),
    ("sensing_dayssince2000", "r", "days since 2000"),
    ("sensing_username", "r", "username"),
    ("operator_random", "r", "pick random (FROM) to (TO)"),
    ("operator_gt", "b", "[OPERAND1] > [OPERAND2]"),
    ("operator_lt", "b", "[OPERAND1] < [OPERAND2]"),
    ("operator_equals", "b", "[OPERAND1] = [OPERAND2]"),
    ("operator_add", "r", "(NUM1) + (NUM2)"),
    ("operator_subtract", "r", "(NUM1) - (NUM2)"),
    ("operator_multiply", "r", "(NUM1) * (NUM2)"),
    ("operator_divide", "r", "(NUM1) / (NUM2)"),
    ("operator_and", "b", "<OPERAND1> and <OPERAND2>"),
    ("operator_or", "b", "<OPERAND1> or <OPERAND2>"),
    ("operator_not", "b", "not <OPERAND>"),
    ("operator_join", "r", "join [STRING1] [STRING2]"),
    ("operator_letter_of", "r", "letter (LETTER) of [STRING]"),
    ("operator_length", "r", "length of [STRING]"),
    ("operator_contains", "b", "[STRING1] contains [STRING2]"),
    ("operator_mod", "r", "(NUM1) mod (NUM2)"),
    ("operator_round", "r", "round (NUM)"),
    ("operator_mathop", "r", "[OPERATOR!] of (NUM)"),
    ("data_setvariableto", "s", "set [VARIABLE!] to [VALUE]"),
    ("data_changevariableby", "s", "change [VARIABLE!] by (VALUE)"),
    ("data_showvariable", "s", "show variable [VARIABLE!]"),
    ("data_hidevariable", "s", "hide variable [VARIABLE!]"),
    ("data_addtolist", "s", "add [ITEM] to [LIST!]"),
    ("data_deleteoflist", "s", "delete (INDEX) of [LIST!]"),
    ("data_deletealloflist", "s", "delete all of [LIST!]"),
    ("data_insertatlist", "s", "insert [ITEM] at (INDEX) of [LIST!]"),
    ("data_replaceitemoflist", "s", "replace item (INDEX) of [LIST!] with [ITEM]"),
    ("data_itemoflist", "r", "item (INDEX) of [LIST!]"),
    ("data_itemnumoflist", "r", "item # of [ITEM] in [LIST!]"),
    ("data_lengthoflist", "r", "length of list [LIST!]"),
    ("data_listcontainsitem", "b", "[LIST!] contains [ITEM]?"),
    ("data_showlist", "s", "show list [LIST!]"),
    ("data_hidelist", "s", "hide list [LIST!]"),
    ("pen_clear", "s", "erase all"),
    ("pen_stamp", "s", "stamp"),
    ("pen_penDown", "s", "pen down"),
    ("pen_penUp", "s", "pen up"),
    ("pen_setPenColorToColor", "s", "set pen color to (COLOR)"),
    ("pen_changePenColorParamBy", "s", "change pen (COLOR_PARAM~pen_menu_colorParam) by (VALUE)"),
    ("pen_setPenColorParamTo", "s", "set pen (COLOR_PARAM~pen_menu_colorParam) to (VALUE)"),
    ("pen_changePenSizeBy", "s", "change pen size by (SIZE)"),
    ("pen_setPenSizeTo", "s", "set pen size to (SIZE)"),
]
BY_OP = {op: (shape, text) for op, shape, text in TABLE}

# The colour family of a block, which is also the name of its drawer.
DRAWERS = {"motion": "Motion", "looks": "Looks", "sound": "Sound", "event": "Events", "control": "Control",
           "sensing": "Sensing", "operator": "Operators", "data": "Variables", "pen": "Pen", "procedures": "My Blocks"}


def drawer(op):
    return DRAWERS[op.split("_")[0]]


# What a menu's plain words are called inside a project file.
MENU_VALUES = {
    "random position": "_random_", "mouse-pointer": "_mouse_", "edge": "_edge_", "myself": "_myself_",
}
# menu block: the field that holds its choice
MENU_FIELD = {
    "motion_goto_menu": "TO", "motion_glideto_menu": "TO", "motion_pointtowards_menu": "TOWARDS",
    "looks_costume": "COSTUME", "looks_backdrops": "BACKDROP", "sound_sounds_menu": "SOUND_MENU",
    "control_create_clone_of_menu": "CLONE_OPTION", "sensing_touchingobjectmenu": "TOUCHINGOBJECTMENU",
    "sensing_distancetomenu": "DISTANCETOMENU", "sensing_keyoptions": "KEY_OPTION", "pen_menu_colorParam": "colorParam",
}
# the kind of number a slot takes: 4 number, 5 positive, 6 positive whole, 7 whole, 8 angle, 9 colour, 10 text
KIND = {"SECS": 5, "DURATION": 5, "TIMES": 6, "DIRECTION": 8, "INDEX": 7, "LETTER": 6, "COLOR": 9, "COLOR2": 9, "NUM": 4}
FIELD_IDS = {"VARIABLE", "LIST", "BROADCAST_OPTION"}
SLOT = re.compile(r"\[([A-Z0-9_]+)(!?)\]|\(([A-Z0-9_]+)(!?)(?:~(\w+))?\)|<([A-Z0-9_]+)>")


class ScratchError(ValueError):
    pass


def _compile(text):
    """A block's wording as a list of words and slots."""
    parts, pos = [], 0
    for m in SLOT.finditer(text):
        if m.group(1):
            slot = ("field" if m.group(2) else "text", m.group(1), None, "[]")
        elif m.group(3):
            slot = ("field" if m.group(4) else "menu" if m.group(5) else "num", m.group(3), m.group(5), "()")
        else:
            slot = ("bool", m.group(6), None, "<>")
        parts.append(text[pos:m.start()].strip())
        parts.append(slot)
        pos = m.end()
    parts.append(text[pos:].strip())
    return parts


PATTERNS = [(op, shape, _compile(text)) for op, shape, text in TABLE]


def _tokens(line):
    """Split a line into words and brackets: 'move (10) steps' gives
    ['move', ('()', '10'), 'steps']. Brackets can hold brackets."""
    out, i, word = [], 0, ""
    pairs = {"(": ")", "[": "]", "<": ">"}

    def flush():
        w = word.strip()
        if w:
            out.append(w)

    while i < len(line):
        c = line[i]
        # < and > are also the names of blocks, so a pointed bracket has no space after it
        opens = c in pairs and not (c == "<" and line[i + 1:i + 2] in (" ", ""))
        if not opens:
            word += c
            i += 1
            continue
        flush()
        word = ""
        depth, j, want = 0, i, pairs[c]
        in_text = c == "["
        while j < len(line):
            d = line[j]
            if in_text:
                if d == "]":
                    break
            elif d == "[":
                j = line.index("]", j)
            elif d == c and not (c == "<" and line[j + 1:j + 2] in (" ", "")):
                depth += 1
            elif d == want and not (want == ">" and line[j - 1] == " "):
                depth -= 1
                if depth == 0:
                    break
            j += 1
        else:
            raise ScratchError("a bracket is never closed in: %s" % line)
        out.append((c + want, line[i + 1:j]))
        i = j + 1
    flush()
    return out


def _match(tokens, shapes):
    """The block these tokens spell, with its slots filled."""
    for op, shape, parts in PATTERNS:
        if shape not in shapes:
            continue
        want = [p for p in parts if p != ""]
        if len(want) != len(tokens):
            continue
        fill, ok = {}, True
        for p, t in zip(want, tokens):
            if isinstance(p, str):
                if p != t:
                    ok = False
                    break
            else:
                kind, name, menu, br = p
                if isinstance(t, str):
                    ok = False
                    break
                if kind == "bool" and t[0] != "<>":
                    ok = False
                    break
                if kind == "field" and t[0] == "<>":
                    ok = False
                    break
                fill[name] = (kind, menu, t[0], t[1])
        if ok:
            return op, shape, fill
    return None


class Block(object):
    """One block. inputs maps a slot's name to its kind and value, where the
    value is text or another Block; body and orelse are lists of blocks. raw
    keeps each slot as it was written, gap marks a block the picture hides,
    gaps the slots it hides, and line the line of the script it came from."""

    def __init__(self, op, inputs):
        self.op = op
        self.inputs = inputs
        self.raw = {}
        self.body = None
        self.orelse = None
        self.gap = False
        self.gaps = []
        self.line = 0

    @property
    def shape(self):
        return BY_OP[self.op][0]


def _value(kind, menu, br, raw, names):
    """What is inside a slot: text, a variable or another block."""
    raw_s = raw.strip()
    if br == "<>":
        if not raw_s:
            return ""
        m = _match(_tokens(raw_s), "b")
        if not m:
            raise ScratchError("no pointed block reads <%s>" % raw)
        return _make(m, names)
    if br == "()" and kind != "menu":
        if re.fullmatch(r"-?\d+(\.\d+)?|#[0-9a-fA-F]{6}|", raw_s):
            return raw_s
        if raw_s in names:
            return ("var", raw_s)
        m = _match(_tokens(raw_s), "r")
        if not m:
            raise ScratchError("no round block or variable reads (%s)" % raw)
        return _make(m, names)
    return raw


def _make(match, names):
    op, shape, fill = match
    inputs, raws, gaps = {}, {}, []
    for k, (kind, menu, br, raw) in fill.items():
        raws[k] = raw
        if raw.lstrip().startswith("??"):
            gaps.append(k)
            raw = raw.lstrip()[2:]
        inputs[k] = (kind, menu, _value(kind, menu, br, raw, names))
    b = Block(op, inputs)
    b.raw, b.gaps = raws, gaps
    return b


def parse(text, names=()):
    """The scripts in some text: a list of lists of Blocks. A blank line
    starts a new script. A line that starts with ? is a gap: the block is
    in the project, and the picture hides it."""
    scripts, stack, cur = [], [], []
    for n, line in enumerate((text or "").strip("\n").split("\n"), 1):
        s = line.strip()
        if not s:
            if stack:
                raise ScratchError("line %d: a loop or an if is still open" % n)
            if cur:
                scripts.append(cur)
            cur = []
            continue
        if s == "end":
            if not stack:
                raise ScratchError("line %d: end with nothing to close" % n)
            cur = stack.pop()[1]
            continue
        if s == "else":
            if not stack or stack[-1][0].op != "control_if":
                raise ScratchError("line %d: else without if" % n)
            b = stack[-1][0]
            b.op = "control_if_else"
            b.orelse = cur = []
            continue
        gap = s.startswith("?")
        s = s.lstrip("? ")
        m = _match(_tokens(s), "hscfz")
        if not m:
            raise ScratchError("line %d: no block reads: %s" % (n, s))
        b = _make(m, names)
        b.gap = gap
        for x in walk([b]):
            x.line = n
        if b.shape == "h" and cur:
            raise ScratchError("line %d: a hat block must start a script" % n)
        cur.append(b)
        if b.shape in "cf":
            b.body = []
            stack.append((b, cur))
            cur = b.body
    if stack:
        raise ScratchError("a loop or an if is never closed")
    if cur:
        scripts.append(cur)
    return scripts


# ------------------------------------------------------------------- steps

MARK = re.compile(r"\s*@(\d+)\s*$")


def _alternates(line, last):
    """'say [Hello!] @3 | say [I am Milo!] @4' as [(3, 'say [Hello!]'), ...]."""
    out = []
    for part in line.split(" | "):
        m = MARK.search(part)
        n = int(m.group(1)) if m else last
        out.append((n, MARK.sub("", part).strip()))
        last = n
    return out


def at_step(text, k):
    """The script as it stands after step k, and what is new in it.

    Each line of a script can end with the step it is added in, '@3', and a
    line without one joins in the step of the line before it. A line can change
    in a later step: 'say [Hello!] @3 | say [I am Milo!] @4'. Returns the text,
    and a list of (line number in that text, the line's text one step before,
    or None where the line is new)."""
    out, new, stack, last = [], [], [], 1
    for line in (text or "").strip("\n").split("\n"):
        s = line.strip()
        pad = line[:len(line) - len(line.lstrip())]
        if not s:
            if out and out[-1]:
                out.append("")
            continue
        if s in ("end", "else"):
            shown = stack[-1]
            if s == "end":
                stack.pop()
            if shown:
                out.append(pad + s)
            continue
        alts = _alternates(s, last)
        last = alts[0][0]
        live = [a for a in alts if a[0] <= k]
        wraps = bool(re.match(r"\??\s*(if <.*> then|repeat|forever)", alts[0][1]))
        if wraps:
            stack.append(bool(live))
        if live:
            out.append(pad + live[-1][1])
            if live[-1][0] == k:
                new.append((len(out), live[-2][1] if len(live) > 1 else None))
    while out and not out[-1]:
        out.pop()
    return "\n".join(out), new


def last_step(text):
    return max([int(n) for n in re.findall(r"@(\d+)", text or "")] or [1])


def final(text):
    """The finished script, without step marks."""
    return at_step(text, 10 ** 6)[0]


def words(text):
    """A script in plain words, for a picture's description."""
    out = []
    for line in (text or "").strip("\n").split("\n"):
        s = line.strip()
        if not s:
            out.append("new script")
        elif s.startswith("?"):
            out.append("a hidden block")
        elif s not in ("end",):
            s = re.sub(r"(?<=[\[(<])\?\?[^\])>]*", "a hidden part", s)
            out.append(re.sub(r"\s+", " ", re.sub(r"[\[\]()]|<(?=\S)|(?<=\S)>", "", s)).strip())
        elif out and out[-1] != "end":
            out.append("end")
    return ", ".join(out)


# ----------------------------------------------------------------- project

def walk(blocks):
    """Every block in a stack, in reading order, with the blocks in its slots."""
    for b in blocks:
        yield b
        for kind, menu, v in b.inputs.values():
            if isinstance(v, Block):
                for x in walk([v]):
                    yield x
        for part in (b.body, b.orelse):
            if part:
                for x in walk(part):
                    yield x


class _Builder(object):
    def __init__(self, prefix, variables, messages):
        self.out = {}
        self.n = 0
        self.prefix = prefix
        self.variables = variables
        self.messages = messages
        self.ids = {}

    def new_id(self, b=None):
        self.n += 1
        i = "%s%03d" % (self.prefix, self.n)
        if b is not None:
            self.ids[id(b)] = i
        return i

    def stack(self, blocks, parent, top=None):
        first = prev = None
        for b in blocks:
            i = self.block(b, prev or parent, top if prev is None and parent is None else None)
            if prev:
                self.out[prev]["next"] = i
            first = first or i
            prev = i
        return first

    def block(self, b, parent, top=None):
        i = self.new_id(b)
        rec = self.out[i] = {"opcode": b.op, "next": None, "parent": parent, "inputs": {}, "fields": {},
                             "shadow": False, "topLevel": parent is None}
        if parent is None:
            rec["x"], rec["y"] = top or (0, 0)
        for name, (kind, menu, v) in b.inputs.items():
            if kind == "field":
                v = v.strip()
                ref = None
                if name in ("VARIABLE", "LIST"):
                    ref = self.variables[v]
                elif name == "BROADCAST_OPTION":
                    ref = self.messages[v]
                rec["fields"][name] = [MENU_VALUES.get(v, v), ref]
                continue
            if menu == "broadcast":
                rec["inputs"][name] = [1, [11, v.strip(), self.messages[v.strip()]]]
                continue
            if kind == "menu":
                m = self.new_id()
                f = MENU_FIELD[menu]
                self.out[m] = {"opcode": menu, "next": None, "parent": i, "inputs": {},
                               "fields": {f: [MENU_VALUES.get(v.strip(), v.strip()), None]}, "shadow": True, "topLevel": False}
                rec["inputs"][name] = [1, m]
                continue
            code = 10 if kind == "text" else KIND.get(name, 4)
            empty = [code, "" if kind == "text" else "0"]
            if isinstance(v, Block):
                j = self.block(v, i)
                rec["inputs"][name] = [2, j] if v.shape == "b" else [3, j, empty]
            elif isinstance(v, tuple):
                rec["inputs"][name] = [3, [12, v[1], self.variables[v[1]]], empty]
            elif kind != "bool":
                rec["inputs"][name] = [1, [code, v]]
        if b.body is not None:
            f = self.stack(b.body, i)
            if f:
                rec["inputs"]["SUBSTACK"] = [2, f]
        if b.orelse is not None:
            f = self.stack(b.orelse, i)
            if f:
                rec["inputs"]["SUBSTACK2"] = [2, f]
        if b.op == "control_stop":
            more = "true" if rec["fields"]["STOP_OPTION"][0] == "other scripts in sprite" else "false"
            rec["mutation"] = {"tagName": "mutation", "children": [], "hasnext": more}
        return i


def heights(blocks):
    """Roughly how tall a stack is, in the editor's own units, to space scripts out."""
    h = 0
    for b in blocks:
        h += {"h": 74}.get(b.shape, 52)
        if b.body is not None:
            h += max(28, heights(b.body)) + 34
        if b.orelse is not None:
            h += max(28, heights(b.orelse)) + 34
    return h


def messages_in(all_scripts):
    out = []
    for b in walk([x for s in all_scripts for x in s]):
        for name, (kind, menu, v) in b.inputs.items():
            if menu == "broadcast" or name == "BROADCAST_OPTION":
                if v.strip() not in out:
                    out.append(v.strip())
    return out


def project(stage, sprites, variables=(), meta=None):
    """A project.json. stage is {"costumes": [...], "costume": 0, "code": text};
    each sprite {"name", "costumes", "sounds", "x", "y", "size", "direction",
    "style", "costume", "visible", "code": text, "at": [(x, y), ...]}.
    Returns the project, and for each sprite its blocks in the order they are
    read (id, opcode, gaps and line), so the screenshot tool can point at them."""
    names = [v if isinstance(v, str) else v[0] for v in variables]
    var_ids = {v: "var%02d" % i for i, v in enumerate(names)}
    parsed = [parse(t.get("code", ""), names) for t in [stage] + list(sprites)]
    msgs = messages_in([s for p in parsed for s in p])
    msg_ids = {m: "msg%02d" % i for i, m in enumerate(msgs)}
    targets, order = [], {}
    for k, (t, scripts) in enumerate(zip([stage] + list(sprites), parsed)):
        b = _Builder("b%d" % k, var_ids, msg_ids)
        y = 40
        ids = []
        for j, s in enumerate(scripts):
            at = t.get("at", [])
            top = at[j] if j < len(at) else (40, y)
            b.stack(s, None, top)
            y = top[1] + heights(s) + 40
            ids.append([{"id": b.ids[id(x)], "op": x.op, "gap": x.gap, "gaps": x.gaps, "line": x.line} for x in walk(s)])
        name = "Stage" if k == 0 else t["name"]
        order[name] = ids
        rec = {"isStage": k == 0, "name": name, "variables": {}, "lists": {}, "broadcasts": {}, "blocks": b.out,
               "comments": {}, "currentCostume": t.get("costume", 0), "costumes": t["costumes"],
               "sounds": t.get("sounds", []), "volume": 100, "layerOrder": k}
        if k == 0:
            for v in variables:
                n, start = (v, 0) if isinstance(v, str) else v
                rec["variables"][var_ids[n]] = [n, start]
            rec["broadcasts"] = {i: m for m, i in msg_ids.items()}
            rec.update({"tempo": 60, "videoTransparency": 50, "videoState": "on", "textToSpeechLanguage": None})
        else:
            rec.update({"visible": t.get("visible", True), "x": t.get("x", 0), "y": t.get("y", 0), "size": t.get("size", 100),
                        "direction": t.get("direction", 90), "draggable": False, "rotationStyle": t.get("style", "all around")})
        targets.append(rec)
    monitors = [{"id": var_ids[n], "mode": "default", "opcode": "data_variable", "params": {"VARIABLE": n},
                 "spriteName": None, "value": 0, "width": 0, "height": 0, "x": 5, "y": 5 + 27 * i, "visible": True,
                 "sliderMin": 0, "sliderMax": 100, "isDiscrete": True} for i, n in enumerate(names)]
    ext = ["pen"] if any(b["opcode"].startswith("pen_") for t in targets for b in t["blocks"].values()) else []
    return {"targets": targets, "monitors": monitors, "extensions": ext,
            "meta": meta or {"semver": "3.0.0", "vm": "12.0.0", "agent": ""}}, order
