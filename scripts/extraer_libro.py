#!/usr/bin/env python3
"""
Divide el PDF de un libro de estudio en temas, como primer paso para importarlo.

Uso:
    python3 scripts/extraer_libro.py <libro.pdf|.docx|.odt|.doc|.rtf> <id-libro> [--salida trabajo/<id-libro>]

Acepta PDF y documentos de texto (Word, LibreOffice). Los documentos se convierten antes a
PDF con LibreOffice (trabajo/<id>/libro-convertido.pdf). Un Google Doc se exporta a PDF al
descargarlo de Drive (ver skill importar-libro), así que llega aquí como PDF.

Escribe en la carpeta de salida (no se sube al repo; 'trabajo/' está en .gitignore):
    paginas/pNNN.txt     texto de cada página del PDF (numeración del PDF, desde 1)
    preliminares.txt     las primeras páginas antes del primer tema (título, créditos, índice)
    tema-NN.txt          el texto de cada tema, desde su encabezado hasta el siguiente
    libro.json           resumen: título probable, temas detectados (número, título, página)

Detección: busca encabezados numerados en orden 1, 2, 3… (p. ej. "1. ¿Qué es la Biblia?"),
cada uno en una página posterior al anterior. Revisa siempre libro.json contra el índice
del libro (en preliminares.txt) y corrige títulos o páginas si hace falta.
"""
import argparse
import json
import re
import subprocess
from pathlib import Path


FORMATOS_DOCUMENTO = {".docx", ".doc", ".odt", ".rtf"}


def a_pdf(archivo, salida):
    """Convierte un documento de texto a PDF con LibreOffice y devuelve la ruta del PDF."""
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(salida), str(archivo)],
                   capture_output=True, text=True, check=True)
    convertido = salida / (Path(archivo).stem + ".pdf")
    destino = salida / "libro-convertido.pdf"
    convertido.replace(destino)
    return destino


def paginas_pdf(pdf):
    info = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True, check=True).stdout
    total = int(re.search(r"Pages:\s+(\d+)", info).group(1))
    textos = []
    for i in range(1, total + 1):
        t = subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), "-layout", str(pdf), "-"],
                           capture_output=True, text=True).stdout
        textos.append(t)
    return textos


def es_indice(texto):
    return bool(re.search(r"(?im)^\s*(Í|I)NDICE\b|^\s*CONTENIDO\b", texto))


PREFIJOS = r"(?:Tema|Lecci[oó]n|Cap[ií]tulo|Estudio|Unidad)"


def buscar_temas(textos):
    """Primero busca encabezados con prefijo ('Tema 1. Título'); si no hay, 'N. Título'."""
    con_prefijo = _buscar(textos, prefijo=True)
    return con_prefijo if len(con_prefijo) >= 2 else _buscar(textos, prefijo=False)


def _buscar(textos, prefijo):
    """Encabezados numerados en orden creciente, uno por página, después del índice."""
    inicio = 0
    for i, t in enumerate(textos[:15]):
        if es_indice(t):
            inicio = i + 1
    temas, n, pagina = [], 1, inicio
    pregunta = None   # si el primer título es una pregunta (¿…?), los demás también deben serlo
    while pagina < len(textos):
        inicio_titulo = "¿" if pregunta else "¿?[A-ZÁÉÍÓÚÑ¿]"
        if prefijo:
            patron = re.compile(r"^\s*%s\s+%d\s*[.:\-–]\s*(%s[^\n]{2,90}?)\s*$" % (PREFIJOS, n, inicio_titulo), re.M)
        else:
            patron = re.compile(r"^\s*(?:[^\d\n]{0,40}\s)?%d\.\s+(%s[^\n]{2,90}?)\s*$" % (n, inicio_titulo), re.M)
        encontrado = None
        for j in range(pagina, len(textos)):
            m = patron.search(textos[j])
            # Un encabezado de tema suele estar en las primeras líneas de la página.
            if m and "...." not in m.group(0) and textos[j][:m.start()].count("\n") <= 8:
                encontrado = (j, m.group(1).strip())
                break
        if not encontrado:
            break
        j, titulo = encontrado
        if pregunta is None:
            pregunta = titulo.startswith("¿")
        temas.append({"numero": n, "titulo": re.sub(r"\s{2,}", " ", titulo), "pagina": j + 1})
        n, pagina = n + 1, j + 1
    return temas


def limpiar(t):
    t = re.sub(r"[ \t]+", " ", t)
    t = re.sub(r"\n\s*\n+", "\n", t)
    return t.strip()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdf")
    ap.add_argument("libro")
    ap.add_argument("--salida")
    a = ap.parse_args()
    salida = Path(a.salida or f"trabajo/{a.libro}")
    (salida / "paginas").mkdir(parents=True, exist_ok=True)

    origen = Path(a.pdf)
    if origen.suffix.lower() in FORMATOS_DOCUMENTO:
        pdf = a_pdf(origen, salida)
        print(f"Documento convertido a PDF: {pdf}")
        tipo = "documento"
    elif origen.suffix.lower() == ".pdf":
        pdf, tipo = origen, "pdf"
    else:
        raise SystemExit(f"Formato no soportado: {origen.suffix} (usa PDF, DOCX, DOC, ODT o RTF)")

    textos = paginas_pdf(pdf)
    for i, t in enumerate(textos, 1):
        (salida / "paginas" / f"p{i:03d}.txt").write_text(t, encoding="utf-8")

    temas = buscar_temas(textos)
    primera = temas[0]["pagina"] if temas else min(len(textos), 6)
    (salida / "preliminares.txt").write_text(
        "\n\n".join(f"===== Página {i} =====\n{limpiar(textos[i - 1])}" for i in range(1, primera)), encoding="utf-8")

    for k, tm in enumerate(temas):
        fin = temas[k + 1]["pagina"] - 1 if k + 1 < len(temas) else len(textos)
        cuerpo = "\n\n".join(f"===== Página {i} =====\n{limpiar(textos[i - 1])}" for i in range(tm["pagina"], fin + 1))
        archivo = f"tema-{tm['numero']:02d}.txt"
        (salida / archivo).write_text(cuerpo, encoding="utf-8")
        tm["texto"] = archivo
        tm["caracteres"] = len(cuerpo)
        tm["paginas"] = f"{tm['pagina']}–{fin}"

    titulo = next((l.strip() for l in textos[0].splitlines() if l.strip()), a.libro) if textos else a.libro
    resumen = {"libro": a.libro, "origen": tipo,
               "nota_paginas": ("páginas del PDF original" if tipo == "pdf" else
                                "páginas del PDF convertido: no corresponden al documento original; no uses 'pagina' en el catálogo"), "titulo_probable": titulo, "paginas_pdf": len(textos),
               "indice_encontrado": any(es_indice(t) for t in textos[:15]), "temas": temas}
    (salida / "libro.json").write_text(json.dumps(resumen, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"{len(textos)} páginas · {len(temas)} temas detectados → {salida}/")
    for tm in temas:
        print(f"  {tm['numero']:>2}. {tm['titulo']}  (pág. {tm['paginas']}, {tm['caracteres']} car.)")
    if not temas:
        print("  No se detectaron temas: revisa preliminares.txt y paginas/ y arma la lista a mano.")


if __name__ == "__main__":
    main()
