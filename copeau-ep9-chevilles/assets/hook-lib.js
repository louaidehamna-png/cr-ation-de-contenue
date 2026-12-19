/* Copeau ép. 6, boîte à outils commune aux 3 hooks de 5 s (muets).
   Radiateur en SVG (couleur thermique pilotée par 2 arrêts de dégradé), Copeau (la planche, sans visage),
   flocons, bulles, ondes de chaleur, et les gestes de texte du style pop (ép. 5). Tout passe par la timeline tl. */
window.HK = (function () {
  var NS = "http://www.w3.org/2000/svg", INK = "#1B1B1B", RED = "#FF5A5A", BLUE = "#3A86FF";
  function el(p, tag, a) { var e = document.createElementNS(NS, tag); for (var k in a) e.setAttribute(k, a[k]); p.appendChild(e); return e; }
  function defs(svg) { return svg.querySelector("defs") || el(svg, "defs", {}); }

  /* o = {x, y, w, h, n (colonnes), id, hot (0..1 : part chaude depuis le bas), xray (true = intérieur dessous)} */
  function radiator(svg, o) {
    var g = el(svg, "g", { id: o.id }), R = { o: o, g: g };
    var gr = el(defs(svg), "linearGradient", { id: o.id + "-heat", gradientUnits: "userSpaceOnUse", x1: 0, y1: o.y + o.h, x2: 0, y2: o.y });
    el(gr, "stop", { offset: 0, "stop-color": RED });
    R.s1 = el(gr, "stop", { offset: o.hot, "stop-color": RED });
    R.s2 = el(gr, "stop", { offset: Math.min(1, o.hot + 0.12), "stop-color": BLUE });
    el(gr, "stop", { offset: 1, "stop-color": BLUE });
    // pieds + tuyau d'arrivée avec robinet
    el(g, "rect", { x: o.x + 40, y: o.y + o.h - 20, width: 26, height: 120, fill: INK });
    el(g, "rect", { x: o.x + o.w - 66, y: o.y + o.h - 20, width: 26, height: 120, fill: INK });
    el(g, "rect", { x: o.x - 70, y: o.y + o.h - 70, width: 90, height: 26, fill: INK });
    el(g, "rect", { x: o.x - 82, y: o.y + o.h - 70, width: 26, height: 170, fill: INK });
    el(g, "circle", { cx: o.x - 69, cy: o.y + o.h - 96, r: 30, fill: "#fff", stroke: INK, "stroke-width": 9 });
    el(g, "path", { d: "M" + (o.x - 82) + " " + (o.y + o.h - 106) + " h26 M" + (o.x - 82) + " " + (o.y + o.h - 86) + " h26", stroke: INK, "stroke-width": 6 });
    // ombre + corps
    el(g, "rect", { x: o.x + 14, y: o.y + 14, width: o.w, height: o.h, rx: 28, fill: INK });
    if (o.xray) { // l'intérieur, sous le capot : eau (dégradé) en bas, poche d'air en haut
      R.inner = el(g, "g", {});
      el(R.inner, "rect", { x: o.x, y: o.y, width: o.w, height: o.h, rx: 28, fill: "#24324A", stroke: INK, "stroke-width": 10 });
      var cw0 = (o.w - 40) / o.n;
      R.water = [];
      for (var j = 0; j < o.n; j++) {
        var cx = o.x + 20 + j * cw0 + 8;
        el(R.inner, "rect", { x: cx, y: o.y + 22, width: cw0 - 16, height: o.h - 44, rx: (cw0 - 16) / 2, fill: "#fff", stroke: INK, "stroke-width": 7 });
        R.water.push(el(R.inner, "rect", { x: cx, y: o.y + 22 + (o.h - 44) * (1 - o.hot), width: cw0 - 16, height: (o.h - 44) * o.hot, rx: (cw0 - 16) / 2, fill: RED, stroke: INK, "stroke-width": 7 }));
      }
      // le capot se découpe de haut en bas (clipPath dont le rectangle descend)
      var cp = el(defs(svg), "clipPath", { id: o.id + "-cap" });
      R.capClip = el(cp, "rect", { x: o.x - 20, y: o.y - 20, width: o.w + 40, height: o.h + 40 });
    }
    var cap = el(g, "g", o.xray ? { "clip-path": "url(#" + o.id + "-cap)" } : {});
    el(cap, "rect", { x: o.x, y: o.y, width: o.w, height: o.h, rx: 28, fill: "#fff", stroke: INK, "stroke-width": 10 });
    var cw = (o.w - 40) / o.n;
    for (var i = 0; i < o.n; i++)
      el(cap, "rect", { x: o.x + 20 + i * cw + 6, y: o.y + 22, width: cw - 12, height: o.h - 44, rx: (cw - 12) / 2, fill: "url(#" + o.id + "-heat)", stroke: INK, "stroke-width": 7 });
    R.cap = cap;
    // purgeur, en haut à droite, sur le flanc
    R.vx = o.x + o.w + 22; R.vy = o.y + 44;
    R.valve = el(g, "g", {});
    el(R.valve, "rect", { x: o.x + o.w - 6, y: R.vy - 12, width: 22, height: 24, fill: INK });
    el(R.valve, "circle", { cx: R.vx + 6, cy: R.vy, r: 22, fill: "#D9D4CC", stroke: INK, "stroke-width": 7 });
    el(R.valve, "rect", { x: R.vx - 1, y: R.vy - 7, width: 14, height: 14, fill: INK });
    R.vx += 6;
    return R;
  }
  function heat(tl, R, h, t, d, e) {
    tl.to(R.s1, { attr: { offset: h }, duration: d, ease: e || "power2.inOut" }, t);
    tl.to(R.s2, { attr: { offset: Math.min(1, h + 0.12) }, duration: d, ease: e || "power2.inOut" }, t);
  }
  /* ondes de chaleur qui montent en boucle, de t0 à t1 */
  function waves(tl, svg, xs, yBase, t0, t1, col) {
    xs.forEach(function (x, k) {
      var p = el(svg, "path", { d: "M" + x + " " + yBase + " c 22 -22 -22 -44 0 -66 s -22 -44 0 -66", fill: "none", stroke: col || RED, "stroke-width": 12, "stroke-linecap": "round", opacity: 0 });
      for (var t = t0 + k * 0.27; t < t1; t += 0.9)
        tl.fromTo(p, { y: 10, opacity: 0 }, { keyframes: [{ y: -20, opacity: 1, duration: 0.3, ease: "power1.out" }, { y: -60, opacity: 0, duration: 0.5, ease: "power1.in" }], immediateRender: false }, t);
    });
  }
  function flake(tl, svg, x, y, t, s) {
    s = s || 1;
    var g = el(svg, "g", { opacity: 0 });
    for (var a = 0; a < 3; a++) {
      var r = a * 60 * Math.PI / 180, dx = Math.cos(r) * 34 * s, dy = Math.sin(r) * 34 * s;
      el(g, "path", { d: "M" + (x - dx) + " " + (y - dy) + " L" + (x + dx) + " " + (y + dy), stroke: "#7FC8FF", "stroke-width": 14 * s, "stroke-linecap": "round" });
      el(g, "path", { d: "M" + (x - dx) + " " + (y - dy) + " L" + (x + dx) + " " + (y + dy), stroke: "#fff", "stroke-width": 5 * s, "stroke-linecap": "round" });
    }
    tl.fromTo(g, { opacity: 0, scale: 0.2, rotation: -60, svgOrigin: x + " " + y }, { opacity: 1, scale: 1, rotation: 0, svgOrigin: x + " " + y, duration: 0.3, ease: "back.out(2.6)", immediateRender: false }, t);
    tl.to(g, { rotation: 40, svgOrigin: x + " " + y, duration: 5 - t, ease: "none" }, t + 0.3);
    return g;
  }
  function bubble(svg, x, y, r) { return el(svg, "circle", { cx: x, cy: y, r: r, fill: "#fff", stroke: INK, "stroke-width": 6, opacity: 0 }); }

  /* Copeau : la planche du ép. 5, posée sur une étagère, sans visage */
  function copeau(cam, x, yShelf, w) {
    var h = w * 0.61, d = document.createElement("div");
    d.className = "cop"; d.style.left = x + "px"; d.style.top = yShelf + "px";
    d.innerHTML = '<div class="shelf" style="position:absolute;left:' + (-w * 0.7) + 'px;top:0;width:' + (w * 1.4) + 'px;height:22px;background:#1B1B1B;border-radius:6px"></div>' +
      '<div class="copb" style="left:' + (-w / 2) + 'px;top:' + (-h) + 'px;width:' + w + 'px;height:' + h + 'px">' +
      '<svg viewBox="0 0 360 220" preserveAspectRatio="none">' +
      '<rect x="10" y="20" width="350" height="200" rx="26" fill="#1B1B1B"/>' +
      '<rect x="0" y="0" width="350" height="200" rx="26" fill="#E3A866" stroke="#1B1B1B" stroke-width="9"/>' +
      '<path d="M24 48 C90 30 150 66 220 46 S310 40 330 56" fill="none" stroke="#B9783E" stroke-width="7" stroke-linecap="round"/>' +
      '<path d="M22 100 C80 86 140 118 210 98 S300 92 330 108" fill="none" stroke="#B9783E" stroke-width="7" stroke-linecap="round"/>' +
      '<path d="M24 150 C100 136 160 166 230 148 S305 144 328 156" fill="none" stroke="#B9783E" stroke-width="7" stroke-linecap="round"/>' +
      '<path d="M60 74 C120 62 170 84 240 72" fill="none" stroke="#C98A4D" stroke-width="5" stroke-linecap="round"/>' +
      '<path d="M70 126 C130 116 190 136 270 124" fill="none" stroke="#C98A4D" stroke-width="5" stroke-linecap="round"/>' +
      '<rect class="frost" x="0" y="0" width="350" height="200" rx="26" fill="#9FD6FF" stroke="#1B1B1B" stroke-width="9" opacity="0"/>' +
      '<path class="frost" d="M30 18 l18 22 l14 -20 l16 24 l14 -22 l18 20 l14 -18 l16 22 l14 -20 l18 24 l14 -22 l16 20 l14 -18 l16 22 l14 -20 l18 22 l14 -20 l16 22 l14 -20" fill="none" stroke="#fff" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" opacity="0"/>' +
      '</svg></div>';
    cam.appendChild(d);
    return { el: d, body: d.querySelector(".copb"), frost: d.querySelectorAll(".frost") };
  }
  function shiver(tl, C, t, d) {
    var n = Math.round(d / 0.05);
    tl.fromTo(C.body, { x: -7 }, { x: 7, duration: 0.05, repeat: n, yoyo: true, ease: "none", immediateRender: false }, t);
    tl.set(C.body, { x: 0 }, t + d + 0.05);
  }

  /* gestes de texte (style pop ép. 5) */
  function words(tl, sel, times) {
    var w = document.querySelectorAll(sel + " > span"); gsap.set(w, { opacity: 0, y: 50, scale: 0.7 });
    w.forEach(function (e, i) { tl.to(e, { opacity: 1, y: 0, scale: 1, duration: 0.26, ease: "back.out(2.5)" }, times[i]); });
  }
  function stk(tl, sel, t) { gsap.set(sel, { opacity: 0, scale: 0.2 }); tl.to(sel, { opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }, t); }
  function stamp(tl, sel, t) { gsap.set(sel, { opacity: 0, scale: 2.4 }); tl.to(sel, { opacity: 1, scale: 1, duration: 0.18, ease: "power4.in" }, t); }
  function out(tl, sels, t) { tl.to(sels, { opacity: 0, scale: 0.85, duration: 0.18, ease: "power2.in" }, t); }
  function shake(tl, sel, t, a, n) { tl.fromTo(sel, { x: 0 }, { x: a || 14, duration: 0.04, repeat: n || 5, yoyo: true, ease: "none", immediateRender: false }, t); tl.set(sel, { x: 0 }, t + 0.04 * ((n || 5) + 1)); }
  /* le texte du hook est entier dès la frame 0, et vit (léger rebond) */
  function hookLive(tl, sel) { tl.fromTo(sel, { scale: 1.05 }, { scale: 1, duration: 0.6, ease: "elastic.out(1,.5)", immediateRender: true }, 0); }

  return { el: el, radiator: radiator, heat: heat, waves: waves, flake: flake, bubble: bubble, copeau: copeau, shiver: shiver,
    words: words, stk: stk, stamp: stamp, out: out, shake: shake, hookLive: hookLive, INK: INK, RED: RED, BLUE: BLUE };
})();
