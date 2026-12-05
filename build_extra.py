"""Epidemiopedia · páginas especiales: portada, páginas del proyecto, congresos y 404."""
import html, json, os, re, unicodedata

esc = html.escape
ROOT = os.path.dirname(os.path.abspath(__file__))


def slugify(s):
    s = unicodedata.normalize("NFD", s.lower())
    s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def catalogo():
    rows = []
    for line in open(os.path.join(ROOT, "CATALOGO.txt"), encoding="utf-8"):
        if "|" in line and not line.startswith("#"):
            rows.append(line.rstrip("\n").split("|"))
    return rows


def build(lang, g, allsec, search):
    for slug, _ in g["PROJECT"][lang]:
        if os.path.exists(os.path.join(g["SRC"], lang, "pages", slug + ".md")):
            g["simple_page"](lang, slug, search)
    congresos(lang, g, search)
    blog(lang, g, search)
    cronologia(lang, g, search)
    es_ = lang == "es"
    sp = "buscar/index.html" if es_ else "en/search/index.html"
    body = ('<header class="phead wrap"><span class="eyebrow">' + ("Buscador" if es_ else "Search") + '</span><h1>' + ("Buscar en Epidemiopedia" if es_ else "Search Epidemiopedia") + '</h1>'
            '<p class="lead">' + ("Escribe una enfermedad, un concepto, una sigla (RR, R0, OMS, VIH…) o un brote histórico. Busca en títulos, apartados y texto de todas las fichas, y tolera faltas de ortografía." if es_ else "Type a disease, a concept, an acronym (RR, R0, WHO, HIV…) or a historical outbreak. It searches titles, headings and text of every article and tolerates typos.") + '</p></header>'
            '<section class="wrap section srch-page"><div id="srch-page"><noscript>' + ("El buscador necesita JavaScript." if es_ else "The search needs JavaScript.") + '</noscript></div></section>')
    g["write"](sp, g["page"](lang, sp, "Buscar" if es_ else "Search", "Buscador de Epidemiopedia" if es_ else "Search Epidemiopedia", body, alt=("en/search/index.html" if es_ else "buscar/index.html")))
    home(lang, g, allsec)
    if lang == "es":
        t = g["T"]["es"]
        out = ('<header class="phead wrap"><span class="eyebrow">404</span><h1>Página no encontrada</h1>'
               '<p class="lead">La dirección no existe o ha cambiado. Puedes volver a la portada o buscar en todos los temas.</p>'
               '<p><a class="btn primary" href="/">Volver a la portada</a></p></header>')
        h = g["page"]("es", "404.html", "Página no encontrada", "La página que buscas no existe.", out)
        h = h.replace('href="./', 'href="/').replace('src="./', 'src="/')
        g["write"]("404.html", h)


def _urls(lang, g, ses, sles_by_num):
    """Devuelve {num: url relativa desde la portada de ese idioma} para las fichas que existen."""
    es_items = {i["num"]: i["slug"] for i in g["ALLSEC_ES"].get(ses, [])}
    sen = dict((a[0], b[0]) for a, b in zip(g["SECTIONS"]["es"], g["SECTIONS"]["en"]))[ses]
    out = {}
    for num, slug in es_items.items():
        if lang == "es":
            out[num] = f"{ses}/{slug}/"
        else:
            en = g["PAIR"].get(f"{ses}/{slug}/")
            out[num] = en if en else f"../{ses}/{slug}/"
    return out


HOME = {
    "es": dict(
        title="Epidemiopedia · Epidemiología y salud pública",
        desc="Una puerta de entrada a la epidemiología: cómo se mide la salud de una población, enfermedades y brotes, vigilancia, vacunas, prevención, cribados y calculadoras. Para estudiantes, profesionales y curiosos. Español e inglés.",
        eyebrow="Enciclopedia de epidemiología y salud pública",
        h1='Contar bien para <em>proteger a todos</em>',
        lead="Cómo se mide la salud de una población, por qué aparecen los brotes, cómo se vigilan y cómo se previenen. Métodos explicados con ejemplos, enfermedades vistas desde los datos, la historia de las grandes epidemias y calculadoras para practicar.",
        ph="Busca: incidencia, sarampión, odds ratio, John Snow…", go="Buscar",
        stats=[("@N@", "temas en español e inglés"), ("@E@", "enfermedades"), ("8", "calculadoras")],
        img_cap="Diagrama de Florence Nightingale sobre las causas de muerte del ejército británico en la guerra de Crimea (1858): en azul, las muertes por enfermedades evitables. Dominio público.",
        img_alt="Diagrama de áreas polares de Florence Nightingale con las causas de mortalidad del ejército británico en Oriente",
        sec_e="Explora", sec_h="Doce puertas a la epidemiología", n="temas",
        ideas_e="Lo que conviene no olvidar", ideas_h="Cinco ideas que recorren toda la web",
        ideas=[("Correlación no es causalidad", "conceptos-y-metodos", 26),
               ("Un riesgo relativo sin riesgo absoluto no informa", "conceptos-y-metodos", 13),
               ("Un positivo con baja prevalencia suele ser falso", "conceptos-y-metodos", 28),
               ("La prevención poblacional casi nunca se ve en el individuo", "prevencion-y-salud-publica", 2),
               ("Cada cifra lleva su año, su fuente y su denominador", "conceptos-y-metodos", 7)],
        hist_e="Historia de la epidemiología", hist_h="De Hipócrates a la COVID-19", hist_a="Ver la cronología completa →", sb_a="Todos los brotes y pandemias →",
        calc_e="Practica", calc_h="Calculadoras", calc_p="Tabla 2×2, valores predictivos, tasas estandarizadas, tamaño muestral y un simulador de epidemias, con la explicación de cada fórmula.", calc_a="Abrir las calculadoras →",
        ppl_e="Personajes", ppl_h="Las personas detrás de los datos", ppl_a="Ver todos los personajes →",
        exam_e="Formación", exam_h="Pon a prueba lo que sabes",
        exam_p="Prueba gratis 5 preguntas de epidemiología. Los 5 exámenes completos (200 preguntas cada uno, con explicaciones y resultado en PDF) están en Medpedia, con la suscripción anual de 45 € para todas las especialidades.",
        exam_a="Examen gratuito", exam_b="Suscribirse en Medpedia ↗",
        cong_h="Próximos congresos", cong_a="Todos los congresos →",
        nov_e="Novedades", nov_h="Lo último", nov_a="Todas las novedades →",
        author_e="Quién escribe", author_h="Escrita por un salubrista con consulta",
        author_p="Alejandro Rosàs es médico de familia, con más de 38 años en atención primaria, y especialista en Medicina Preventiva y Salud Pública. Cada ficha cita sus fuentes (OMS, ECDC, Centro Nacional de Epidemiología, INE, revistas científicas) y lleva su fecha de actualización.",
        author_a="Quién está detrás →", ed_a="Enfoque editorial →"),
    "en": dict(
        title="Epidemiopedia · Epidemiology and public health",
        desc="A gateway to epidemiology: how a population's health is measured, diseases and outbreaks, surveillance, vaccines, prevention, screening and calculators. For students, professionals and the curious. Spanish and English.",
        eyebrow="An encyclopedia of epidemiology and public health",
        h1='Count well to <em>protect everyone</em>',
        lead="How a population's health is measured, why outbreaks happen, how they are tracked and how they are prevented. Methods explained with worked examples, diseases seen through the data, the history of the great epidemics and calculators to practise with.",
        ph="Search: incidence, measles, odds ratio, John Snow…", go="Search",
        stats=[("@N@", "topics in Spanish and English"), ("@E@", "diseases"), ("8", "calculators")],
        img_cap="Florence Nightingale's diagram of the causes of death in the British army in the Crimean War (1858): in blue, deaths from preventable disease. Public domain.",
        img_alt="Florence Nightingale's polar area diagram of the causes of mortality in the British army in the East",
        sec_e="Explore", sec_h="Twelve doors into epidemiology", n="topics",
        ideas_e="Worth remembering", ideas_h="Five ideas that run through the site",
        ideas=[("Correlation is not causation", "conceptos-y-metodos", 26),
               ("A relative risk without the absolute risk tells you little", "conceptos-y-metodos", 13),
               ("A positive test at low prevalence is often a false positive", "conceptos-y-metodos", 28),
               ("Population prevention is rarely visible in the individual", "prevencion-y-salud-publica", 2),
               ("Every figure needs its year, its source and its denominator", "conceptos-y-metodos", 7)],
        hist_e="History of epidemiology", hist_h="From Hippocrates to COVID-19", hist_a="See the full timeline →", sb_a="All outbreaks and pandemics →",
        calc_e="Practise", calc_h="Calculators", calc_p="2×2 table, predictive values, standardised rates, sample size and an epidemic simulator, with each formula explained.", calc_a="Open the calculators →",
        ppl_e="People", ppl_h="The people behind the numbers", ppl_a="See all the people →",
        exam_e="Learning", exam_h="Test what you know",
        exam_p="Try 5 free epidemiology questions. The 5 full exams (200 questions each, with explanations and a PDF result) are on Medpedia, with the €45 annual subscription covering every specialty.",
        exam_a="Free sample exam", exam_b="Subscribe on Medpedia ↗",
        cong_h="Upcoming congresses", cong_a="All congresses →",
        nov_e="Advances", nov_h="What's new", nov_a="All advances →",
        author_e="Who writes it", author_h="Written by a public health doctor who still sees patients",
        author_p="Alejandro Rosàs is a family physician with over 38 years in primary care and a specialist in Preventive Medicine and Public Health. Every article cites its sources (WHO, ECDC, national statistics, scientific journals) and shows when it was last updated.",
        author_a="About →", ed_a="Editorial approach →"),
}
HIST = [5, 9, 13, 11, 18]   # brotes destacados en la portada (nº de ficha)
PPL = [1, 4, 5, 6, 8, 9, 12, 15]   # Hipócrates, Jenner, Semmelweis, Snow, Nightingale, Koch, Doll y Hill, Rosling


def home(lang, g, allsec):
    esc_ = g["esc"]; h = HOME[lang]; es = lang == "es"
    lp = "en/" if lang == "en" else ""
    path = lp
    r = g["prefix"](path) if path else "./"
    secs = g["SECTIONS"][lang]
    S_EN = dict((a[0], b[0]) for a, b in zip(g["SECTIONS"]["es"], g["SECTIONS"]["en"]))

    def item(ses, num):
        sec = ses if es else S_EN[ses]
        for it in allsec.get(sec, []):
            if int(it["num"]) == num:
                return sec, it
        return None, None

    def link(ses, num, label=None):
        sec, it = item(ses, num)
        if not it:
            return esc_(label or "")
        return f'<a href="{sec}/{it["slug"]}/">{esc_(label or it["title"])}</a>'

    nall = sum(len(v) for v in allsec.values()); ndis = len(allsec.get("enfermedades" if es else "diseases", []))
    stats = "".join(f'<span><strong>{a.replace("@N@", str(nall)).replace("@E@", str(ndis))}</strong>{esc_(b)}</span>' for a, b in h["stats"])
    HK = "concep-que-es-la-epidemiologia"   # diagrama de Nightingale (1858)
    img = "assets/img/" + HK + ".jpg"
    fig = ""
    if g["has_img"](HK):
        c = g["IMG"].get(HK, {})
        fig = (f'<figure class="pic" style="margin:0"><img src="{r}{img}" alt="{esc_(h["img_alt"])}" width="{c.get("w", 1200)}" height="{c.get("h", 656)}" style="width:100%;height:auto;border-radius:14px;border:1px solid var(--line);background:#fff">'
               f'<figcaption style="font-size:13px;color:var(--mute);margin-top:6px">{esc_(h["img_cap"])}</figcaption></figure>')
    hero = f"""<section class="hero wrap"><div><span class="eyebrow">{esc_(h['eyebrow'])}</span><h1>{h['h1']}</h1><p class="lead">{esc_(h['lead'])}</p>
<form class="search" id="hero-search" role="search"><input id="hero-q" type="search" placeholder="{esc_(h['ph'])}" aria-label="{esc_(h['go'])}" autocomplete="off"><button type="submit">{esc_(h['go'])}</button></form>
<div class="stats" style="margin-top:20px">{stats}</div></div><div>{fig}</div></section>"""

    cards = "".join(f'<a class="card" href="{s[0]}/"><span class="tag">{esc_(s[1])}</span><h3>{esc_(s[2])}</h3><p>{esc_(s[3])}</p><span class="more">{len(allsec.get(s[0], []))} {h["n"]} →</span></a>'
                    for s in secs if allsec.get(s[0]))
    cards += "".join(f'<a class="card" href="{u}/"><span class="tag">{esc_(n)}</span><h3>{esc_(n)}</h3><span class="more">→</span></a>' for u, n in g["EXTRA"][lang] if os.path.isdir(os.path.join(g["OUT"], lp + u)))
    sections = f'<section class="wrap section"><div class="shead"><span class="eyebrow">{esc_(h["sec_e"])}</span><h2>{esc_(h["sec_h"])}</h2></div><div class="grid">{cards}</div></section>'

    ideas = "".join(f'<li>{link(ses, n, t)}</li>' for t, ses, n in h["ideas"])
    ideas = f'<section class="wrap section"><div class="shead"><span class="eyebrow">{esc_(h["ideas_e"])}</span><h2>{esc_(h["ideas_h"])}</h2></div><ol class="prose" style="font-size:18px;line-height:1.9;padding-left:22px">{ideas}</ol></section>'

    def mini(ses, nums):
        out = []
        for n in nums:
            sec, it = item(ses, n)
            if it:
                sub = it.get("vida") or it.get("grupo", "")
                ci = g["card_img"](it.get("img"), r) if ses == "personajes" else ""
                out.append(f'<a class="card{" person" if ses == "personajes" else ""}" href="{sec}/{it["slug"]}/">{ci}<span class="tag">{esc_(sub)}</span><h3>{esc_(it["title"])}</h3><p>{esc_(it["desc"])}</p></a>')
        return "".join(out)
    sb = "brotes-y-pandemias" if es else "outbreaks"; sp = "personajes" if es else "people"; sc = "calculadoras" if es else "calculators"; sn = "novedades" if es else "advances"
    hhref = "historia" if es else "history"
    nh = len(_hitos(lang, g)); npl = len(allsec.get(sp, []))
    HX = {"es": ("Historia y personajes", "La historia de la epidemiología",
                 f"Veinticinco siglos en {nh} hitos ordenados: de Hipócrates y la peste negra a John Snow, la erradicación de la viruela y la COVID-19.", "Ver la cronología →",
                 "Las personas detrás de los datos", "Los pioneros que enseñaron a contar, comparar y prevenir: Snow, Nightingale, Jenner, Semmelweis, Doll y Hill, Rosling…", "Conocer a los personajes →"),
          "en": ("History and people", "The history of epidemiology",
                 f"Twenty-five centuries in {nh} milestones, in order: from Hippocrates and the Black Death to John Snow, smallpox eradication and COVID-19.", "See the timeline →",
                 "The people behind the numbers", "The pioneers who taught us to count, compare and prevent: Snow, Nightingale, Jenner, Semmelweis, Doll and Hill, Rosling…", "Meet the people →")}[lang]
    faces = "".join(f'<img src="{g["isrc"](it["img"], r)}" alt="" loading="lazy">' for n in (1, 4, 6, 8, 9) for _, it in [item("personajes", n)] if it and g["has_img"](it.get("img")))
    himg = "concep-que-es-la-epidemiologia" if not g["has_img"]("brotes-el-colera-de-broad-street-1") else "brotes-el-colera-de-broad-street-1"
    hpic = f'<img class="hpbig" src="{g["isrc"](himg, r)}" alt="" loading="lazy">' if g["has_img"](himg) else ""
    hist = (f'<section class="wrap section"><div class="shead"><span class="eyebrow">{esc_(HX[0])}</span></div><div class="hpgrid">'
            f'<a class="hpcard" href="{hhref}/">{hpic}<h3>{esc_(HX[1])}</h3><p>{esc_(HX[2])}</p><span class="more">{esc_(HX[3])}</span></a>'
            f'<a class="hpcard" href="{hhref}/#personajes">{("<span class=\"faces\">" + faces + "</span>") if faces else ""}<h3>{esc_(HX[4])}</h3><p>{esc_(HX[5])}</p><span class="more">{esc_(HX[6])}</span></a>'
            '</div></section>')
    ppl = ""
    nov = mini("novedades", [1, 2, 3, 4])
    nov = f'<section class="wrap section"><div class="shead"><span class="eyebrow">{esc_(h["nov_e"])}</span><h2>{esc_(h["nov_h"])}</h2></div><div class="grid">{nov}</div><p><a href="{sn}/">{esc_(h["nov_a"])}</a></p></section>' if nov else ""
    calc = (f'<div class="door"><span class="eyebrow">{esc_(h["calc_e"])}</span><h3>{esc_(h["calc_h"])}</h3><p>{esc_(h["calc_p"])}</p><p><a class="btn primary" href="{sc}/">{esc_(h["calc_a"])}</a></p></div>')
    ex_href = "examenes/" if es else "exams/"
    exam = (f'<div class="door"><span class="eyebrow">{esc_(h["exam_e"])}</span><h3>{esc_(h["exam_h"])}</h3><p>{esc_(h["exam_p"])}</p><p>'
            + (f'<a class="btn primary" href="{ex_href}">{esc_(h["exam_a"])}</a> ' if os.path.isdir(os.path.join(g["OUT"], lp + ex_href)) else "")
            + f'<a class="btn" href="https://medpedia.net/cuenta/?banco=epidemiologia" rel="noopener">{esc_(h["exam_b"])}</a></p></div>')
    MP = {"es": ("Aprende haciendo exámenes · Medpedia", "Estudia epidemiología con 1.000 preguntas tipo test",
                 "Prueba gratis 5 preguntas aquí. En Medpedia tienes los 5 exámenes completos de epidemiología y salud pública, de 200 preguntas cada uno, con la explicación de cada respuesta, las fichas para repasar y el resultado en PDF. La suscripción anual de 45 € incluye todas las especialidades de la red de enciclopedias médicas.",
                 "Suscribirse en Medpedia ↗", "Examen gratuito", "Sin promesas de acreditación oficial. Las preguntas no sustituyen el temario de MIR, EIR ni de otros exámenes."),
          "en": ("Learn by doing exams · Medpedia", "Study epidemiology with 1,000 multiple-choice questions",
                 "Try 5 free questions here. Medpedia has the 5 full epidemiology and public health exams, 200 questions each, with an explanation for every answer, the articles to revise and a PDF result. The €45 annual subscription covers every specialty in the medical encyclopedia network.",
                 "Subscribe on Medpedia ↗", "Free sample exam", "No claim of official accreditation. Questions do not replace the syllabus of MIR, EIR or other examinations.")}[lang]
    mp = (f'<section class="wrap section"><div class="mpband"><div><span class="eyebrow">{esc_(MP[0])}</span><h2>{esc_(MP[1])}</h2><p>{esc_(MP[2])}</p>'
          f'<p class="mpbtns"><a class="btn mpgo" href="https://medpedia.net/cuenta/?banco=epidemiologia" target="_blank" rel="noopener">{esc_(MP[3])}</a> <a class="btn mpfree" href="{ex_href}">{esc_(MP[4])}</a></p>'
          f'<p class="mini">{esc_(MP[5])}</p></div></div></section>')
    who = (f'<div class="door"><span class="eyebrow">{esc_(h["author_e"])}</span><h3>{esc_(h["author_h"])}</h3><p>{esc_(h["author_p"])}</p>'
           f'<p><a href="{g["PROJECT"][lang][0][0]}/">{esc_(h["author_a"])}</a> · <a href="{g["PROJECT"][lang][1][0]}/">{esc_(h["ed_a"])}</a></p></div>')
    doors = f'<section class="wrap section"><div class="doors">{calc}{exam}{who}</div></section>'
    body = hero + sections + mp + ideas + hist + doors + nov + ppl
    html_ = g["page"](lang, path, h["title"], h["desc"], body, full_title=True)
    g["write"](path, html_)


# ---------- Congresos / Congresses ----------
MES = {"es": ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
       "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]}
TIPO = {"es": {"internacional": "Internacional", "europeo": "Europa", "americano": "América", "nacional": "Nacional", "asia-pacifico": "Asia-Pacífico", "especializado": "Especializado"},
        "en": {"internacional": "International", "europeo": "Europe", "americano": "Americas", "nacional": "National", "asia-pacifico": "Asia-Pacific", "especializado": "Specialist"}}


def _fechas(lang, a, b):
    import datetime as dt
    if not a:
        return "Fecha por anunciar" if lang == "es" else "Dates to be announced"
    A = dt.date.fromisoformat(a); B = dt.date.fromisoformat(b or a)
    m = MES[lang]
    if lang == "es":
        if A == B: return f"{A.day} de {m[A.month-1]} de {A.year}"
        if A.month == B.month and A.year == B.year: return f"{A.day}-{B.day} de {m[A.month-1]} de {A.year}"
        if A.year == B.year: return f"{A.day} de {m[A.month-1]} - {B.day} de {m[B.month-1]} de {A.year}"
        return f"{A.day} de {m[A.month-1]} de {A.year} - {B.day} de {m[B.month-1]} de {B.year}"
    if A == B: return f"{A.day} {m[A.month-1]} {A.year}"
    if A.month == B.month and A.year == B.year: return f"{A.day}-{B.day} {m[A.month-1]} {A.year}"
    if A.year == B.year: return f"{A.day} {m[A.month-1]} - {B.day} {m[B.month-1]} {A.year}"
    return f"{A.day} {m[A.month-1]} {A.year} - {B.day} {m[B.month-1]} {B.year}"


def congresos(lang, g, search):
    import datetime as dt
    f = os.path.join(g["SRC"], "eventos.json")
    if not os.path.exists(f):
        return
    esc = g["esc"]
    ev = json.load(open(f, encoding="utf-8"))
    hoy = g["TODAY"]
    ev = [e for e in ev if not e.get("fin") or e["fin"] >= hoy]
    ev.sort(key=lambda e: (e.get("inicio") or "9999", e["nombre"]))
    lp = "en/" if lang == "en" else ""
    path = lp + ("congresos/" if lang == "es" else "congresses/")
    es = lang == "es"
    title = "Congresos de epidemiología y salud pública" if es else "Epidemiology and public health congresses"
    desc = ("Calendario de congresos y reuniones de epidemiología, salud pública, enfermedades infecciosas y vacunas: SEE, ESCAIDE, ECCMID/ESCMID Global, World Congress of Epidemiology, EUPHA y otros. Se actualiza cada semana."
            if es else "Calendar of epidemiology, public health, infectious disease and vaccine congresses: SEE, ESCAIDE, ESCMID Global, the World Congress of Epidemiology, EUPHA and others. Updated every week.")
    tipos = []
    cards, ld, cur = [], [], None
    for i, e in enumerate(ev):
        t = e.get("tipo", "internacional")
        if t not in tipos: tipos.append(t)
        ym = (e.get("inicio") or "")[:7]
        if ym != cur:
            cur = ym
            if ym:
                y, mth = int(ym[:4]), int(ym[5:7])
                h = (f"{MES[lang][mth-1].capitalize()} {y}" if es else f"{MES[lang][mth-1]} {y}")
            else:
                h = "Fecha por anunciar" if es else "Dates to be announced"
            cards.append(f'<h2 class="ev-mes" data-ym="{ym}">{esc(h)}</h2>')
        lugar = ", ".join(x for x in [e.get("ciudad", ""), e.get("pais_" + lang, "")] if x)
        tema = e.get("tema_" + lang, "")
        mod = e.get("modalidad", "")
        modl = {"presencial": ("Presencial", "In person"), "híbrido": ("Híbrido", "Hybrid"), "hibrido": ("Híbrido", "Hybrid"), "online": ("En línea", "Online")}.get(mod, ("", ""))[0 if es else 1]
        aviso = "" if e.get("verificado", True) else (' <span class="ev-tag">' + ("pendiente de confirmar" if es else "to be confirmed") + "</span>")
        cards.append(f'''<article class="card ev" data-fin="{e.get('fin') or ''}" data-ym="{ym}" data-tipo="{t}">
<p class="ev-fecha">{esc(_fechas(lang, e.get('inicio'), e.get('fin')))}{aviso}</p>
<h3>{f'<a href="{esc(e["url"])}" rel="noopener" target="_blank">{esc(e["nombre"])}</a>' if e.get("url") else esc(e["nombre"])}</h3>
<p class="ev-meta">{esc(e.get('org', ''))}{' · ' if e.get('org') and lugar else ''}{esc(lugar)}{' · ' + modl if modl else ''} · <span class="ev-tipo">{esc(TIPO[lang].get(t, t))}</span></p>
{f'<p class="ev-tema">{esc(tema)}</p>' if tema else ''}</article>''')
        if e.get("inicio"):
            ld.append({"@type": "Event", "name": e["nombre"], "startDate": e["inicio"], "endDate": e.get("fin") or e["inicio"],
                       "eventAttendanceMode": "https://schema.org/" + ("MixedEventAttendanceMode" if mod.startswith("h") else "OnlineEventAttendanceMode" if mod == "online" else "OfflineEventAttendanceMode"),
                       "eventStatus": "https://schema.org/EventScheduled", "url": e.get("url") or "",
                       "location": {"@type": "Place", "name": lugar or e["nombre"], "address": lugar or ""},
                       "organizer": {"@type": "Organization", "name": e.get("org", ""), "url": e.get("url") or ""}})
    orden = ["internacional", "europeo", "americano", "asia-pacifico", "nacional", "especializado"]
    tipos.sort(key=lambda t: orden.index(t) if t in orden else 99)
    chips = '<button class="chip ev-f on" data-t="">' + ("Todos" if es else "All") + "</button>" + "".join(
        f'<button class="chip ev-f" data-t="{t}">{esc(TIPO[lang].get(t, t))}</button>' for t in tipos)
    upd = g["TODAY"]
    nota = (f"Fechas tomadas de las webs oficiales de cada congreso; las marcadas «pendiente de confirmar» proceden de otras fuentes. La lista se revisa cada semana (última revisión: {_fechas('es', upd, upd)}). Confirma siempre fechas, sede e inscripción en la web del congreso. Epidemiopedia no organiza ni patrocina estos eventos."
            if es else f"Dates taken from each congress's official website; those marked «to be confirmed» come from other sources. The list is reviewed every week (last review: {_fechas('en', upd, upd)}). Always confirm dates, venue and registration on the congress website. Epidemiopedia does not organise or sponsor these events.")
    body = f'''<header class="phead wrap"><span class="eyebrow">{"Agenda" if es else "Calendar"}</span><h1>{esc(title)}</h1><p class="lead">{esc(desc)}</p></header>
<style>.ev-filtros{{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px}}.ev-f{{font:inherit;font-size:14px;font-weight:600;padding:7px 14px;border-radius:999px;border:1px solid var(--line);background:var(--card,#fff);color:var(--ink);cursor:pointer}}.ev-f.on{{background:var(--accent);color:#fff;border-color:var(--accent)}}.ev-mes{{font-size:22px;margin:28px 0 12px}}.ev{{margin:0 0 12px;padding:18px 20px}}.ev h3{{margin:4px 0 6px;font-size:20px}}.ev-fecha{{margin:0;font-weight:700;color:var(--gold);font-size:14px;letter-spacing:.3px}}.ev-meta,.ev-tema{{margin:0;color:var(--muted,#55706b);font-size:15px}}.ev-tema{{margin-top:6px}}.ev-tag{{font-weight:600;color:#8a5a14;background:#f6ecd9;border-radius:8px;padding:1px 8px;font-size:12px;margin-left:6px}}</style>
<section class="wrap narrow section" style="padding-top:0">
<div class="ev-filtros" role="group" aria-label="{"Filtrar por ámbito" if es else "Filter by scope"}">{chips}</div>
<div id="ev-lista">{"".join(cards)}</div>
<p class="mini" id="ev-vacio" hidden>{"No hay congresos próximos en este filtro." if es else "No upcoming congresses for this filter."}</p>
<p class="mini" style="margin-top:24px">{esc(nota)}</p>
</section>
<script>(function(){{var hoy=new Date().toISOString().slice(0,10),t='';function f(){{var vis={{}},n=0;document.querySelectorAll('.ev').forEach(function(a){{var ok=(!a.dataset.fin||a.dataset.fin>=hoy)&&(!t||a.dataset.tipo===t);a.hidden=!ok;if(ok){{vis[a.dataset.ym]=1;n++;}}}});document.querySelectorAll('.ev-mes').forEach(function(h){{h.hidden=!vis[h.dataset.ym];}});document.getElementById('ev-vacio').hidden=n>0;}}document.querySelectorAll('.ev-f').forEach(function(b){{b.addEventListener('click',function(){{t=b.dataset.t;document.querySelectorAll('.ev-f').forEach(function(x){{x.classList.toggle('on',x===b);}});f();}});}});f();}})();</script>'''
    extra = {"mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": x} for i, x in enumerate(ld)]}}
    html_ = g["page"](lang, path, title, desc, body, ldtype="CollectionPage", extra_ld=extra)
    g["write"](path, html_)
    search.append({"t": title, "d": desc, "u": path[len(lp):], "k": "congresos eventos epidemiología salud pública" if es else "congresses events epidemiology public health", "n": " ".join(e["nombre"] for e in ev)[:400]})


# ---------- Blog: src/<lang>/blog/AAAA-MM-DD-slug.md (nunca se borran entradas; la más reciente primero) ----------
def blog_posts(lang, g):
    d = os.path.join(g["SRC"], lang, "blog")
    out = []
    if not os.path.isdir(d):
        return out
    for fn in sorted(os.listdir(d), reverse=True):
        m = re.match(r"(\d{4}-\d{2}-\d{2})-(.+)\.md$", fn)
        if not m:
            continue
        meta, body = g["read_md"](os.path.join(d, fn))
        meta.update(date=m.group(1), slug=m.group(2), body=body)
        if meta.get("date") <= g["TODAY"] or os.environ.get("BLOG_FUTURO") == "1":
            out.append(meta)
    return out


def blog(lang, g, search):
    posts = blog_posts(lang, g)
    if not posts:
        return
    es = lang == "es"
    lp = "" if es else "en/"
    t = g["T"][lang]
    cards = []
    for p in posts:
        path = f"{lp}blog/{p['slug']}/"
        r = g["prefix"](path)
        src_ = p["body"] if es else g["en_links"](p["body"], "blog")
        body = g["md"](src_, lang)
        fig = ""
        if p.get("img") and g["has_img"](p["img"]):
            fig = g["figure"](p["img"], p.get("img_alt", p["title"]), p.get("img_pie", ""), lang, "fig hero")
        disc = f'<p class="disclaim">{t["disclaimer"]}</p>' if p.get("health") == "si" else ""
        fd = g["fdate"](p["date"], lang)
        head = (f'<header class="phead wrap"><nav class="crumbs" aria-label="breadcrumb"><a href="{r}{lp}">{"Inicio" if es else "Home"}</a> › <a href="../">Blog</a></nav>'
                f'<span class="eyebrow">Blog · <time datetime="{p["date"]}">{fd}</time></span><h1>{esc(p["title"])}</h1><p class="lead">{esc(p["desc"])}</p>'
                f'<p class="byline"><a href="{r}{lp}{g["PROJECT"][lang][0][0]}/">{esc(t["by"])}</a></p></header>')
        html_ = head + f'<div class="wrap article"><article class="prose">{disc}{fig}{body}</article></div>'
        html_ = html_.replace("@@R@@", r)
        g["write"](path + "index.html", g["page"](lang, path, p["title"], p["desc"], html_, ldtype="BlogPosting", og_type="article",
                   extra_ld={"datePublished": p["date"], "headline": p["title"], "author": {"@type": "Person", "name": "Alejandro Rosàs"}},
                   og_img=p.get("img") if p.get("img") and g["has_img"](p["img"]) else None))
        search.append({"t": p["title"], "d": p["desc"], "u": path[len(lp):], "k": "Blog", "n": g["strip_tags"](html_)[:1200]})
        img = f'<span class="cimg"><img src="../{"../" if not es else ""}assets/img/{p["img"]}.jpg" alt="" width="640" height="360" loading="lazy" decoding="async"></span>' if p.get("img") and g["has_img"](p["img"]) else ""
        cards.append(f'<a class="card post" href="./{p["slug"]}/">{img}<span class="tag"><time datetime="{p["date"]}">{fd}</time></span><h3>{esc(p["title"])}</h3><p>{esc(p["desc"])}</p><span class="more">{"Leer →" if es else "Read →"}</span></a>')
    path = f"{lp}blog/"
    title = "Blog de Epidemiopedia" if es else "Epidemiopedia blog"
    desc = ("Una entrada nueva cada semana: brotes y alertas del momento, datos que salen en las noticias explicados, historia de la epidemiología y vacunas. Las entradas antiguas se quedan siempre."
            if es else "A new post every week: current outbreaks and alerts, the numbers in the news explained, the history of epidemiology and vaccines. Older posts always stay.")
    body = (f'<header class="phead wrap"><span class="eyebrow">Blog</span><h1>{title}</h1><p class="lead">{desc}</p><p><a href="./feed.xml">RSS</a></p></header>'
            f'<section class="wrap section" style="padding-top:0"><div class="grid">{"".join(cards)}</div></section>')
    g["write"](path + "index.html", g["page"](lang, path, title, desc, body, alt=("en/blog/" if es else "blog/")))
    site = g["SITE"]
    items = "".join(f'<item><title>{esc(p["title"])}</title><link>{site}{lp}blog/{p["slug"]}/</link><guid>{site}{lp}blog/{p["slug"]}/</guid><pubDate>{p["date"]}</pubDate><description>{esc(p["desc"])}</description></item>' for p in posts[:30])
    rss = f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{title}</title><link>{site}{lp}blog/</link><description>{esc(desc)}</description><language>{lang}</language>{items}</channel></rss>'
    os.makedirs(os.path.join(g["OUT"], path), exist_ok=True)
    open(os.path.join(g["OUT"], path, "feed.xml"), "w", encoding="utf-8").write(rss)


# ---------- Historia: cronología / History: timeline ----------
def _hitos(lang, g):
    import cronologia as C
    es = lang == "es"
    S_EN = dict((a[0], b[0]) for a, b in zip(g["SECTIONS"]["es"], g["SECTIONS"]["en"]))
    ALL = g["ALLSEC_ES"]
    out = []
    for (yr, era, te, de, tn, dn, ref, home_) in C.HITOS:
        url = img = None
        if ref:
            ses, slug = ref.split("/")
            it = next((i for i in ALL.get(ses, []) if i["slug"] == slug), None)
            if it:
                img = it.get("img")
                if es:
                    url = f"{ses}/{slug}/"
                else:
                    sen = S_EN[ses]
                    en = next((i for i in g["ALLSEC_EN"].get(sen, []) if i["num"] == it["num"]), None) if g.get("ALLSEC_EN") else None
                    url = f"{sen}/{en['slug']}/" if en else None
        out.append(dict(yr=yr, era=era, t=te if es else tn, d=de if es else dn, url=url, img=img, home=home_))
    return out


def timeline_html(lang, g, items, r, base=None):
    base = r if base is None else base
    esc_ = g["esc"]
    li = []
    for h in items:
        th = f'<img src="{g["isrc"](h["img"], r)}" alt="" loading="lazy" decoding="async">' if h["img"] and g["has_img"](h["img"]) else ""
        tit = f'<a href="{base}{h["url"]}">{esc_(h["t"])}</a>' if h["url"] else esc_(h["t"])
        li.append(f'<li><span class="yr">{esc_(h["yr"])}</span><div><h3>{tit}</h3><p>{esc_(h["d"])}</p></div>{("<span class=\"th\">" + th + "</span>") if th else ""}</li>')
    return '<ol class="tl">' + "".join(li) + "</ol>"


def cronologia(lang, g, search):
    import cronologia as C
    es = lang == "es"
    path = "historia/" if es else "en/history/"
    r = g["prefix"](path)
    items = _hitos(lang, g)
    title = "Historia de la epidemiología: cronología" if es else "History of epidemiology: a timeline"
    desc = ("De Hipócrates y la peste negra a la COVID-19 y el Acuerdo de la OMS sobre Pandemias: los hitos de la epidemiología y la salud pública en orden, con enlaces a cada historia."
            if es else "From Hippocrates and the Black Death to COVID-19 and the WHO Pandemic Agreement: the milestones of epidemiology and public health in order, with links to each story.")
    lead = ("Veinticinco siglos de epidemiología en " + str(len(items)) + " hitos: cómo aprendimos a contar las muertes, a comparar grupos, a encontrar la fuente de un brote, a vacunar y a vigilar. Cada hito enlaza con su ficha."
            if es else "Twenty-five centuries of epidemiology in " + str(len(items)) + " milestones: how we learned to count deaths, compare groups, find the source of an outbreak, vaccinate and watch for threats. Each milestone links to its article.")
    body = f'<header class="phead wrap"><span class="eyebrow">{"Historia" if es else "History"}</span><h1>{g["esc"](title)}</h1><p class="lead">{g["esc"](lead)}</p></header>'
    nav = "".join(f'<a href="#era-{k}">{g["esc"](v[0 if es else 1])}</a>' for k, v in C.ERAS.items())
    nav += f'<a href="#personajes">{"Personajes" if es else "People"}</a>'
    body += f'<nav class="wrap tlnav" aria-label="{"Épocas" if es else "Periods"}">{nav}</nav>'
    for k, v in C.ERAS.items():
        sub = [h for h in items if h["era"] == k]
        body += f'<section class="wrap section" id="era-{k}"><h2>{g["esc"](v[0 if es else 1])}</h2>{timeline_html(lang, g, sub, r, "../")}</section>'
    ps = "personajes" if es else "people"
    pitems = (g["ALLSEC_ES"] if es else g["ALLSEC_EN"]).get(ps, [])
    if pitems:
        cards = "".join(f'<a class="card person" href="../{ps}/{it["slug"]}/">{g["card_img"](it.get("img"), r)}'
                        + (f'<span class="tag">{g["esc"](it["vida"])}</span>' if it.get("vida") else "")
                        + f'<h3>{g["esc"](it["title"])}</h3><p>{g["esc"](it["desc"])}</p><span class="more">{g["T"][lang]["read"]}</span></a>' for it in pitems)
        ph = "Personajes de la epidemiología" if es else "People of epidemiology"
        pl = (f"{len(pitems)} personas que cambiaron la forma de entender y prevenir la enfermedad, de Hipócrates a Hans Rosling." if es
              else f"{len(pitems)} people who changed how we understand and prevent disease, from Hippocrates to Hans Rosling.")
        body += f'<section class="wrap section" id="personajes"><h2>{g["esc"](ph)}</h2><p class="lead">{g["esc"](pl)}</p><div class="grid">{cards}</div></section>'
    g["write"](path + "index.html", g["page"](lang, path + "index.html", title, desc, body))
    search.append({"t": title, "d": desc, "u": path[3:] if not es else path, "k": "Historia" if es else "History", "h": " · ".join(h["t"] for h in items)[:400], "n": " ".join(h["d"] for h in items)[:2000]})
