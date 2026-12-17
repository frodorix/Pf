#!/usr/bin/env python3
"""
Genera la página HTML de un tema a partir de una especificación JSON.

Uso:
    python scripts/generar_tema.py temas/camino/tema-01.json
    -> escribe libros/<libro>/<archivo>  (por defecto tema-NN.html)

La especificación describe las diapositivas con tipos fijos (portada, tarjetas,
columnas, citas, dinamica, cierre). Las citas bíblicas se escriben como texto
("Jn 3:16; Ro 1:19-20") y se convierten solas en enlaces a Bible.com RVR1960.
Dentro de cualquier texto: [[Jn 3:16]] = enlace en línea, **negrita** = <strong>.
Formato completo: ver .claude/skills/presentacion-tema/SKILL.md
"""
import html
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
VERSION = 149          # Reina-Valera 1960 en Bible.com
SIGLA = "RVR1960"

# Abreviatura en español -> código USFM de Bible.com
LIBROS = {
    "Gn": "GEN", "Gén": "GEN", "Ex": "EXO", "Éx": "EXO", "Lv": "LEV", "Nm": "NUM", "Dt": "DEU",
    "Jos": "JOS", "Jue": "JDG", "Rt": "RUT", "1 S": "1SA", "2 S": "2SA", "1 Sm": "1SA", "2 Sm": "2SA", "1 R": "1KI", "2 R": "2KI",
    "1 Cr": "1CH", "2 Cr": "2CH", "Esd": "EZR", "Neh": "NEH", "Est": "EST", "Job": "JOB",
    "Sal": "PSA", "Pr": "PRO", "Ec": "ECC", "Cnt": "SNG", "Is": "ISA", "Jer": "JER", "Lm": "LAM",
    "Ez": "EZK", "Dn": "DAN", "Os": "HOS", "Jl": "JOL", "Am": "AMO", "Abd": "OBA", "Jon": "JON",
    "Mi": "MIC", "Nah": "NAM", "Hab": "HAB", "Sof": "ZEP", "Hag": "HAG", "Zac": "ZEC", "Zc": "ZEC",
    "Mal": "MAL",
    "Mt": "MAT", "Mr": "MRK", "Mc": "MRK", "Lc": "LUK", "Jn": "JHN", "Hch": "ACT", "Ro": "ROM",
    "1 Co": "1CO", "2 Co": "2CO", "Gá": "GAL", "Gal": "GAL", "Ef": "EPH", "Fil": "PHP", "Col": "COL",
    "1 Ts": "1TH", "2 Ts": "2TH", "1 Ti": "1TI", "2 Ti": "2TI", "Tit": "TIT", "Flm": "PHM",
    "He": "HEB", "Heb": "HEB", "Stg": "JAS", "1 P": "1PE", "2 P": "2PE", "1 Jn": "1JN", "2 Jn": "2JN",
    "3 Jn": "3JN", "Jud": "JUD", "Ap": "REV",
}
# Nombres completos (algunos libros citan así: "Efesios 2:8-9", "1 Juan 1:9").
_NOMBRES = {
    "Génesis": "GEN", "Genesis": "GEN", "Éxodo": "EXO", "Exodo": "EXO", "Levítico": "LEV", "Números": "NUM",
    "Deuteronomio": "DEU", "Josué": "JOS", "Jueces": "JDG", "Rut": "RUT", "1 Samuel": "1SA", "2 Samuel": "2SA",
    "1 Reyes": "1KI", "2 Reyes": "2KI", "1 Crónicas": "1CH", "2 Crónicas": "2CH", "Esdras": "EZR",
    "Nehemías": "NEH", "Ester": "EST", "Salmos": "PSA", "Salmo": "PSA", "Proverbios": "PRO",
    "Eclesiastés": "ECC", "Cantares": "SNG", "Isaías": "ISA", "Jeremías": "JER", "Lamentaciones": "LAM",
    "Ezequiel": "EZK", "Daniel": "DAN", "Oseas": "HOS", "Joel": "JOL", "Amós": "AMO", "Abdías": "OBA",
    "Jonás": "JON", "Miqueas": "MIC", "Nahúm": "NAM", "Habacuc": "HAB", "Sofonías": "ZEP", "Hageo": "HAG",
    "Zacarías": "ZEC", "Malaquías": "MAL", "Mateo": "MAT", "Marcos": "MRK", "Lucas": "LUK", "Juan": "JHN",
    "Hechos": "ACT", "Romanos": "ROM", "1 Corintios": "1CO", "2 Corintios": "2CO", "Gálatas": "GAL",
    "Efesios": "EPH", "Filipenses": "PHP", "Colosenses": "COL", "1 Tesalonicenses": "1TH",
    "2 Tesalonicenses": "2TH", "1 Timoteo": "1TI", "2 Timoteo": "2TI", "Tito": "TIT", "Filemón": "PHM",
    "Hebreos": "HEB", "Santiago": "JAS", "1 Pedro": "1PE", "2 Pedro": "2PE", "1 Juan": "1JN", "2 Juan": "2JN",
    "3 Juan": "3JN", "Judas": "JUD", "Apocalipsis": "REV",
}
LIBROS.update(_NOMBRES)
_ABREV = sorted(LIBROS, key=len, reverse=True)
_RE_LIBRO = re.compile(r"^(" + "|".join(re.escape(a) for a in _ABREV) + r")\.?\s+(.+)$")

ICONO_EXT = '<i class="fa-solid fa-arrow-up-right-from-square text-[10px]"></i>'


class ErrorCita(ValueError):
    pass


def parsear_citas(texto):
    """'Jn 3:16; Mt 13:10-17, 34-35; Is 40' -> [(etiqueta, url), ...]"""
    salida = []
    libro = abrev = cap = None
    for bloque in re.split(r"\s*;\s*", texto.strip()):
        for parte in re.split(r"\s*,\s*", bloque):
            parte = parte.strip().rstrip(".")
            if not parte:
                continue
            m = _RE_LIBRO.match(parte)
            if m:
                abrev, resto = m.group(1), m.group(2)
                libro = LIBROS[abrev]
                etiqueta = parte
            elif libro and re.fullmatch(r"\d+:\d+(-\d+)?", parte):
                resto, etiqueta = parte, f"{abrev} {parte}"
            elif libro and cap and re.fullmatch(r"\d+(-\d+)?", parte):
                resto, etiqueta = f"{cap}:{parte}", f"{abrev} {cap}:{parte}"
            else:
                raise ErrorCita(f"No entiendo la cita: '{parte}' (en '{texto}')")
            rango = re.fullmatch(r"(\d+)-\d+", resto) if m else None
            if rango:   # rango de capítulos ("Jonás 1-4"): Bible.com abre el primero
                cap = rango.group(1)
                salida.append((etiqueta, f"https://www.bible.com/es/bible/{VERSION}/{libro}.{cap}.{SIGLA}"))
                continue
            mm = re.fullmatch(r"(\d+)(?::(\d+(?:-\d+)?))?", resto)
            if not mm:
                raise ErrorCita(f"Cita mal formada: '{parte}' (en '{texto}')")
            cap, vers = mm.group(1), mm.group(2)
            ruta = f"{libro}.{cap}" + (f".{vers}" if vers else "")
            salida.append((etiqueta, f"https://www.bible.com/es/bible/{VERSION}/{ruta}.{SIGLA}"))
    return salida


def enlace(etiqueta, url, oscuro=False, extra=""):
    clase = "verse-link-dark" if oscuro else "verse-link"
    if extra:
        clase += " " + extra
    return (f'<a class="{clase}" href="{url}" target="_blank" rel="noopener noreferrer">'
            f'{html.escape(etiqueta)} {ICONO_EXT}</a>')


def enlaces(texto, oscuro=False):
    return " ".join(enlace(e, u, oscuro) for e, u in parsear_citas(texto)) if texto else ""


def t(texto, oscuro=False):
    """Texto con **negrita** y [[citas]] en línea."""
    if not texto:
        return ""
    partes = re.split(r"(\[\[.+?\]\])", texto)
    out = []
    for p in partes:
        if p.startswith("[[") and p.endswith("]]"):
            out.append(enlaces(p[2:-2], oscuro))
        else:
            e = html.escape(p)
            e = re.sub(r"\*\*(.+?)\*\*", r'<strong>\1</strong>', e)
            # [texto](https://...) = enlace externo (fuente de un dato)
            clase = "text-amber-300 hover:text-amber-200" if oscuro else "text-amber-800 hover:text-amber-900"
            e = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)",
                       lambda m: f'<a href="{m.group(2)}" target="_blank" rel="noopener noreferrer" class="underline underline-offset-2 {clase}">{m.group(1)}</a>', e)
            out.append(e)
    return "".join(out)


def fila_citas(refs, oscuro=False):
    if not refs:
        return ""
    return f'<div class="flex flex-wrap gap-1.5 mt-3">{enlaces(refs, oscuro)}</div>'


def cita_bloque(c, tono="amber", tam="text-sm sm:text-base"):
    borde, fondo = ("border-amber-600", "bg-amber-50") if tono == "amber" else ("border-slate-800", "bg-slate-100")
    return f'''
            <blockquote class="{fondo} border-l-4 {borde} p-4 rounded-r-xl">
              <p class="font-serif-title italic text-slate-800 {tam}">«{t(c["texto"])}»</p>
              <footer class="mt-2">{enlaces(c["ref"])}</footer>
            </blockquote>'''


def encabezado(s):
    eb = f'<p class="text-xs font-bold uppercase tracking-widest text-amber-700 mb-1">{t(s.get("eyebrow", ""))}</p>' if s.get("eyebrow") else ""
    intro = f'<p class="text-slate-700 text-base sm:text-lg mb-6 max-w-4xl">{t(s["intro"])}</p>' if s.get("intro") else ""
    mb = "mb-3" if s.get("intro") else "mb-6"
    return f'''{eb}
        <h2 class="font-serif-title text-3xl sm:text-4xl font-bold text-slate-900 {mb}">{t(s["titulo"])}</h2>
        {intro}'''


# ---------------- Tipos de diapositiva ----------------

def d_portada(s, ctx):
    nota = ""
    if s.get("nota"):
        nota = f'''
          <p class="text-sm text-slate-400 mt-4 flex items-center gap-2">
            <i class="fa-solid fa-arrow-up-right-from-square text-amber-400"></i>
            <span>{t(s["nota"])}</span>
          </p>'''
    cita = ""
    if s.get("cita"):
        cita = f'<p class="text-sm text-amber-200/90 italic font-serif-title mt-4">«{t(s["cita"]["texto"])}» {enlaces(s["cita"]["ref"], True)}</p>'
    titulo = html.escape(s["titulo"])
    if s.get("resaltar") and s["resaltar"] in s["titulo"]:
        titulo = titulo.replace(html.escape(s["resaltar"]), f'<span class="text-amber-400">{html.escape(s["resaltar"])}</span>', 1)
    return f'''
    <section class="slide bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 text-amber-50 justify-center px-6 sm:px-16 py-10">
      <div class="max-w-5xl mx-auto w-full">
        <div class="inline-flex items-center gap-2 bg-amber-500/15 border border-amber-400/30 text-amber-300 px-3.5 py-1.5 rounded-full text-xs sm:text-sm font-semibold tracking-wide uppercase mb-6">
          <i class="fa-solid fa-book-open"></i>
          <span>{t(ctx["insignia"])}</span>
        </div>
        <h1 class="font-serif-title text-4xl sm:text-6xl lg:text-7xl font-bold text-white leading-tight mb-6">
          Tema {ctx["numero"]}: {titulo}
        </h1>
        <div class="w-20 h-1.5 bg-amber-500 rounded-full mb-8"></div>
        <div class="bg-slate-800/80 border border-slate-700/80 rounded-2xl p-6 sm:p-8 max-w-3xl shadow-xl">
          <p class="text-lg sm:text-xl text-slate-200 leading-relaxed">{t(s["texto"])}</p>{cita}{nota}
        </div>
      </div>
    </section>'''


def d_tarjetas(s, ctx):
    cols = {1: "grid-cols-1", 2: "md:grid-cols-2", 3: "md:grid-cols-3", 4: "md:grid-cols-2 xl:grid-cols-4"}[s.get("columnas", 2)]
    tarjetas = []
    for c in s["tarjetas"]:
        oscura = c.get("oscura")
        caja = "bg-slate-900 text-amber-50 shadow-md" if oscura else "bg-white border border-amber-900/15 shadow-sm"
        h3 = "text-amber-300" if oscura else "text-slate-900"
        txt = "text-slate-200" if oscura else "text-slate-700"
        marca = ""
        if c.get("marca"):
            mc = "bg-amber-500 text-slate-950" if oscura else "bg-amber-100 text-amber-800"
            marca = f'<div class="w-11 h-11 rounded-xl {mc} flex items-center justify-center font-serif-title font-bold text-xl mb-4">{html.escape(c["marca"])}</div>'
        elif c.get("icono"):
            mc = "bg-amber-500 text-slate-950" if oscura else "bg-amber-100 text-amber-800"
            marca = f'<div class="w-11 h-11 rounded-xl {mc} flex items-center justify-center text-xl mb-4"><i class="fa-solid {html.escape(c["icono"])}"></i></div>'
        cuerpo = f'<p class="{txt} leading-relaxed text-sm sm:text-base">{t(c["texto"], oscura)}</p>' if c.get("texto") else ""
        if c.get("items"):
            lis = "".join(f'<li class="flex items-start gap-2"><i class="fa-solid fa-circle text-[6px] mt-2 text-amber-600"></i><span>{t(i, oscura)}</span></li>' for i in c["items"])
            cuerpo += f'<ul class="space-y-1.5 {txt} text-sm sm:text-base mt-2">{lis}</ul>'
        tarjetas.append(f'''
          <div class="{caja} rounded-2xl p-6">
            {marca}
            <h3 class="font-serif-title text-xl font-bold {h3} mb-2">{t(c["titulo"], oscura)}</h3>
            {cuerpo}
            {fila_citas(c.get("refs"), oscura)}
          </div>''')
    pie = f'<div class="mt-6">{cita_bloque(s["cita"])}</div>' if s.get("cita") else ""
    return f'''
    <section class="slide justify-center px-6 sm:px-14 py-6">
      <div class="max-w-6xl mx-auto w-full">
        {encabezado(s)}
        <div class="grid grid-cols-1 {cols} gap-5">{"".join(tarjetas)}
        </div>{pie}
      </div>
    </section>'''


def d_columnas(s, ctx):
    cols = []
    for i, c in enumerate(s["columnas"]):
        tono = "amber" if i % 2 == 0 else "slate"
        chip = "bg-amber-100 text-amber-900" if tono == "amber" else "bg-slate-800 text-amber-200"
        ic = "text-amber-700" if tono == "amber" else "text-slate-700"
        items = []
        for it in c.get("items", []):
            refs = (" " + enlaces(it["refs"])) if it.get("refs") else ""
            icono = it.get("icono", "fa-circle-check")
            clase = " text-slate-600 italic" if it.get("nota") else ""
            items.append(f'''
                <li class="flex items-start gap-2{clase}">
                  <i class="fa-solid {html.escape(icono)} {ic} mt-1"></i>
                  <span>{t(it["texto"])}{refs}</span>
                </li>''')
        parrafo = f'<p class="text-slate-700 leading-relaxed mb-4">{t(c["texto"])}</p>' if c.get("texto") else ""
        cita = cita_bloque(c["cita"], tono) if c.get("cita") else ""
        cols.append(f'''
          <div class="bg-white rounded-2xl p-6 border border-amber-900/15 shadow-sm flex flex-col justify-between">
            <div>
              <span class="inline-block {chip} text-xs font-bold px-3 py-1 rounded-full mb-3">{t(c["etiqueta"])}</span>
              {parrafo}
              <ul class="space-y-2.5 text-slate-700 text-sm sm:text-base mb-4">{"".join(items)}
              </ul>
            </div>{cita}
          </div>''')
    return f'''
    <section class="slide justify-center px-6 sm:px-14 py-6">
      <div class="max-w-6xl mx-auto w-full">
        {encabezado(s)}
        <div class="grid grid-cols-1 lg:grid-cols-{len(cols)} gap-6">{"".join(cols)}
        </div>
      </div>
    </section>'''


def d_citas(s, ctx):
    bloques = []
    for i, c in enumerate(s["citas"]):
        borde = "border-amber-600" if i % 2 == 0 else "border-slate-800"
        bloques.append(f'''
          <blockquote class="bg-white border-l-4 {borde} p-5 rounded-r-2xl shadow-sm">
            <p class="font-serif-title italic text-slate-800 text-base sm:text-lg mb-3">«{t(c["texto"])}»</p>
            {enlaces(c["ref"])}
          </blockquote>''')
    cols = "md:grid-cols-2" if len(bloques) > 1 else ""
    destacado = ""
    if s.get("destacado"):
        d = s["destacado"]
        destacado = f'''
        <div class="mt-6 bg-slate-900 text-amber-50 rounded-2xl p-6 shadow-md">
          <h3 class="font-serif-title text-xl font-bold text-amber-300 mb-2">{t(d["titulo"], True)}</h3>
          <p class="text-slate-200 leading-relaxed">{t(d["texto"], True)}</p>
        </div>'''
    return f'''
    <section class="slide justify-center px-6 sm:px-14 py-6">
      <div class="max-w-5xl mx-auto w-full">
        {encabezado(s)}
        <div class="grid grid-cols-1 {cols} gap-5">{"".join(bloques)}
        </div>{destacado}
      </div>
    </section>'''


def d_dinamica(s, ctx):
    pasos = "".join(f'<li class="flex items-start gap-3"><span class="w-7 h-7 rounded-lg bg-amber-500 text-slate-950 font-bold text-sm flex items-center justify-center shrink-0">{i}</span><span>{t(p, True)}</span></li>'
                    for i, p in enumerate(s.get("pasos", []), 1))
    preguntas = ""
    if s.get("preguntas"):
        lis = "".join(f'<li class="bg-white/5 border border-slate-700 rounded-xl px-4 py-3">{t(q, True)}</li>' for q in s["preguntas"])
        preguntas = f'<ul class="grid grid-cols-1 md:grid-cols-2 gap-3 mt-5 text-slate-100">{lis}</ul>'
    nota = ""
    if s.get("nota"):
        nota = f'<p class="mt-5 text-sm text-amber-200 bg-amber-500/10 border border-amber-400/30 rounded-xl p-4"><i class="fa-solid fa-circle-exclamation mr-1.5"></i>{t(s["nota"], True)}</p>'
    return f'''
    <section class="slide bg-gradient-to-br from-slate-900 to-slate-800 text-amber-50 justify-center px-6 sm:px-14 py-6">
      <div class="max-w-5xl mx-auto w-full">
        <div class="inline-flex items-center gap-2 bg-amber-500/15 border border-amber-400/30 text-amber-300 px-3 py-1 rounded-full text-xs font-bold uppercase tracking-widest mb-3">
          <i class="fa-solid fa-people-group"></i><span>Dinámica</span>
        </div>
        <h2 class="font-serif-title text-3xl sm:text-4xl font-bold text-white mb-3">{t(s["titulo"], True)}</h2>
        {f'<p class="text-slate-300 text-base sm:text-lg mb-5">{t(s["intro"], True)}</p>' if s.get("intro") else ""}
        <ol class="space-y-3 text-slate-100">{pasos}</ol>
        {preguntas}
        {nota}
      </div>
    </section>'''


def d_cierre(s, ctx):
    intro = f'<p class="text-slate-700 text-base sm:text-lg">{t(s["texto"])}</p>' if s.get("texto") else ""
    citas = ""
    if s.get("citas"):
        bl = "".join(f'''
          <blockquote class="bg-white border-l-4 border-amber-600 p-5 rounded-r-2xl shadow-sm">
            <p class="font-serif-title italic text-slate-800 text-base mb-3">«{t(c["texto"])}»</p>
            {enlaces(c["ref"])}
          </blockquote>''' for c in s["citas"])
        cols = "md:grid-cols-2" if len(s["citas"]) > 1 else ""
        citas = f'<div class="grid grid-cols-1 {cols} gap-5">{bl}</div>'
    bp = s["buen_perfil"]
    etiquetas = parsear_citas(bp["ref"])
    ref_link = " ".join(enlace(f"{e} — Leer en Bible.com", u, True) for e, u in etiquetas)
    return f'''
    <section class="slide justify-center px-6 sm:px-14 py-6">
      <div class="max-w-5xl mx-auto w-full space-y-6">
        <div>
          {f'<p class="text-xs font-bold uppercase tracking-widest text-amber-700 mb-1">{t(s["eyebrow"])}</p>' if s.get("eyebrow") else ""}
          <h2 class="font-serif-title text-3xl sm:text-4xl font-bold text-slate-900 mb-2">{t(s["titulo"])}</h2>
          {intro}
        </div>
        {citas}
        <div class="bg-gradient-to-r from-slate-900 to-slate-800 text-amber-50 rounded-2xl p-6 sm:p-7 shadow-lg border border-amber-500/30">
          <div class="flex items-center gap-2 text-amber-400 text-xs font-bold uppercase tracking-widest mb-2">
            <i class="fa-solid {html.escape(bp.get("icono", "fa-award"))}"></i>
            <span>{html.escape(bp.get("etiqueta", "Cristiano de Buen Perfil"))}</span>
          </div>
          <blockquote class="font-serif-title italic text-lg sm:text-xl text-white leading-relaxed mb-3">«{t(bp["texto"])}»</blockquote>
          {ref_link}
        </div>
      </div>
    </section>'''


def d_tabla(s, ctx):
    cab = "".join(f'<th class="text-left font-semibold px-3 py-2.5">{t(c, True)}</th>' for c in s["encabezados"])
    filas = []
    for i, f in enumerate(s["filas"]):
        fondo = "bg-white" if i % 2 == 0 else "bg-amber-50/40"
        celdas = "".join(
            f'<td class="px-3 py-2 align-top{" font-semibold text-slate-900" if j == 0 else ""}">{t(c)}</td>'
            for j, c in enumerate(f))
        filas.append(f'<tr class="{fondo} border-t border-amber-900/10">{celdas}</tr>')
    nota = f'<p class="text-sm text-slate-600 mt-4">{t(s["nota"])}</p>' if s.get("nota") else ""
    return f'''
    <section class="slide justify-center px-4 sm:px-14 py-6">
      <div class="max-w-6xl mx-auto w-full">
        {encabezado(s)}
        <div class="overflow-x-auto rounded-2xl border border-amber-900/15 shadow-sm">
          <table class="w-full min-w-[640px] text-sm lg:text-base text-slate-700">
            <thead class="bg-slate-900 text-amber-100"><tr>{cab}</tr></thead>
            <tbody>{"".join(filas)}</tbody>
          </table>
        </div>{nota}
      </div>
    </section>'''


def d_abismo(s, ctx):
    """Dos acantilados (hombre / Dios) separados por un abismo; con 'puente' se dibuja la cruz que los une."""
    izq = html.escape(s.get("izquierda", "Hombre pecador"))
    der = html.escape(s.get("derecha", "Dios santo"))
    puente = s.get("puente")
    if puente:
        medio = f'''
            <rect x="250" y="150" width="300" height="16" rx="3" fill="#B45309"/>
            <rect x="388" y="40" width="24" height="190" rx="3" fill="#B45309"/>
            <rect x="345" y="82" width="110" height="22" rx="3" fill="#B45309"/>
            <text x="400" y="30" text-anchor="middle" font-family="Playfair Display, serif" font-weight="700" font-size="22" fill="#0F172A">{html.escape(puente)}</text>'''
    else:
        intentos = s.get("intentos", [])
        medio = ""
        n = max(len(intentos), 1)
        for i, it in enumerate(intentos):
            fin = 300 + (i + 1) * (200 / (n + 1))          # dónde cae dentro del abismo
            pico = fin - 45
            medio += f'''
            <path d="M250 138 Q {pico:.0f} {60 + i * 12} {fin:.0f} 270" fill="none" stroke="#94A3B8" stroke-width="3" stroke-dasharray="7 6" marker-end="url(#cae)"/>
            <text x="{pico:.0f}" y="{92 + i * 12}" text-anchor="middle" font-family="Inter, sans-serif" font-size="15" font-weight="600" fill="#64748B">{html.escape(it)}</text>'''
        if s.get("etiqueta_intentos"):
            medio += f'<text x="400" y="40" text-anchor="middle" font-family="Inter, sans-serif" font-size="15" font-weight="700" fill="#92400E">{html.escape(s["etiqueta_intentos"])}</text>'
    svg = f'''
          <svg viewBox="0 10 800 290" class="w-full max-w-3xl mx-auto" role="img" aria-label="{izq} separado de {der} por un abismo">
            <defs><marker id="cae" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#94A3B8"/></marker></defs>
            <path d="M0 140 L250 140 L250 300 L0 300 Z" fill="#334155"/>
            <path d="M550 140 L800 140 L800 300 L550 300 Z" fill="#334155"/>
            <path d="M250 300 L265 240 L290 300 Z M510 300 L535 250 L550 300 Z" fill="#1E293B"/>
            <text x="125" y="125" text-anchor="middle" font-family="Playfair Display, serif" font-weight="700" font-size="24" fill="#0F172A">{izq}</text>
            <text x="675" y="125" text-anchor="middle" font-family="Playfair Display, serif" font-weight="700" font-size="24" fill="#B45309">{der}</text>
            <text x="400" y="290" text-anchor="middle" font-family="Inter, sans-serif" font-size="13" letter-spacing="3" fill="#94A3B8">{html.escape(s.get("abismo", "PECADO"))}</text>{medio}
          </svg>'''
    pie = f'<p class="text-center font-serif-title text-xl sm:text-2xl font-bold text-slate-900 mt-6">{t(s["pregunta"])}</p>' if s.get("pregunta") else ""
    cita = f'<div class="mt-6 max-w-3xl mx-auto">{cita_bloque(s["cita"])}</div>' if s.get("cita") else ""
    return f'''
    <section class="slide justify-center px-6 sm:px-14 py-6">
      <div class="max-w-5xl mx-auto w-full">
        {encabezado(s)}
        <div class="bg-white rounded-2xl border border-amber-900/15 shadow-sm p-4 sm:p-8">{svg}
        </div>{pie}{cita}
      </div>
    </section>'''


def d_centro(s, ctx):
    """Paneles con un círculo: lo que está en el centro gobierna la vida; 'fuera' queda fuera del círculo."""
    import math
    paneles = []
    for p in s["paneles"]:
        anillo = p.get("anillo", [])
        destaca = p.get("destacar", "Jesús")
        piezas = []
        for i, it in enumerate(anillo):
            ang = -math.pi / 2 + 2 * math.pi * i / max(len(anillo), 1)
            x, y = 130 + 78 * math.cos(ang), 130 + 78 * math.sin(ang)
            color = "#B45309" if it == destaca else "#475569"
            peso = "700" if it == destaca else "500"
            piezas.append(f'<text x="{x:.0f}" y="{y + 5:.0f}" text-anchor="middle" font-family="Inter, sans-serif" font-size="14" font-weight="{peso}" fill="{color}">{html.escape(it)}</text>')
        c = p["centro"]
        cc = "#B45309" if c == destaca else "#0F172A"
        fuera = ""
        if p.get("fuera"):
            fuera = f'<text x="250" y="30" text-anchor="end" font-family="Inter, sans-serif" font-size="15" font-weight="700" fill="#B45309">{html.escape(p["fuera"])}</text><line x1="205" y1="38" x2="190" y2="52" stroke="#B45309" stroke-width="2" stroke-dasharray="4 4"/>'
        svg = f'''<svg viewBox="0 0 260 260" class="w-full max-w-[240px] mx-auto" role="img" aria-label="{html.escape(p["titulo"])}: en el centro, {html.escape(c)}">
              <circle cx="130" cy="130" r="112" fill="#FFFBEB" stroke="#F59E0B" stroke-width="2"/>
              <circle cx="130" cy="130" r="36" fill="{"#B45309" if c == destaca else "#0F172A"}"/>
              <text x="130" y="136" text-anchor="middle" font-family="Playfair Display, serif" font-size="17" font-weight="700" fill="#FFFFFF">{html.escape(c)}</text>
              {"".join(piezas)}{fuera}
            </svg>'''
        paneles.append(f'''
          <div class="bg-white rounded-2xl p-5 border border-amber-900/15 shadow-sm text-center">
            <h3 class="font-serif-title text-2xl font-bold text-slate-900 mb-3">{t(p["titulo"])}</h3>
            {svg}
            <p class="text-slate-700 text-sm sm:text-base mt-3">{t(p.get("texto", ""))}</p>
          </div>''')
    pie = f'<div class="mt-6">{cita_bloque(s["cita"])}</div>' if s.get("cita") else ""
    return f'''
    <section class="slide justify-center px-6 sm:px-14 py-6">
      <div class="max-w-6xl mx-auto w-full">
        {encabezado(s)}
        <div class="grid grid-cols-1 md:grid-cols-{len(paneles)} gap-5">{"".join(paneles)}
        </div>{pie}
      </div>
    </section>'''


ILUSTRACIONES = {
    # Dibujos disponibles para la diapositiva "ilustracion" (campo "dibujo").
    "sol": '''<svg width="110" height="110" viewBox="0 0 120 120" fill="none" xmlns="http://www.w3.org/2000/svg" aria-label="Ilustración del sol">
                  <circle cx="60" cy="60" r="52" fill="#F59E0B" fill-opacity="0.18"/>
                  <circle cx="60" cy="60" r="38" fill="#F59E0B" fill-opacity="0.35"/>
                  <circle cx="60" cy="60" r="24" fill="#FBBF24"/>
                  <path d="M60 6V18M60 102V114M6 60H18M102 60H114M21.8 21.8L30.3 30.3M89.7 89.7L98.2 98.2M98.2 21.8L89.7 30.3M30.3 89.7L21.8 98.2" stroke="#FCD34D" stroke-width="3.5" stroke-linecap="round"/>
                </svg>''',
}


def d_ilustracion(s, ctx):
    """Tarjeta oscura con un dibujo, un título y sus partes; a la derecha, citas."""
    dibujo = ILUSTRACIONES.get(s.get("dibujo", ""), "")
    partes = "".join(f'''
              <div class="bg-slate-800/90 border border-slate-700 rounded-xl p-3.5">
                <p class="text-xs font-bold uppercase text-amber-400">{t(p["etiqueta"], True)}</p>
                <p class="font-serif-title font-bold text-lg text-white mt-0.5">{t(p["nombre"], True)}</p>
                <p class="text-xs text-slate-300 mt-1">{t(p.get("texto", ""), True)}</p>
              </div>''' for p in s.get("partes", []))
    citas = "".join(f'''
            <blockquote class="bg-white border-l-4 {"border-amber-600" if i % 2 == 0 else "border-slate-800"} p-5 rounded-r-2xl shadow-sm">
              <p class="font-serif-title italic text-slate-900 text-base sm:text-lg leading-relaxed mb-2">«{t(c["texto"])}»</p>
              {enlaces(c["ref"])}
            </blockquote>''' for i, c in enumerate(s.get("citas", [])))
    return f'''
    <section class="slide justify-center px-6 sm:px-14 py-6">
      <div class="max-w-6xl mx-auto w-full">
        {encabezado(s)}
        <div class="grid grid-cols-1 lg:grid-cols-12 gap-6 items-center">
          <div class="lg:col-span-7 bg-slate-900 text-amber-50 rounded-2xl p-6 sm:p-7 shadow-lg">
            <div class="flex flex-col sm:flex-row items-center gap-6 mb-5">
              <div class="shrink-0">{dibujo}</div>
              <div>
                <h3 class="font-serif-title text-2xl font-bold text-amber-300 mb-2">{t(s["subtitulo"], True)}</h3>
                <p class="text-sm text-slate-300 leading-relaxed">{t(s.get("texto", ""), True)}</p>
              </div>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-{max(len(s.get("partes", [])), 1)} gap-3">{partes}
            </div>
          </div>
          <div class="lg:col-span-5 space-y-4">{citas}
          </div>
        </div>
      </div>
    </section>'''


TIPOS = {"ilustracion": d_ilustracion, "centro": d_centro, "abismo": d_abismo, "tabla": d_tabla, "portada": d_portada, "tarjetas": d_tarjetas, "columnas": d_columnas,
         "citas": d_citas, "dinamica": d_dinamica, "cierre": d_cierre}

PLANTILLA = '''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
  <meta name="theme-color" content="#0F172A">
  <title>{titulo}</title>
  <!-- Generado con scripts/generar_tema.py desde {fuente}. Edita el JSON y vuelve a generar. -->
  <script src="https://cdn.tailwindcss.com"></script>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:ital,wght@0,600;0,700;1,400;1,600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
  <link rel="stylesheet" href="../../assets/css/estilos.css">
</head>
<body class="modo-slides select-text" data-root="../../" data-libro="{libro}" data-tema="{tema}">

  <!-- La barra superior, los controles y el índice de citas los agrega assets/js/slides.js -->
  <main id="slides-wrapper" class="flex-1 flex flex-col overflow-hidden relative">
{slides}
  </main>

  <script src="../../assets/js/catalog.js"></script>
  <script src="../../assets/js/slides.js"></script>
</body>
</html>
'''


def generar(ruta_spec):
    ruta_spec = Path(ruta_spec).resolve()
    spec = json.loads(ruta_spec.read_text(encoding="utf-8"))
    ctx = {"numero": spec["numero"], "insignia": spec.get("insignia", "")}
    piezas = []
    for i, s in enumerate(spec["diapositivas"], 1):
        if s["tipo"] not in TIPOS:
            raise SystemExit(f"Diapositiva {i}: tipo desconocido '{s['tipo']}' (usa {', '.join(TIPOS)})")
        try:
            h = TIPOS[s["tipo"]](s, ctx)
        except ErrorCita as e:
            raise SystemExit(f"Diapositiva {i}: {e}")
        h = h.replace('<section class="slide', f'<!-- DIAPOSITIVA {i}: {s.get("titulo", s["tipo"])} -->\n    <section class="slide' + (" active" if i == 1 else ""), 1)
        piezas.append(h)
    archivo = spec.get("archivo", f'{spec["tema"]}.html')
    salida = RAIZ / "libros" / spec["libro"] / archivo
    salida.parent.mkdir(parents=True, exist_ok=True)
    salida.write_text(PLANTILLA.format(
        titulo=html.escape(f'Tema {spec["numero"]}: {spec["titulo"]} — {spec.get("libro_titulo", spec["libro"].title())}'),
        fuente=ruta_spec.relative_to(RAIZ).as_posix() if ruta_spec.resolve().is_relative_to(RAIZ) else ruta_spec.name,
        libro=spec["libro"], tema=spec["tema"], slides="\n".join(piezas)), encoding="utf-8")
    print(f"OK  {salida.relative_to(RAIZ)}  ({len(piezas)} diapositivas)")
    return salida


if __name__ == "__main__":
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    for r in sys.argv[1:]:
        generar(r)
