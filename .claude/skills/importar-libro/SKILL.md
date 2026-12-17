---
name: importar-libro
description: Importa un libro de estudio completo desde la URL de su PDF, Google Doc o Word (Google Drive u otra) al sitio Biblioteca de Estudio (repo frodorix/Pf), creando el libro, su índice y una presentación con citas enlazadas por cada tema. Úsalo cuando te pasen una URL de un libro para agregarlo al sitio.
---

# Importar un libro completo a la Biblioteca de Estudio

Entrada: **solo la URL del libro**: un PDF, un Google Doc o un Word (.docx), en Google Drive u otro sitio. Haz todo el proceso sin pedir más detalles. Pregunta únicamente en los tres casos de "Cuándo detenerse".

El sitio es `frodorix/Pf` (GitHub Pages, rama `main`). Las reglas de cada presentación están en el skill **`presentacion-tema`** (`.claude/skills/presentacion-tema/SKILL.md` del repo). Léelo antes del paso 5 y síguelo en cada tema.

## 0. Preparar

- Si el repo no está en la sesión, agrégalo con acceso de escritura (`frodorix/Pf`) y clónalo. Lee `CLAUDE.md` y `README.md`.
- Crea una lista de tareas: una por paso, y una por tema cuando sepas cuántos son.

## 1. Conseguir el archivo

Saca el `<ID>` de la URL y usa el conector de Google Drive. Primero pide los metadatos con `get_file_metadata`: el `mimeType` dice qué es el archivo.

| URL / mimeType | Cómo descargarlo | Guardar como |
|---|---|---|
| **Google Doc** (`docs.google.com/document/d/<ID>/…`, `application/vnd.google-apps.document`) | `download_file_content` con `exportMimeType: "application/pdf"` (Drive lo exporta a PDF) | `trabajo/<id>/libro.pdf` |
| **PDF en Drive** (`drive.google.com/file/d/<ID>/…`, `application/pdf`) | `download_file_content` | `trabajo/<id>/libro.pdf` |
| **Word en Drive** (`…wordprocessingml.document` o `application/msword`) | `download_file_content` (sin `exportMimeType`) | `trabajo/<id>/libro.docx` (o `.doc`) |

- La descarga llega en base64 o como un archivo guardado. Decodifícala a binario antes de seguir.
- Si el archivo es otra cosa (una hoja de cálculo o una presentación de Google, por ejemplo), dilo y detente.
- **Otra URL** (fuera de Drive): intenta descargarla. Si la red la bloquea, ver "Cuándo detenerse".
- Guarda la URL que te pasaron como `fuente` del libro en el catálogo: la de un PDF en su forma `…/view`, y la de un Google Doc tal como vino.

## 2. Dividir en temas

```bash
python3 scripts/extraer_libro.py trabajo/<id>/libro.pdf <id>      # o libro.docx
```

- Los archivos Word (`.docx`, `.doc`, `.odt`, `.rtf`) se convierten solos a PDF con LibreOffice.

- Elige el `<id>` así: el título en minúsculas, sin tildes ni espacios. Por ejemplo, "Camino" da `camino` y "Vida Nueva" da `vida-nueva`. No puede repetirse con un libro que ya esté en `assets/js/catalog.js`.
- El script escribe `trabajo/<id>/`:
  - `libro.json`: los temas con su número, título y página del PDF.
  - `preliminares.txt`: la portada, los créditos y el índice.
  - `tema-NN.txt`: el texto de cada tema.
  - `paginas/`: el texto de cada página.
- **Verifica `libro.json` contra el índice del libro** que está en `preliminares.txt`. Deben coincidir la cantidad de temas, sus títulos y su orden. Si falta un tema o alguno está mal ubicado, búscalo en `paginas/` y corrige la lista. Revisa también las páginas con `pdftotext -f N -l N`.
- Si el libro no usa encabezados numerados, arma la lista a mano desde el índice y las páginas.

## 3. Datos del libro (de `preliminares.txt`)

- `titulo` y `subtitulo`: de la portada.
- `descripcion`: una frase. Incluye el programa, la iglesia u organización y la cantidad de temas.
- `credito`: copia la autorización de uso del libro, resumida pero fiel. Por ejemplo: "Uso autorizado para fines de educación en iglesias cristianas, sin fines de lucro, citando a…".
- `insignia` para los JSON: "<Título> • <Subtítulo> — <Organización>".
- Para cada tema:
  - `clave`: la palabra clave, si el índice la trae. Si no, una palabra del tema.
  - `resumen`: una frase basada en el primer párrafo del tema.
  - `pagina`: la página del PDF donde empieza el tema. **Solo si el original es un PDF.** Si es un Google Doc o un Word, `libro.json` lo indica con `"origen": "documento"`, o lo sabrás por el paso 1. En ese caso **no pongas `pagina`**: las páginas del PDF exportado no coinciden con lo que ve quien abre el original. Sin `pagina`, el ícono de la barra igual abre el documento original.

## 4. Registrar el libro y publicar el índice

- Agrega el libro a `assets/js/catalog.js` con todos sus temas, todavía sin `archivo`, para que aparezcan como "Próximamente". El formato está en `README.md`, sección "Agregar un libro nuevo".
- Corre `python3 scripts/validar_tema.py`, haz commit ("<Título>: libro e índice de temas") y push. Así el índice queda publicado aunque la importación se corte a la mitad.

## 5. Un tema a la vez, en orden

Haz estos pasos para cada tema:

1. Lee **completo** `trabajo/<id>/tema-NN.txt`.
2. Escribe `temas/<id>/tema-NN.json` siguiendo `presentacion-tema`: portada, una diapositiva por sección, dinámicas con todas sus preguntas, leyes o conceptos clave, diagramas como diapositivas visuales y cierre. Los versículos citados completos van con el texto de la RVR1960.
3. Genera la página: `python3 scripts/generar_tema.py temas/<id>/tema-NN.json`.
4. Agrega `archivo: 'tema-NN.html'` al tema en el catálogo.
5. Corre `python3 scripts/validar_tema.py`, que debe dar todo OK.
6. Revisa la **cobertura de citas** como indica `presentacion-tema`: cada cita del texto del tema tiene que estar enlazada.
7. Haz commit ("<Título> — Tema N: <título>") y push.

Si una abreviatura bíblica es desconocida, agrégala al diccionario `LIBROS` de `scripts/generar_tema.py`. Si el contenido necesita un tipo de diapositiva que no existe, créalo como explica `presentacion-tema`.

## 6. Dudas: anótalas, no las corrijas

Esto aplica porque trabajas sin consultar:

- **No cambies citas ni datos del libro.** Si una cita parece equivocada, enlaza la que trae el libro y anótala en `temas/<id>/REVISAR.md`. Por ejemplo: el versículo no tiene relación con la frase y otro casi igual sí la tiene.
- Lo mismo para fechas, nombres o cifras dudosas de las ilustraciones.
- Corrige solo el **formato** de una cita, cuando no cambia el versículo: `Mt 27.12` → `Mt 27:12`, `Zc 11:13b` → `Zc 11:13`, `I 53:7` → `Is 53:7` porque "I" no es un libro. También estos van a `REVISAR.md`.
- Formato de cada entrada de `REVISAR.md`: tema y diapositiva, lo que dice el libro, qué dice ese versículo, la alternativa probable y qué dice. Si buscaste una fuente para un dato histórico, agrega su enlace y elige fuentes confiables: revistas o instituciones reconocidas y archivos, antes que Wikipedia.

## 7. Verificar al final

- `python3 scripts/validar_tema.py`: todo OK.
- Prueba la navegación de todos los temas: cada uno abre y llega a su última diapositiva sin errores. Puedes usar jsdom o Playwright.
- Revisa visualmente al menos 2 temas, a unos 1600×900 (TV) y 390×844 (teléfono). Si no hay internet en el navegador, usa Tailwind compilado en local.
- Abre `libro.html?id=<id>`: tiene que mostrar todos los temas con enlace.
- Actualiza `README.md`: agrega el libro y su estado en "Estado del libro…".

## 8. Informe final

Sé breve:

- La URL del libro: `https://frodorix.github.io/Pf/libro.html?id=<id>`.
- Cuántos temas y diapositivas quedaron.
- Las entradas de `REVISAR.md`, resumidas, para que el usuario decida.
- Qué no se pudo hacer, si algo quedó pendiente.

## Cuándo detenerse

1. **No puedes leer el archivo.** Pasa si no hay conector de Google Drive, si el archivo es privado o no está compartido contigo, o si la red bloquea la descarga. Pide que adjunten el archivo (PDF o Word) o que conecten Google Drive.
2. **El libro no autoriza su uso o no lo dice.** El sitio es público. Si los créditos no traen una autorización de uso, o la prohíben ("todos los derechos reservados" sin excepción), explica lo que encontraste y pregunta antes de publicar.
3. **El texto no se puede extraer.** Pasa con un PDF escaneado sin texto, o con un documento hecho solo de imágenes. Dilo y ofrece hacer OCR (`pdftoppm` + `tesseract -l spa`).
