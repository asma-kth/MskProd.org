/* Typing Expert: start, once the page is ready. */
(function () {
  var root = document.getElementById("ty"), data = document.getElementById("ty-data");
  if (!root || !data) return;
  var app;
  try { app = new App(root, JSON.parse(data.textContent)); } catch (e) { root.setAttribute("data-screen", "broken"); if (window.console) console.error(e); return; }
  root.setAttribute("data-size", ME.set.size);
  app.open(location.hash);
  // for the page's own tests only
  if (/[?&]typing-test\b/.test(location.search)) window.__typing = { app: app, me: function () { return ME; } };
})();
