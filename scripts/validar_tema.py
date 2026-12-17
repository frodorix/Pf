#!/usr/bin/env python3
"""
Revisa las páginas de tema contra el catálogo.

Uso:
    python scripts/validar_tema.py                      # todos los temas del catálogo
    python scripts/validar_tema.py libros/camino/tema-01.html

Comprueba: que cada tema del catálogo con 'archivo' exista; que data-libro y
data-tema coincidan con el catálogo; que haya una sola diapositiva 'active' y
sea la primera; que los enlaces a Bible.com tengan formato válido; y que se
carguen catalog.js y slides.js.
"""
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
RE_BIBLE = re.compile(r"^https://www\.bible\.com/es/bible/149/[1-3A-Z]{3}\.\d+(\.\d+(-\d+)?)?\.RVR1960$")


def leer_catalogo():
    js = (RAIZ / "assets/js/catalog.js").read_text(encoding="utf-8")
    cuerpo = js[js.index("{"): js.rindex("}") + 1]
    cuerpo = re.sub(r"(?<![:\w])//[^\n]*", "", cuerpo)                      # comentarios
    cuerpo = re.sub(r"([{,]\s*)([A-Za-z_]\w*)\s*:", r'\1"\2":', cuerpo)  # claves sin comillas
    cuerpo = re.sub(r"'((?:[^'\\]|\\.)*)'", lambda m: json.dumps(m.group(1)), cuerpo)
    cuerpo = re.sub(r",(\s*[}\]])", r"\1", cuerpo)                 # comas finales
    return json.loads(cuerpo)


def validar(ruta, cat):
    errores = []
    s = Path(ruta).read_text(encoding="utf-8")
    lib = re.search(r'data-libro="([^"]+)"', s)
    tem = re.search(r'data-tema="([^"]+)"', s)
    libro = next((l for l in cat["libros"] if lib and l["id"] == lib.group(1)), None)
    if not libro:
        errores.append(f"data-libro '{lib and lib.group(1)}' no está en el catálogo")
    elif not any(t["id"] == (tem and tem.group(1)) for t in libro["temas"]):
        errores.append(f"data-tema '{tem and tem.group(1)}' no está en el libro '{libro['id']}'")
    slides = re.findall(r'<section class="slide([^"]*)"', s)
    if not slides:
        errores.append("no hay diapositivas (<section class=\"slide\">)")
    else:
        activos = [i for i, c in enumerate(slides) if " active" in f" {c} "]
        if activos != [0]:
            errores.append(f"debe haber una sola diapositiva 'active' y ser la primera (hay en: {[i + 1 for i in activos]})")
    for href in re.findall(r'href="(https://www\.bible\.com[^"]*)"', s):
        if not RE_BIBLE.match(href):
            errores.append(f"enlace de Bible.com mal formado: {href}")
    for js in ("assets/js/catalog.js", "assets/js/slides.js"):
        if js not in s:
            errores.append(f"falta cargar {js}")
    return errores, len(slides), len(re.findall(r'class="verse-link', s))


def main():
    cat = leer_catalogo()
    rutas = sys.argv[1:]
    total = 0
    if not rutas:
        for l in cat["libros"]:
            for t in l["temas"]:
                if t.get("archivo"):
                    p = RAIZ / "libros" / l["id"] / t["archivo"]
                    if not p.exists():
                        print(f"ERROR {p.relative_to(RAIZ)}: está en el catálogo pero no existe")
                        total += 1
                    else:
                        rutas.append(str(p))
    for r in rutas:
        errores, n, citas = validar(r, cat)
        nombre = Path(r).resolve().relative_to(RAIZ)
        if errores:
            total += len(errores)
            for e in errores:
                print(f"ERROR {nombre}: {e}")
        else:
            print(f"OK    {nombre}: {n} diapositivas, {citas} enlaces a versículos")
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
