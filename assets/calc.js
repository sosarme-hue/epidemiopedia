/* Epidemiopedia · calculadoras docentes (todo se calcula en el navegador; no se guarda ni se envía nada) */
(function () {
  "use strict";
  var box = document.querySelector(".calc");
  if (!box) return;
  var es = box.getAttribute("data-lang") !== "en";
  var id = +box.getAttribute("data-calc");
  function T(a, b) { return es ? a : b; }
  function f(x, d) { if (!isFinite(x)) return "—"; d = d == null ? 3 : d; return (+x.toFixed(d)).toLocaleString(es ? "es-ES" : "en-GB", { maximumFractionDigits: d }); }
  function pct(x, d) { return isFinite(x) ? f(100 * x, d == null ? 1 : d) + " %" : "—"; }
  var Z = { "90": 1.6449, "95": 1.96, "99": 2.5758 };
  function inp(k, label, v, step) { return '<label class="cf"><span>' + label + '</span><input type="number" inputmode="decimal" data-k="' + k + '" value="' + v + '" step="' + (step || "any") + '" min="0"></label>'; }
  function sel(k, label, opts, v) { return '<label class="cf"><span>' + label + '</span><select data-k="' + k + '">' + opts.map(function (o) { return '<option value="' + o[0] + '"' + (o[0] == v ? " selected" : "") + ">" + o[1] + "</option>"; }).join("") + "</select></label>"; }
  function row(a, b) { return "<tr><th>" + a + "</th><td>" + b + "</td></tr>"; }
  var css = ".calc{background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:18px 18px 8px;margin:18px 0 26px}.calc h3{margin:0 0 4px;font-size:19px}.calc .cnote{font-size:13px;color:var(--mute);margin:4px 0 12px}" +
    ".calc .cgrid2{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin:10px 0}.calc .cf{display:flex;flex-direction:column;gap:3px;font-size:13px;font-weight:600;color:var(--mute)}" +
    ".calc input,.calc select{font:inherit;font-size:16px;padding:7px 9px;border:1px solid var(--line);border-radius:8px;background:var(--card);color:var(--ink);width:100%}" +
    ".calc table{width:100%;border-collapse:collapse;margin:8px 0 12px;font-size:15px;background:var(--card);border-radius:8px;overflow:hidden}.calc th,.calc td{padding:7px 10px;border-bottom:1px solid var(--line);text-align:left}.calc td{font-variant-numeric:tabular-nums;font-weight:700;color:var(--accent2)}" +
    ".calc .t22 td,.calc .t22 th{text-align:center}.calc .t22 input{max-width:110px;margin:auto}.calc canvas{width:100%;height:260px;background:var(--card);border:1px solid var(--line);border-radius:8px}";
  var st = document.createElement("style"); st.textContent = css; document.head.appendChild(st);
  var note = '<p class="cnote">' + T("Herramienta docente: los datos se calculan en tu navegador y no se guardan. No sirve para decisiones clínicas individuales.", "Teaching tool: everything is calculated in your browser and nothing is stored. Not for individual clinical decisions.") + "</p>";
  var C = {
    1: { h: T("Tabla 2×2: riesgo relativo y odds ratio", "2×2 table: relative risk and odds ratio"),
      ui: function () {
        return '<table class="t22"><tr><th></th><th>' + T("Enfermos", "Cases") + "</th><th>" + T("No enfermos", "Non-cases") + "</th></tr><tr><th>" + T("Expuestos", "Exposed") + "</th><td>" + inp("a", "a", 30) + "</td><td>" + inp("b", "b", 70) + "</td></tr><tr><th>" + T("No expuestos", "Unexposed") + "</th><td>" + inp("c", "c", 10) + "</td><td>" + inp("d", "d", 90) + "</td></tr></table>" + sel("z", T("Confianza", "Confidence"), [["90", "90 %"], ["95", "95 %"], ["99", "99 %"]], "95");
      },
      run: function (v) {
        var a = v.a, b = v.b, c = v.c, d = v.d, z = Z[v.z], r1 = a / (a + b), r0 = c / (c + d), rr = r1 / r0, or = a * d / (b * c);
        var sr = Math.sqrt(1 / a - 1 / (a + b) + 1 / c - 1 / (c + d)), so = Math.sqrt(1 / a + 1 / b + 1 / c + 1 / d), rd = r1 - r0, nn = 1 / Math.abs(rd);
        var af = (rr - 1) / rr;
        return row(T("Riesgo en expuestos", "Risk in exposed"), pct(r1)) + row(T("Riesgo en no expuestos", "Risk in unexposed"), pct(r0)) +
          row(T("Riesgo relativo (RR)", "Relative risk (RR)"), f(rr, 2) + " (IC " + v.z + " %: " + f(rr * Math.exp(-z * sr), 2) + "–" + f(rr * Math.exp(z * sr), 2) + ")") +
          row("Odds ratio (OR)", f(or, 2) + " (IC " + v.z + " %: " + f(or * Math.exp(-z * so), 2) + "–" + f(or * Math.exp(z * so), 2) + ")") +
          row(T("Diferencia de riesgos", "Risk difference"), pct(rd)) + row(rd >= 0 ? T("Número necesario para dañar (NNH)", "Number needed to harm (NNH)") : T("Número necesario a tratar (NNT)", "Number needed to treat (NNT)"), f(Math.ceil(nn), 0)) +
          (rr > 1 ? row(T("Fracción atribuible en expuestos", "Attributable fraction in exposed"), pct(af)) : "");
      } },
    2: { h: T("Sensibilidad, especificidad y valores predictivos", "Sensitivity, specificity and predictive values"),
      ui: function () { return '<div class="cgrid2">' + inp("se", T("Sensibilidad (%)", "Sensitivity (%)"), 90) + inp("sp", T("Especificidad (%)", "Specificity (%)"), 95) + inp("p", T("Prevalencia (%)", "Prevalence (%)"), 2) + inp("n", T("Población", "Population"), 10000, 1) + "</div>"; },
      run: function (v) {
        var se = v.se / 100, sp = v.sp / 100, p = v.p / 100, n = v.n, vp = n * p * se, fn = n * p * (1 - se), fp = n * (1 - p) * (1 - sp), vn = n * (1 - p) * sp;
        return row(T("Verdaderos positivos", "True positives"), f(vp, 0)) + row(T("Falsos positivos", "False positives"), f(fp, 0)) + row(T("Falsos negativos", "False negatives"), f(fn, 0)) + row(T("Verdaderos negativos", "True negatives"), f(vn, 0)) +
          row(T("Valor predictivo positivo", "Positive predictive value"), pct(vp / (vp + fp))) + row(T("Valor predictivo negativo", "Negative predictive value"), pct(vn / (vn + fn), 2)) +
          row(T("Cociente de probabilidad positivo", "Positive likelihood ratio"), f(se / (1 - sp), 1)) + row(T("Cociente de probabilidad negativo", "Negative likelihood ratio"), f((1 - se) / sp, 2));
      } },
    3: { h: T("Estandarización directa de tasas", "Direct standardisation of rates"),
      ui: function () {
        var g = [["0–39", 2, 30000, 0.55], ["40–64", 15, 20000, 0.30], ["65+", 120, 15000, 0.15]], h = '<table><tr><th>' + T("Edad", "Age") + "</th><th>" + T("Casos", "Cases") + "</th><th>" + T("Población", "Population") + "</th><th>" + T("Peso estándar", "Standard weight") + "</th></tr>";
        g.forEach(function (r, i) { h += "<tr><th>" + r[0] + "</th><td>" + inp("c" + i, "", r[1]) + "</td><td>" + inp("n" + i, "", r[2]) + "</td><td>" + inp("w" + i, "", r[3]) + "</td></tr>"; });
        return h + "</table>";
      },
      run: function (v) {
        var cr = 0, tc = 0, tn = 0, sw = 0, as = 0;
        for (var i = 0; i < 3; i++) { tc += v["c" + i]; tn += v["n" + i]; sw += v["w" + i]; as += v["w" + i] * v["c" + i] / v["n" + i]; }
        cr = tc / tn;
        return row(T("Tasa bruta por 100.000", "Crude rate per 100,000"), f(cr * 1e5, 1)) + row(T("Tasa estandarizada por 100.000", "Age-standardised rate per 100,000"), f(as / sw * 1e5, 1)) +
          row(T("Suma de pesos", "Sum of weights"), f(sw, 2) + (Math.abs(sw - 1) > 0.001 ? T(" (se reescala a 1)", " (rescaled to 1)") : ""));
      } },
    4: { h: T("Tamaño muestral", "Sample size"),
      ui: function () { return '<div class="cgrid2">' + sel("t", T("Objetivo", "Aim"), [["p", T("Estimar una proporción", "Estimate a proportion")], ["c", T("Comparar dos proporciones", "Compare two proportions")]], "p") + inp("p1", T("Proporción esperada / grupo 1 (%)", "Expected proportion / group 1 (%)"), 20) + inp("p2", T("Proporción grupo 2 (%)", "Proportion group 2 (%)"), 10) + inp("e", T("Precisión ± (%)", "Precision ± (%)"), 5) + sel("z", T("Confianza", "Confidence"), [["90", "90 %"], ["95", "95 %"], ["99", "99 %"]], "95") + sel("pw", T("Potencia", "Power"), [["0.8416", "80 %"], ["1.2816", "90 %"]], "0.8416") + inp("l", T("Pérdidas previstas (%)", "Expected losses (%)"), 10) + "</div>"; },
      run: function (v) {
        var z = Z[v.z], p1 = v.p1 / 100, p2 = v.p2 / 100, l = v.l / 100, n;
        if (v.t === "p") n = z * z * p1 * (1 - p1) / Math.pow(v.e / 100, 2);
        else { var pm = (p1 + p2) / 2, zb = +v.pw; n = Math.pow(z * Math.sqrt(2 * pm * (1 - pm)) + zb * Math.sqrt(p1 * (1 - p1) + p2 * (1 - p2)), 2) / Math.pow(p1 - p2, 2); }
        var nl = n / (1 - l);
        return row(v.t === "p" ? T("Tamaño necesario", "Required size") : T("Tamaño por grupo", "Size per group"), f(Math.ceil(n), 0)) + row(T("Con pérdidas", "Allowing for losses"), f(Math.ceil(nl), 0));
      } },
    5: { h: T("Número necesario a tratar (NNT)", "Number needed to treat (NNT)"),
      ui: function () { return '<div class="cgrid2">' + inp("rc", T("Riesgo en el grupo control (%)", "Risk in control group (%)"), 10) + inp("rt", T("Riesgo en el grupo tratado (%)", "Risk in treated group (%)"), 7) + "</div>"; },
      run: function (v) {
        var rc = v.rc / 100, rt = v.rt / 100, arr = rc - rt;
        return row(T("Reducción absoluta del riesgo", "Absolute risk reduction"), pct(arr)) + row(T("Riesgo relativo", "Relative risk"), f(rt / rc, 2)) + row(T("Reducción relativa del riesgo", "Relative risk reduction"), pct(arr / rc)) +
          row(arr >= 0 ? "NNT" : "NNH", f(Math.ceil(1 / Math.abs(arr)), 0));
      } },
    6: { h: T("Simulador SIR de una epidemia", "SIR epidemic simulator"),
      ui: function () { return '<div class="cgrid2">' + inp("r0", "R0", 2.5) + inp("d", T("Días contagioso", "Infectious days"), 7) + inp("n", T("Población", "Population"), 100000, 1) + inp("i0", T("Casos iniciales", "Initial cases"), 10, 1) + inp("v", T("Inmunes al inicio (%)", "Immune at start (%)"), 0) + inp("t", T("Días a simular", "Days to simulate"), 180, 1) + '</div><canvas width="900" height="300"></canvas>'; },
      run: function (v, el) {
        var g = 1 / v.d, b = v.r0 * g, N = v.n, S = N * (1 - v.v / 100) - v.i0, I = v.i0, R = N * v.v / 100, dt = 0.1, pk = 0, pkd = 0, data = [];
        for (var t = 0; t <= v.t; t += dt) {
          if (Math.abs(t - Math.round(t)) < dt / 2) data.push([S, I, R]);
          var ni = b * S * I / N * dt, nr = g * I * dt; S -= ni; I += ni - nr; R += nr; if (I > pk) { pk = I; pkd = t; }
        }
        var cv = el.querySelector("canvas"), x = cv.getContext("2d"), W = cv.width, H = cv.height, cs = getComputedStyle(document.documentElement);
        x.clearRect(0, 0, W, H);
        [["#5b8fd1", 0], ["#e0664d", 1], ["#4a9b6e", 2]].forEach(function (c) { x.strokeStyle = c[0]; x.lineWidth = 3; x.beginPath(); data.forEach(function (p, k) { var X = 30 + k / (data.length - 1) * (W - 40), Y = H - 20 - p[c[1]] / N * (H - 40); k ? x.lineTo(X, Y) : x.moveTo(X, Y); }); x.stroke(); });
        x.fillStyle = cs.getPropertyValue("--mute") || "#666"; x.font = "15px sans-serif";
        x.fillText(T("Susceptibles", "Susceptible"), 40, 18); x.fillStyle = "#e0664d"; x.fillText(T("Infectados", "Infected"), 160, 18); x.fillStyle = "#4a9b6e"; x.fillText(T("Recuperados", "Recovered"), 260, 18);
        var last = data[data.length - 1], re = v.r0 * (1 - v.v / 100);
        return row(T("R efectivo al inicio", "Effective R at start"), f(re, 2)) + row(T("Pico de infectados", "Peak infected"), f(pk, 0) + " (" + T("día ", "day ") + f(pkd, 0) + ")") +
          row(T("Han pasado la infección al final", "Ever infected by the end"), pct((last[2] - N * v.v / 100 + last[1]) / N)) + row(T("Umbral de inmunidad de grupo", "Herd immunity threshold"), pct(1 - 1 / v.r0));
      } },
    7: { h: T("Umbral de inmunidad de grupo", "Herd immunity threshold"),
      ui: function () { return '<div class="cgrid2">' + inp("r0", "R0", 15) + inp("e", T("Efectividad de la vacuna (%)", "Vaccine effectiveness (%)"), 97) + inp("c", T("Cobertura actual (%)", "Current coverage (%)"), 92) + "</div>"; },
      run: function (v) {
        var h = 1 - 1 / v.r0, vc = h / (v.e / 100), re = v.r0 * (1 - v.c / 100 * v.e / 100);
        return row(T("Umbral de inmunidad (1 − 1/R0)", "Immunity threshold (1 − 1/R0)"), pct(h)) + row(T("Cobertura vacunal necesaria", "Vaccine coverage needed"), vc > 1 ? T("más del 100 %: no alcanzable solo con esta vacuna", "over 100%: not reachable with this vaccine alone") : pct(vc)) +
          row(T("R efectivo con la cobertura actual", "Effective R at current coverage"), f(re, 2) + (re < 1 ? T(" (la transmisión se apaga)", " (transmission dies out)") : T(" (puede haber brotes)", " (outbreaks possible)")));
      } },
    8: { h: T("Intervalo de confianza de una proporción o una tasa", "Confidence interval for a proportion or rate"),
      ui: function () { return '<div class="cgrid2">' + sel("t", T("Tipo", "Type"), [["p", T("Proporción (Wilson)", "Proportion (Wilson)")], ["r", T("Tasa (Poisson)", "Rate (Poisson)")]], "p") + inp("x", T("Casos", "Cases"), 45, 1) + inp("n", T("Total / personas-año", "Total / person-years"), 300) + sel("z", T("Confianza", "Confidence"), [["90", "90 %"], ["95", "95 %"], ["99", "99 %"]], "95") + "</div>"; },
      run: function (v) {
        var z = Z[v.z], x = v.x, n = v.n;
        if (v.t === "p") { var p = x / n, dn = 1 + z * z / n, ce = (p + z * z / (2 * n)) / dn, hw = z * Math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / dn; return row(T("Proporción", "Proportion"), pct(p)) + row("IC " + v.z + " %", pct(ce - hw) + " – " + pct(ce + hw)); }
        var lo = x === 0 ? 0 : x * Math.pow(1 - 1 / (9 * x) - z / (3 * Math.sqrt(x)), 3), hi = (x + 1) * Math.pow(1 - 1 / (9 * (x + 1)) + z / (3 * Math.sqrt(x + 1)), 3);
        return row(T("Tasa por 1.000", "Rate per 1,000"), f(x / n * 1000, 2)) + row("IC " + v.z + " %", f(lo / n * 1000, 2) + " – " + f(hi / n * 1000, 2));
      } }
  };
  var c = C[id]; if (!c) return;
  box.innerHTML = "<h3>" + c.h + "</h3>" + note + c.ui() + '<table class="cres" aria-live="polite"></table>';
  var out = box.querySelector(".cres");
  function go() {
    var v = {}; box.querySelectorAll("[data-k]").forEach(function (e) { v[e.getAttribute("data-k")] = e.tagName === "SELECT" ? e.value : parseFloat(String(e.value).replace(",", ".")); });
    try { out.innerHTML = c.run(v, box); } catch (e) { out.innerHTML = ""; }
  }
  box.addEventListener("input", go); go();
})();
