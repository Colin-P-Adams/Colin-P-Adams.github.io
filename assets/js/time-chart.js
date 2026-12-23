/* Interactive time-series line chart for the Money and Banking book.
   Markup: <div class="time-chart" data-src="/path/data.json" data-label="RGDP ($ trillions)"
             data-divide="1000" data-prefix="$" data-name="Level"
             data-src2="/path/other.json" data-label2="..." data-suffix2="%" data-name2="Growth rate"></div>
   The optional second series gets its own toggle button.
   Optional data-shade="/path/shade.json" (a list of ["YYYY-MM", "YYYY-MM"] periods, e.g. recessions) draws
   gray bands. Optional data-period="month" labels the slider range by month instead of quarter.
   data.json is a list of ["YYYY-MM", value] pairs. Buttons choose how many years to show,
   and a slider moves that window through time. The y-axis rescales to the window. */
(function () {
  var NS = "http://www.w3.org/2000/svg";
  var SPANS = [[2, "2 years"], [5, "5 years"], [10, "10 years"], [25, "25 years"], [0, "All"]];

  function el(tag, attrs, parent) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  }

  function niceStep(range, target) {
    var raw = range / target;
    var p = Math.pow(10, Math.floor(Math.log10(raw)));
    var m = raw / p;
    return (m < 1.5 ? 1 : m < 3 ? 2 : m < 7 ? 5 : 10) * p;
  }

  var MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];

  function toT(s) { return parseInt(s.slice(0, 4), 10) + (parseInt(s.slice(5, 7), 10) - 1) / 12; }

  function label(t, monthly) {
    var y = Math.floor(t + 1e-9);
    if (monthly) return MONTHS[Math.round((t - y) * 12) % 12] + " " + y;
    var q = Math.round((t - y) * 4) + 1;
    return "Q" + q + " " + y;
  }

  function series(box, n, data) {
    var a = function (k) { return box.getAttribute("data-" + k + n); };
    var divide = parseFloat(a("divide") || "1");
    return {
      label: a("label") || "", prefix: a("prefix") || "", suffix: a("suffix") || "", name: a("name") || "",
      pts: data.map(function (d) {
        return [parseInt(d[0].slice(0, 4), 10) + (parseInt(d[0].slice(5, 7), 10) - 1) / 12, d[1] / divide];
      })
    };
  }

  function build(box, all, shade) {
    var monthly = box.getAttribute("data-period") === "month";
    shade = (shade || []).map(function (p) { return [toT(p[0]), toT(p[1]) + 1 / 12]; });
    var list = all.map(function (d, i) { return series(box, i ? String(i + 1) : "", d); });
    var cur = list[0];
    var pts = cur.pts;
    var first = pts[0][0], last = pts[pts.length - 1][0];
    var state = { span: 0, end: last };

    if (list.length > 1) {
      var modes = document.createElement("div");
      modes.className = "time-chart-controls";
      var mbuttons = list.map(function (sr) {
        var b = document.createElement("button");
        b.type = "button";
        b.textContent = sr.name;
        b.addEventListener("click", function () {
          cur = sr; pts = sr.pts; first = pts[0][0]; last = pts[pts.length - 1][0];
          mbuttons.forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
          draw();
        });
        modes.appendChild(b);
        return b;
      });
      mbuttons[0].setAttribute("aria-pressed", "true");
      box.appendChild(modes);
    }

    var controls = document.createElement("div");
    controls.className = "time-chart-controls";
    var buttons = [];
    SPANS.forEach(function (s) {
      var b = document.createElement("button");
      b.type = "button";
      b.textContent = s[1];
      b.addEventListener("click", function () { state.span = s[0]; draw(); });
      controls.appendChild(b);
      buttons.push([s[0], b]);
    });
    box.appendChild(controls);

    var narrow = box.clientWidth < 500;
    var W = narrow ? 420 : 700, H = narrow ? 300 : 380, L = 70, R = 20, T = 15, B = 45;
    var svg = el("svg", { viewBox: "0 0 " + W + " " + H, role: "img" }, box);
    el("title", {}, svg).textContent = box.getAttribute("aria-label") || cur.label;

    var slideWrap = document.createElement("div");
    slideWrap.className = "time-chart-slider";
    var slider = document.createElement("input");
    slider.type = "range";
    slider.step = "0.25";
    slider.setAttribute("aria-label", "Move the time window");
    var range = document.createElement("span");
    slideWrap.appendChild(slider);
    slideWrap.appendChild(range);
    box.appendChild(slideWrap);
    slider.addEventListener("input", function () { state.end = parseFloat(slider.value); draw(); });

    function draw() {
      while (svg.childNodes.length > 1) svg.removeChild(svg.lastChild);
      var span = state.span;
      var lo, hi;
      if (span === 0) {
        lo = first; hi = last;
        slideWrap.style.visibility = "hidden";
      } else {
        slideWrap.style.visibility = "visible";
        slider.min = (first + span).toString();
        slider.max = last.toString();
        state.end = Math.min(Math.max(state.end, first + span), last);
        slider.value = state.end;
        hi = state.end; lo = hi - span;
      }
      buttons.forEach(function (b) { b[1].setAttribute("aria-pressed", b[0] === span ? "true" : "false"); });
      var win = pts.filter(function (p) { return p[0] >= lo - 1e-9 && p[0] <= hi + 1e-9; });
      range.textContent = label(win[0][0], monthly) + " to " + label(win[win.length - 1][0], monthly);

      var vmin = Math.min.apply(null, win.map(function (p) { return p[1]; }));
      var vmax = Math.max.apply(null, win.map(function (p) { return p[1]; }));
      if (span === 0 && vmin > 0) vmin = 0;
      var pad = (vmax - vmin) * 0.08 || 1;
      var step = niceStep(vmax - vmin + 2 * pad, 5);
      var y0 = vmin === 0 ? 0 : Math.floor((vmin - pad) / step) * step;
      var y1 = Math.ceil((vmax + pad) / step) * step;
      var fx = function (t) { return L + (t - lo) / (hi - lo) * (W - L - R); };
      var fy = function (v) { return H - B - (v - y0) / (y1 - y0) * (H - T - B); };
      var dec = step < 1 ? (step < 0.1 ? 2 : 1) : 0;

      shade.forEach(function (p) {
        var a = Math.max(p[0], lo), b = Math.min(p[1], hi);
        if (b > a) el("rect", { x: fx(a), y: T, width: fx(b) - fx(a), height: H - B - T, "class": "shade" }, svg);
      });
      for (var v = y0; v <= y1 + 1e-9; v += step) {
        var vv = Math.abs(v) < 1e-9 ? 0 : v;
        el("line", { x1: L, x2: W - R, y1: fy(vv), y2: fy(vv), "class": vv === 0 && y0 < 0 ? "zero" : "grid" }, svg);
        el("text", { x: L - 8, y: fy(vv) + 5, "text-anchor": "end" }, svg).textContent = cur.prefix + vv.toFixed(dec) + cur.suffix;
      }
      var ystep = span === 0 ? 10 : span >= 25 ? 5 : span >= 10 ? 2 : 1;
      for (var yr = Math.ceil(lo); yr <= hi + 1e-9; yr++) {
        if (yr % ystep !== 0) continue;
        el("line", { x1: fx(yr), x2: fx(yr), y1: H - B, y2: H - B + 6, "class": "axis" }, svg);
        el("text", { x: fx(yr), y: H - B + 24, "text-anchor": "middle" }, svg).textContent = yr;
      }
      el("line", { x1: L, x2: L, y1: T, y2: H - B, "class": "axis" }, svg);
      el("line", { x1: L, x2: W - R, y1: H - B, y2: H - B, "class": "axis" }, svg);
      var d = win.map(function (p, i) { return (i ? "L" : "M") + fx(p[0]).toFixed(1) + "," + fy(p[1]).toFixed(1); }).join("");
      el("path", { d: d, "class": "series" }, svg);
      el("text", { x: 16, y: (T + H - B) / 2, "text-anchor": "middle", transform: "rotate(-90 16 " + (T + H - B) / 2 + ")" }, svg).textContent = cur.label;
    }
    draw();
  }

  function init() {
    var boxes = document.querySelectorAll(".time-chart");
    Array.prototype.forEach.call(boxes, function (box) {
      var srcs = [box.getAttribute("data-src")];
      if (box.getAttribute("data-src2")) srcs.push(box.getAttribute("data-src2"));
      var shadeSrc = box.getAttribute("data-shade");
      if (shadeSrc) srcs.push(shadeSrc);
      Promise.all(srcs.map(function (u) { return fetch(u).then(function (r) { return r.json(); }); })).then(function (all) {
        var fallback = box.querySelector("figure");
        if (fallback) fallback.style.display = "none";
        var shade = shadeSrc ? all.pop() : null;
        build(box, all, shade);
      });
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();
