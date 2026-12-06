/* Screenshot: turns a result on the page into a picture a student can paste
   into a class notebook.

   Everything happens in the browser. The result is copied with the styles the
   browser has worked out for it, its fonts and pictures are folded in, and
   the copy is drawn as an SVG onto a canvas. The PNG goes on the clipboard,
   or is saved as a file where a browser does not let pages copy pictures.
   Nothing is sent anywhere.

   A button with data-snap takes a picture of its closest data-snap-target
   (a CSS selector), or of the element MskSnap.take is given. Parts marked
   data-snap-skip, and the button itself, are left out. */
(function () {
  "use strict";

  var SVGNS = "http://www.w3.org/2000/svg";
  var CAMERA = '<svg class="icon" aria-hidden="true" focusable="false"><use href="#i-camera"></use></svg>';
  // what an SVG part inside a drawing needs: its paint, not its box
  var SVG_PROPS = ["fill", "fill-opacity", "fill-rule", "stroke", "stroke-width", "stroke-opacity", "stroke-linecap",
    "stroke-linejoin", "stroke-dasharray", "stroke-dashoffset", "stroke-miterlimit", "opacity", "visibility", "display",
    "color", "transform", "transform-origin", "transform-box", "translate", "rotate", "scale", "filter", "clip-path",
    "mask", "mix-blend-mode", "font-family", "font-size", "font-weight", "font-style", "letter-spacing", "text-anchor",
    "dominant-baseline", "paint-order", "stop-color", "stop-opacity", "vector-effect", "overflow"];
  var REF_PROPS = { "fill": 1, "stroke": 1, "filter": 1, "clip-path": 1, "mask": 1, "marker-start": 1, "marker-mid": 1, "marker-end": 1 };
  var IMG_PROPS = { "background-image": 1, "border-image-source": 1, "list-style-image": 1, "mask-image": 1, "-webkit-mask-image": 1 };
  var seq = 0;
  var cache = {};
  // a part left out of the copy: its box goes, so the boxes around it must shrink
  var GONE = { gone: true };

  function skipProp(p) {
    return p.indexOf("animation") === 0 || p.indexOf("transition") === 0 || p.indexOf("-webkit-animation") === 0 ||
      p.indexOf("-webkit-transition") === 0 || p === "will-change" || p === "cursor" || p === "content" ||
      p === "caret-color" || p === "view-transition-name";
  }

  function dataUrl(url) {
    if (/^data:/.test(url)) return Promise.resolve(url);
    if (cache[url]) return cache[url];
    cache[url] = fetch(url, { credentials: "same-origin" }).then(function (r) {
      if (!r.ok) throw new Error("not found");
      return r.blob();
    }).then(function (blob) {
      return new Promise(function (ok, bad) {
        var fr = new FileReader();
        fr.onload = function () { ok(fr.result); };
        fr.onerror = bad;
        fr.readAsDataURL(blob);
      });
    });
    cache[url].catch(function () { delete cache[url]; });
    return cache[url];
  }
  function within(p, ms) {
    return Promise.race([p, new Promise(function (ok, bad) { setTimeout(function () { bad(new Error("timed out")); }, ms); })]);
  }

  /* One element's computed style as text. url(...) values are fixed up:
     a reference into the page keeps only its #id, which the copy carries;
     a picture is noted, to be folded in as a data URL. */
  function styleText(cs, props, el, pics) {
    var out = [];
    for (var i = 0; i < props.length; i++) {
      var p = props[i];
      if (skipProp(p)) continue;
      var v = cs.getPropertyValue(p);
      if (v === "" || v === undefined) continue;
      if (v.indexOf("url(") >= 0) {
        if (REF_PROPS[p]) v = v.replace(/url\((["']?)[^"')#]*#([^"')]+)\1\)/g, 'url("#$2")');
        else if (IMG_PROPS[p] && pics) pics.push({ el: el, prop: p, value: v });
      }
      out.push(p + ":" + v);
    }
    out.push("animation:none", "transition:none");
    return out.join(";");
  }
  function allProps(cs) {
    var list = [];
    for (var i = 0; i < cs.length; i++) list.push(cs[i]);
    return list;
  }

  /* The copy: walk the original and the copy side by side. */
  function copyTree(orig, opts, ctx) {
    if (orig.nodeType === 3) return orig.cloneNode(false);
    if (orig.nodeType !== 1) return null;
    var tag = orig.tagName.toLowerCase();
    if (tag === "script" || tag === "template" || tag === "noscript" || tag === "iframe" || tag === "video") return null;
    var cs = window.getComputedStyle(orig);
    if (cs.display === "none") return null;
    if (orig.hasAttribute("data-snap-skip") || orig.hasAttribute("data-snap") || orig.classList.contains("snap-msg") ||
        (opts.skip && orig.matches && orig.matches(opts.skip))) return GONE;
    var isSvg = orig.namespaceURI === SVGNS;
    var outer = isSvg && tag === "svg" && !(orig.parentNode && orig.parentNode.namespaceURI === SVGNS);
    var clone;

    if (tag === "textarea") {
      clone = document.createElement("div");
      clone.setAttribute("style", styleText(cs, allProps(cs), clone, null) +
        ";height:auto;min-height:" + cs.height + ";overflow:visible;white-space:pre-wrap;overflow-wrap:anywhere");
      clone.textContent = orig.value;
      clone.__snapChanged = true;
      return clone;
    }
    if (tag === "canvas") {
      clone = document.createElement("img");
      try { clone.setAttribute("src", orig.toDataURL("image/png")); } catch (e) { clone = document.createElement("div"); }
      clone.setAttribute("style", styleText(cs, allProps(cs), clone, null));
      return clone;
    }

    clone = orig.cloneNode(false);
    if (!isSvg) clone.removeAttribute("id");
    clone.removeAttribute("class");
    if (isSvg && orig.getAttribute("class")) clone.setAttribute("class", orig.getAttribute("class"));
    clone.setAttribute("style", styleText(cs, isSvg && !outer ? SVG_PROPS : allProps(cs), clone, ctx.pics));
    if (orig.hasAttribute("data-snap-text")) clone.textContent = orig.getAttribute("data-snap-text");

    if (tag === "input") {
      if (orig.type === "checkbox" || orig.type === "radio") {
        if (orig.checked) clone.setAttribute("checked", ""); else clone.removeAttribute("checked");
      } else clone.setAttribute("value", orig.value);
    }
    if (tag === "img") {
      var src = orig.currentSrc || orig.src;
      if (src) ctx.imgs.push({ el: clone, src: src });
      clone.removeAttribute("srcset");
      clone.removeAttribute("loading");
    }
    if (!isSvg) {
      ["::before", "::after"].forEach(function (pe) {
        var ps = window.getComputedStyle(orig, pe);
        var content = ps.getPropertyValue("content");
        if (!content || content === "none" || content === "normal") return;
        var cls = "snap-p" + (++seq);
        clone.setAttribute("class", ((clone.getAttribute("class") || "") + " " + cls).trim());
        ctx.css.push("." + cls + pe + "{content:" + content + ";" + styleText(ps, allProps(ps), null, null) + "}");
      });
    }
    if (orig.hasAttribute("data-snap-text")) return clone;
    var kids = tag === "select" ? [] : orig.childNodes, changed = false;
    for (var i = 0; i < kids.length; i++) {
      var c = copyTree(kids[i], opts, ctx);
      if (c === GONE) changed = true;
      else if (c) { clone.appendChild(c); if (c.__snapChanged) changed = true; }
    }
    if (changed) {
      // sizes the browser worked out included what is now left out
      clone.style.setProperty("height", "auto");
      clone.style.setProperty("block-size", "auto");
      clone.style.setProperty("grid-template-rows", "none");
      clone.__snapChanged = true;
    }
    if (tag === "select") {
      // only the chosen option, as text in a box that looks like the select
      var opt = orig.options[orig.selectedIndex];
      var box = document.createElement("span");
      box.setAttribute("style", clone.getAttribute("style") + ";display:inline-block;appearance:none;-webkit-appearance:none");
      box.textContent = opt ? opt.textContent : "";
      box.__snapChanged = true;
      return box;
    }
    return clone;
  }

  /* Drawings on the page share gradients and icons kept elsewhere on it:
     the copy takes a copy of each one it points at. */
  function refsIn(node, out) {
    var walk = [node];
    while (walk.length) {
      var n = walk.pop();
      if (n.nodeType !== 1) continue;
      for (var a = 0; a < n.attributes.length; a++) {
        var v = n.attributes[a].value, m;
        if ((n.attributes[a].name === "href" || n.attributes[a].name === "xlink:href") && v.charAt(0) === "#") out[v.slice(1)] = 1;
        var re = /url\((["']?)#([^"')]+)\1\)/g;
        while ((m = re.exec(v))) out[m[2]] = 1;
      }
      for (var c = n.firstChild; c; c = c.nextSibling) walk.push(c);
    }
    return out;
  }
  function defsFor(clone) {
    var have = {}, need = refsIn(clone, {}), defs = null, guard = 0;
    Array.prototype.forEach.call(clone.querySelectorAll("[id]"), function (n) { have[n.id] = 1; });
    var todo = Object.keys(need);
    while (todo.length && guard++ < 400) {
      var id = todo.pop();
      if (have[id]) continue;
      have[id] = 1;
      var src = document.getElementById(id);
      if (!src || src.namespaceURI !== SVGNS) continue;
      var copy = src.cloneNode(true);
      if (!defs) defs = document.createElementNS(SVGNS, "defs");
      defs.appendChild(copy);
      Object.keys(refsIn(copy, {})).forEach(function (k) { if (!have[k]) todo.push(k); });
    }
    if (!defs) return null;
    var svg = document.createElementNS(SVGNS, "svg");
    svg.setAttribute("width", "0");
    svg.setAttribute("height", "0");
    svg.setAttribute("aria-hidden", "true");
    svg.setAttribute("style", "position:absolute;width:0;height:0;overflow:hidden");
    svg.appendChild(defs);
    return svg;
  }

  /* The page's own fonts, as data URLs, for the families the copy uses. */
  function fontCss(families, wide) {
    var rules = [];
    Array.prototype.forEach.call(document.styleSheets, function (sh) {
      var list;
      try { list = sh.cssRules; } catch (e) { return; }
      if (!list) return;
      Array.prototype.forEach.call(list, function (r) {
        if (r.type !== 5) return;  // CSSRule.FONT_FACE_RULE
        var fam = (r.style.getPropertyValue("font-family") || "").replace(/["']/g, "").trim().toLowerCase();
        if (!families[fam]) return;
        var range = r.style.getPropertyValue("unicode-range") || "";
        if (range && range.indexOf("U+0-FF") < 0 && range.toUpperCase().indexOf("U+0000-00FF") < 0 && !wide) return;
        rules.push({ css: r.cssText, base: sh.href || location.href });
      });
    });
    return Promise.all(rules.map(function (r) {
      var urls = [], re = /url\((["']?)([^"')]+)\1\)/g, m;
      while ((m = re.exec(r.css))) urls.push(m[2]);
      return Promise.all(urls.map(function (u) {
        var abs = new URL(u, r.base).href;
        return dataUrl(abs).then(function (d) { return [u, d]; }, function () { return [u, null]; });
      })).then(function (pairs) {
        var css = r.css;
        pairs.forEach(function (p) { if (p[1]) css = css.split(p[0]).join(p[1]); });
        return css;
      });
    })).then(function (list) { return list.join("\n"); });
  }

  function backdrop(el) {
    for (var n = el; n && n.nodeType === 1; n = n.parentElement) {
      var cs = window.getComputedStyle(n);
      var col = cs.backgroundColor, img = cs.backgroundImage;
      var clear = !col || col === "transparent" || /rgba\(.*,\s*0\)$/.test(col);
      if (!clear || (img && img !== "none")) return { color: clear ? "#ffffff" : col, image: img && img.indexOf("url(") < 0 ? img : "none" };
    }
    return { color: "#ffffff", image: "none" };
  }

  function today() {
    try { return new Date().toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric" }); }
    catch (e) { return ""; }
  }

  /* The picture, as a PNG blob. */
  function render(target, opts) {
    opts = opts || {};
    try {
      if (target.getAnimations) target.getAnimations({ subtree: true }).forEach(function (a) {
        try { if (a.effect && a.effect.getComputedTiming().iterations !== Infinity) a.finish(); } catch (e) {}
      });
    } catch (e) {}
    var ctx = { css: [], pics: [], imgs: [] };
    var rect = target.getBoundingClientRect();
    var width = Math.max(200, Math.ceil(rect.width));
    var root = copyTree(target, opts, ctx);
    if (!root || root === GONE) return Promise.reject(new Error("nothing to show"));
    var own = window.getComputedStyle(target), bg = backdrop(target);
    var bare = (own.backgroundImage === "none" || !own.backgroundImage) &&
      (own.backgroundColor === "transparent" || /rgba\(.*,\s*0\)$/.test(own.backgroundColor));
    root.setAttribute("style", root.getAttribute("style") + ";margin:0;position:relative;left:auto;top:auto;right:auto;" +
      "bottom:auto;transform:none;translate:none;scale:none;rotate:none;opacity:1;width:" + width + "px;height:auto;" +
      "max-height:none;min-height:0;grid-template-rows:none;box-sizing:border-box" + (bare ? ";background-color:" + bg.color +
      ";background-image:" + bg.image + ";padding-bottom:" + Math.max(28, parseFloat(own.paddingBottom) || 0) + "px" : ""));
    var defs = defsFor(root);
    if (defs) root.insertBefore(defs, root.firstChild);

    var pad = 14, W = width + pad * 2;
    var wrap = document.createElement("div");
    wrap.setAttribute("style", "box-sizing:border-box;width:" + W + "px;padding:" + pad + "px;background:#ffffff;" +
      "font-family:Inter,system-ui,sans-serif");
    var cap = document.createElement("div");
    cap.setAttribute("style", "font:600 14px/1.4 Inter,system-ui,sans-serif;color:#334155;margin:0 0 10px;" +
      "overflow-wrap:anywhere");
    cap.textContent = ["MskProd Computing", opts.caption, today()].filter(Boolean).join(" · ");
    wrap.appendChild(cap);
    wrap.appendChild(root);

    // measure the copy as the browser lays it out, out of sight
    var style = document.createElement("style");
    style.textContent = ctx.css.join("\n");
    wrap.insertBefore(style, wrap.firstChild);
    var host = document.createElement("div");
    host.setAttribute("aria-hidden", "true");
    host.setAttribute("style", "position:fixed;left:-100000px;top:0;width:" + W + "px;pointer-events:none;contain:layout");
    host.appendChild(wrap);
    document.body.appendChild(host);
    var H = Math.ceil(wrap.getBoundingClientRect().height);
    document.body.removeChild(host);

    var families = {}, text = wrap.textContent || "";
    [wrap].concat(Array.prototype.slice.call(wrap.querySelectorAll("*"))).forEach(function (n) {
      var m = /font-family:\s*([^;]+)/.exec(n.getAttribute("style") || "");
      if (m) m[1].split(",").forEach(function (f) { families[f.replace(/["']/g, "").trim().toLowerCase()] = 1; });
    });
    var wide = /[^\u0000-ÿ]/.test(text);

    var jobs = [within(fontCss(families, wide), 8000).then(function (css) { style.textContent = css + "\n" + style.textContent; }, function () {})];
    ctx.imgs.forEach(function (it) {
      jobs.push(within(dataUrl(it.src), 8000).then(function (d) { it.el.setAttribute("src", d); }, function () { it.el.removeAttribute("src"); }));
    });
    ctx.pics.forEach(function (it) {
      var urls = [], re = /url\((["']?)([^"')]+)\1\)/g, m;
      while ((m = re.exec(it.value))) urls.push(m[2]);
      jobs.push(Promise.all(urls.map(function (u) {
        return within(dataUrl(new URL(u, location.href).href), 8000).then(function (d) { return [u, d]; }, function () { return [u, ""]; });
      })).then(function (pairs) {
        var v = it.value;
        pairs.forEach(function (p) { v = v.split(p[0]).join(p[1]); });
        if (/url\(["']?["']?\)/.test(v)) v = "none";
        it.el.setAttribute("style", it.el.getAttribute("style").split(it.prop + ":" + it.value).join(it.prop + ":" + v));
      }));
    });

    return Promise.all(jobs).then(function () {
      var scale = Math.min(2, Math.max(1, window.devicePixelRatio || 1));
      var maxArea = 16000000;
      if (W * H * scale * scale > maxArea) scale = Math.max(0.5, Math.sqrt(maxArea / (W * H)));
      var sw = Math.floor(W * scale), sh = Math.floor(H * scale);
      var xml = new XMLSerializer().serializeToString(wrap);
      var svg = '<svg xmlns="' + SVGNS + '" width="' + sw + '" height="' + sh + '" viewBox="0 0 ' + W + " " + H + '">' +
        '<foreignObject x="0" y="0" width="' + W + '" height="' + H + '">' + xml + "</foreignObject></svg>";
      var url = "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg);
      // some browsers only draw an SVG's fonts and pictures once it has been decoded:
      // load it, then load it again and draw that
      return load(url).then(function () { return load(url); }).then(function (img) {
        var canvas = document.createElement("canvas");
        canvas.width = sw;
        canvas.height = sh;
        var g = canvas.getContext("2d");
        g.fillStyle = "#ffffff";
        g.fillRect(0, 0, sw, sh);
        g.drawImage(img, 0, 0, sw, sh);
        return new Promise(function (ok, bad) {
          canvas.toBlob(function (b) { if (b) ok(b); else bad(new Error("no picture")); }, "image/png");
        });
      });
    });
  }
  function load(url) {
    return new Promise(function (ok, bad) {
      var img = new Image();
      img.onload = function () {
        if (img.decode) img.decode().then(function () { ok(img); }, function () { ok(img); });
        else ok(img);
      };
      img.onerror = function () { bad(new Error("could not draw")); };
      img.src = url;
    });
  }

  function save(blob, name) {
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = name || "screenshot.png";
    document.body.appendChild(a);
    a.click();
    setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 1000);
    return "saved";
  }

  /* Copy the picture, or save it if this browser will not let a page copy
     pictures. The copy is started straight away, inside the click, because
     some browsers only allow it there; the picture follows when it is ready. */
  function take(target, opts) {
    opts = opts || {};
    var blobP = render(target, opts);
    var canCopy = !!(navigator.clipboard && navigator.clipboard.write && window.ClipboardItem && window.isSecureContext);
    function fallback() { return blobP.then(function (b) { return save(b, opts.name); }); }
    if (!canCopy || opts.save) return fallback();
    var first;
    try { first = navigator.clipboard.write([new window.ClipboardItem({ "image/png": blobP })]); }
    catch (e) { first = Promise.reject(e); }
    return first.then(function () { return "copied"; }, function () {
      return blobP.then(function (b) {
        return navigator.clipboard.write([new window.ClipboardItem({ "image/png": b })]).then(function () { return "copied"; },
          function () { return save(b, opts.name); });
      });
    });
  }

  var MESSAGES = {
    copied: "Screenshot copied. Paste it into your class notebook.",
    saved: "Screenshot saved as a picture. Add it to your class notebook.",
    failed: "The screenshot did not work in this browser. Use your device's screenshot keys instead."
  };
  function say(btn, kind) {
    var msg = btn.nextElementSibling && btn.nextElementSibling.classList.contains("snap-msg") ? btn.nextElementSibling : null;
    if (!msg) {
      msg = document.createElement("span");
      msg.className = "snap-msg";
      msg.setAttribute("role", "status");
      btn.parentNode.insertBefore(msg, btn.nextSibling);
    }
    msg.textContent = MESSAGES[kind] || kind;
  }

  /* The button itself, for scripts that draw a result. */
  function button(cls, target, caption) {
    var b = document.createElement("button");
    b.type = "button";
    b.className = (cls || "") + " snap-btn";
    b.setAttribute("data-snap", "");
    if (target) b.setAttribute("data-snap-target", target);
    if (caption) b.setAttribute("data-snap-caption", caption);
    b.innerHTML = CAMERA + " Screenshot";
    return b;
  }

  function run(btn, target, opts) {
    // busy, not disabled: a disabled button would lose the keyboard focus
    if (!target || btn.getAttribute("aria-busy") === "true") return Promise.resolve();
    btn.setAttribute("aria-busy", "true");
    return take(target, opts).then(function (kind) { say(btn, kind); }, function () { say(btn, "failed"); })
      .then(function () { btn.removeAttribute("aria-busy"); });
  }

  document.addEventListener("click", function (e) {
    var btn = e.target.closest ? e.target.closest("[data-snap]") : null;
    if (!btn || btn.hasAttribute("data-snap-own")) return;
    var sel = btn.getAttribute("data-snap-target");
    var target = sel ? btn.closest(sel) : null;
    var caption = btn.getAttribute("data-snap-caption");
    if (!caption && target && target.classList.contains("examq")) {
      var h1 = document.querySelector("h1"), n = target.querySelector(".examq-head .n");
      caption = (h1 ? h1.textContent.trim() : "") + (n ? ", question " + n.textContent.trim() : "");
    }
    run(btn, target, { caption: caption });
  });

  window.MskSnap = { render: render, take: take, button: button, run: run, messages: MESSAGES };
})();
