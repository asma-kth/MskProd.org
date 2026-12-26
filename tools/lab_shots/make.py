"""Takes the Coding Lab's Scratch pictures again.

    python3 tools/lab_shots/make.py --gui=DIR --assets=DIR [--all] [--only=text] [--kinds=film,stage]

Run it when a Scratch task changes: the build says which pictures no longer
match. DIR for --gui is the unpacked npm package @scratch/scratch-gui, which is
the official Scratch editor; DIR for --assets holds the library's drawings and
sounds, named as Scratch names them. Neither is kept in this repository.

Only pictures whose recipe has changed are taken, unless --all, --only (part of
a name) or --kinds (of picture) asks for others. Each one is saved as WebP in
static/img/coding-lab/, with its size and recipe in pictures.json, and pictures
that nothing uses any more are removed.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)

from PIL import Image                                                    # noqa: E402
from content.coding_lab import blocks, scratch, y7_scratch               # noqa: E402

OPT = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
BLANK = "cd21514d0531fdffb22204e0ec5ed84a.svg"


class Library(object):
    def __init__(self, gui):
        at = os.path.join(gui, "src", "lib", "libraries")
        self.sprites = {s["name"]: s for s in json.load(open(os.path.join(at, "sprites.json"), encoding="utf-8"))}
        self.backdrops = {b["name"]: b for b in json.load(open(os.path.join(at, "backdrops.json"), encoding="utf-8"))}
        self.sounds = {s["name"]: s for s in json.load(open(os.path.join(at, "sounds.json"), encoding="utf-8"))}

    @staticmethod
    def _file(c):
        return c.get("md5ext") or "%s.%s" % (c["assetId"], c["dataFormat"])

    def costume(self, c):
        f = self._file(c)
        d = {"assetId": f.split(".")[0], "name": c["name"], "md5ext": f, "dataFormat": f.split(".")[1],
             "rotationCenterX": c["rotationCenterX"], "rotationCenterY": c["rotationCenterY"]}
        if c.get("bitmapResolution"):
            d["bitmapResolution"] = c["bitmapResolution"]
        return d

    def sound(self, s):
        f = self._file(s)
        return {"assetId": f.split(".")[0], "name": s["name"], "md5ext": f, "dataFormat": f.split(".")[1], "format": s.get("format", ""),
                "rate": s["rate"], "sampleCount": s["sampleCount"]}

    def project(self, scene):
        """A scene as (project.json, the reading order of its blocks, the asset files it needs)."""
        back = [{"assetId": BLANK.split(".")[0], "name": "backdrop1", "md5ext": BLANK, "dataFormat": "svg", "rotationCenterX": 240, "rotationCenterY": 180}]
        back += [self.costume(self.backdrops[b]) for b in scene.get("backdrops") or [scene["backdrop"]] if b]
        costume = len(back) - 1                 # the backdrop added last is on the stage
        sprites = []
        for s in scene["sprites"]:
            lib = self.sprites[s["lib"]]
            sprites.append({"name": s["name"], "costumes": [self.costume(c) for c in lib["costumes"]],
                            "sounds": [self.sound(x) for x in lib["sounds"] + [self.sounds[n] for n in s.get("sounds", [])]],
                            "x": s["x"], "y": s["y"], "size": s["size"], "direction": s.get("direction", 90), "style": s.get("style", "all around"),
                            "costume": s.get("costume", 0), "visible": s.get("visible", True), "code": s["code"]})
        project, order = blocks.project({"costumes": back, "costume": costume, "code": ""}, sprites, scene["variables"])
        for m in project["monitors"]:           # a new project hides its first variable
            if m["params"]["VARIABLE"] == "my variable":
                m["visible"] = False
        shown = [m for m in project["monitors"] if m["visible"]]
        for i, m in enumerate(shown):
            m["y"] = 5 + 27 * i
        files = sorted({a["md5ext"] for t in project["targets"] for a in t["costumes"] + t["sounds"]})
        return project, order, files


EMPTY = {"backdrop": None, "variables": ["my variable"], "sprites": [{"lib": "Cat", "name": "Sprite1", "x": 0, "y": 0, "size": 100, "code": ""}]}


def job(lib, name, r):
    """What shoot.mjs needs to take one picture."""
    scene = r.get("scene") or EMPTY
    if "my variable" not in scene["variables"]:
        scene = dict(scene, variables=["my variable"] + scene["variables"])
    project, order, files = lib.project(scene)
    j = {k: v for k, v in r.items() if k not in ("v", "scene", "rings", "also")}
    j.update(file=name, project=project, assets=files, sprite=r.get("sprite") or scene["sprites"][-1]["name"])
    flat = [b for s in order.get(j["sprite"], []) for b in s]
    for part in ("rings", "also"):
        if part in r:
            j[part] = [{"id": flat[i]["id"], "slot": slot} for i, slot in r[part]]
    j["gaps"] = [{"id": b["id"], "slot": slot} for b in flat for slot in ([None] if b["gap"] else []) + b["gaps"]]
    return j


def small(png, to, width=None):
    im = Image.open(png).convert("RGB")
    if width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    im.save(to, "WEBP", quality=82, method=6)
    return im.size


def film(folder, to, still):
    """The frames as a moving WebP, and one of them as its still picture."""
    names = sorted(os.listdir(folder))
    frames = [Image.open(os.path.join(folder, n)).convert("RGB").resize((480, 360), Image.LANCZOS) for n in names]
    times, kept = [], []
    for f in frames:                            # a frame the same as the last one only makes that one longer
        if kept and f.tobytes() == kept[-1].tobytes():
            times[-1] += 100
        else:
            kept.append(f)
            times.append(100)
    times[-1] += 1500
    kept[0].save(to, "WEBP", save_all=True, append_images=kept[1:], duration=times, loop=0, quality=62, method=4, minimize_size=True)
    big = Image.open(os.path.join(folder, names[min(len(names) - 1, round(still * 10))])).convert("RGB")
    big.save(to.replace(".webp", "-still.webp"), "WEBP", quality=82, method=6)
    return big.size


def keep(a):
    """One picture or film from the work folder into the site's."""
    work, name, r = a
    png, frames = os.path.join(work, name + ".png"), os.path.join(work, name + ".frames")
    to = os.path.join(scratch.FOLDER, name + ".webp")
    if r["kind"] == "film" and os.path.isdir(frames):
        return film(frames, to, r["still"])
    return small(png, to) if os.path.exists(png) else None


def main():
    for k in ("gui", "assets"):
        if not OPT.get(k):
            raise SystemExit(__doc__)
    want = scratch.pictures(y7_scratch.LABS)
    have = scratch.index()
    kinds = OPT.get("kinds", "").split(",") if OPT.get("kinds") else None

    def wanted(k, name, r):
        if "all" in OPT or OPT.get("only") or kinds:
            return OPT.get("only", "") in name and (not kinds or r["kind"] in kinds)
        return not (k in have and os.path.exists(os.path.join(scratch.FOLDER, have[k]["file"])))
    todo = {k: v for k, v in want.items() if wanted(k, *v)}
    os.makedirs(scratch.FOLDER, exist_ok=True)
    out = {k: v for k, v in have.items() if k in want}
    if todo:
        lib = Library(OPT["gui"])
        work = tempfile.mkdtemp()
        plan = os.path.join(work, "plan.json")
        json.dump([job(lib, name, r) for name, r in todo.values()], open(plan, "w"))
        t0 = time.time()
        code = subprocess.call(["node", os.path.join(HERE, "shoot.mjs"), plan, work, "--gui=" + os.path.join(OPT["gui"], "dist"), "--assets=" + OPT["assets"]])
        t1 = time.time()
        with Pool(4) as pool:                   # the films are the slow ones, so they go first
            order = sorted(todo, key=lambda k: todo[k][1]["kind"] != "film")
            for k, size in zip(order, pool.map(keep, [(work,) + tuple(todo[k]) for k in order], chunksize=1)):
                if size:
                    out[k] = {"file": todo[k][0] + ".webp", "w": size[0], "h": size[1]}
                else:
                    print("not taken:", todo[k][0])
        shutil.rmtree(work)
        print("%d pictures: taken in %d s, saved in %d s" % (len(todo), t1 - t0, time.time() - t1))
        if code:
            print("some pictures failed: run this again")
    json.dump(dict(sorted(out.items(), key=lambda x: x[1]["file"])), open(scratch.INDEX, "w", encoding="utf-8"), indent=0)
    used = {v["file"] for v in out.values()} | {v["file"].replace(".webp", "-still.webp") for v in out.values()} | {"pictures.json"}
    for f in sorted(os.listdir(scratch.FOLDER)):
        if f not in used:
            os.remove(os.path.join(scratch.FOLDER, f))
            print("removed", f)


if __name__ == "__main__":
    main()
