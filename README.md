# Biblioteca de Estudio

Sitio estático (HTML + Tailwind por CDN + JavaScript sin build) para proyectar y estudiar temas bíblicos en forma de diapositivas. Se publica con **GitHub Pages** desde la rama `main`.

- URL pública: `https://frodorix.github.io/Pf/`
- Flujo de uso: **Inicio** (lista de libros) → **Libro** (lista de temas) → **Tema** (diapositivas).
- Cada `push` o merge a `main` republica el sitio solo, en uno o dos minutos (se ve en la pestaña *Actions*).

## Estado del libro Camino

Los 13 temas están publicados (`libros/camino/tema-01.html` … `tema-13.html`). Todos se generan desde `temas/camino/tema-NN.json` (el Tema 3, hecho a mano al principio, también se pasó al generador sin cambiar su contenido). Cada tema tiene en la barra superior un ícono de PDF que abre el libro original en Drive (`fuente` en el catálogo) con el número de página del PDF (`pagina`). Drive no salta siempre a esa página, pero el número queda visible.

## Estado de la Guía para Pequeñas Familias

Los 10 temas están publicados (`libros/guia-pequenas-familias/`), importados desde un documento Word en Drive con el skill `importar-libro`. Los temas no llevan número de página porque el original no es un PDF. Los puntos pendientes de revisar están en `temas/guia-pequenas-familias/REVISAR.md`.

## Estado de Un mensaje a la conciencia

Los 12 temas están publicados (`libros/un-mensaje-a-la-conciencia/`), importados desde un Google Doc (Drive lo exporta a PDF) con el skill `importar-libro`. Pendientes en `temas/un-mensaje-a-la-conciencia/REVISAR.md`.

## Estructura

```
index.html                  Inicio: lista de libros (se dibuja desde el catálogo)
libro.html                  Página genérica de libro: libro.html?id=<id> lista sus temas
assets/
  css/estilos.css           Estilos compartidos (crema/azul marino/ámbar, enlaces de versículos, modo diapositivas)
  js/catalog.js             CATÁLOGO: única fuente de verdad de libros y temas
  js/portal.js              Dibuja Inicio y Libro a partir del catálogo ("Próximamente" si un tema no tiene archivo)
  js/slides.js              Motor de diapositivas (barra superior, ícono del libro original, controles, índice de citas, teclado y deslizar)
temas/
  camino/tema-NN.json       Contenido de cada tema (fuente editable)
libros/
  camino/tema-NN.html       Páginas generadas
  plantilla/tema-plantilla.html   Plantilla HTML mínima (alternativa al generador)
scripts/
  generar_tema.py           JSON → HTML; convierte citas ("Jn 3:16") en enlaces a Bible.com
  validar_tema.py           Revisa temas contra el catálogo
  extraer_libro.py          Divide un libro (PDF, Word u ODT) en temas, para importarlo
.claude/skills/presentacion-tema/SKILL.md   Skill para crear un tema
.claude/skills/importar-libro/SKILL.md      Skill para importar un libro completo desde la URL del PDF
CLAUDE.md                   Reglas clave del repo para Claude
```

La barra superior, los botones, los puntos, el contador y el índice de citas los agrega `assets/js/slides.js`, así que un cambio de diseño se hace una sola vez.

## Agregar un tema nuevo (recomendado: con el generador)

1. Copia un JSON existente, por ejemplo `temas/camino/tema-01.json`, a `temas/<libro>/tema-NN.json`.
2. Cambia `libro`, `tema`, `numero`, `titulo` y escribe las diapositivas. Los tipos disponibles (`portada`, `tarjetas`, `columnas`, `citas`, `tabla`, `dinamica`, `abismo`, `centro`, `ilustracion`, `cierre`) y sus campos están en `.claude/skills/presentacion-tema/SKILL.md`.
   - Citas: escribe `"refs": "Jn 3:16; Ro 1:19-20"` o en cualquier texto `[[Jn 3:16]]`; se vuelven enlaces solos.
   - `**negrita**` en cualquier texto.
3. Genera: `python3 scripts/generar_tema.py temas/<libro>/tema-NN.json`
4. En `assets/js/catalog.js` agrega `archivo: 'tema-NN.html'` al tema (sin `archivo` aparece como "Próximamente").
5. Valida: `python3 scripts/validar_tema.py`
6. Commit y push a `main`.

Para cambiar un tema ya generado, **edita su JSON y vuelve a generar**; no edites el HTML a mano (se sobrescribe).

Con Claude: pide "crea el tema N del libro X con el skill presentacion-tema" y pásale el texto o el enlace al libro.

### Sin generador (a mano)

Copia `libros/plantilla/tema-plantilla.html`, cambia `data-libro`, `data-tema` y `<title>`, y reemplaza las diapositivas (`<section class="slide">`, la primera con `active`). Regístralo en el catálogo igual que arriba.

## Importar un libro completo con Claude

Pídele "importa este libro con el skill importar-libro: <URL>". La URL puede ser de un PDF, un Google Doc o un Word (en Drive u otro sitio). Hará todo: descargar el documento (los Google Docs y Word se pasan a PDF), detectar los temas y sus páginas, registrar el libro, crear cada presentación (un commit por tema) y verificar. Las citas o datos dudosos del libro no los cambia: los anota en `temas/<libro>/REVISAR.md` para que decidas.

## Agregar un libro nuevo (a mano)

1. Agrega el libro en `assets/js/catalog.js`, dentro de `libros`:
   ```js
   {
     id: 'fundamentos',                 // carpeta en libros/ y temas/
     titulo: 'Fundamentos',
     subtitulo: 'Subtítulo opcional',
     descripcion: 'Descripción corta que sale en la tarjeta.',
     credito: 'Autorización de uso del material.',
     fuente: 'https://drive.google.com/file/d/.../view',   // libro original (opcional)
     temas: [
       { id: 'tema-01', numero: 1, titulo: '…', clave: 'Palabra clave', pagina: 5, resumen: '…' }
     ]
   }
   ```
2. Crea `temas/fundamentos/` y genera sus temas como arriba. `libro.html?id=fundamentos` se dibuja solo.

## Reglas del catálogo (lo que más se rompe)

- `libros[].id` = nombre de la carpeta en `libros/`.
- `temas[].id` = valor de `data-tema` en el HTML del tema.
- `libros[].id` = valor de `data-libro` en el HTML del tema.
- `temas[].archivo` = nombre del archivo dentro de `libros/<id>/`.
- Los temas se ordenan por `numero` en la lista del libro.
- Si algo no coincide, el tema abre igual pero sin título ni enlace correcto de regreso.

## Patrones de diapositiva del Tema 3 (referencia de estilo)

El generador reproduce estos patrones (ver `temas/camino/tema-03.json`). Como referencia visual, en `libros/camino/tema-03.html`:

- **Portada** (diapositiva 1): fondo azul marino, insignia, título grande y recuadro con la idea central.
- **Tres tarjetas** (diapositiva 2): rejilla `md:grid-cols-3` con una tarjeta oscura destacada.
- **Dos columnas con cita** (diapositivas 3, 4 y 5): tarjeta con lista, enlaces de versículos y `<blockquote>` al pie.
- **Atributos en rejilla 2×2** (diapositivas 6, 7, 9 y 10): tarjeta con título, explicación y fila de citas.
- **Ilustración + citas** (diapositiva 8): SVG inline a la izquierda y dos citas a la derecha.
- **Cierre** (diapositiva 11): dos citas y un recuadro oscuro final.

## Citas bíblicas (Bible.com, Reina-Valera 1960)

Todos los versículos son enlaces con la clase `verse-link` (o `verse-link-dark` sobre fondo oscuro) que abren en una pestaña nueva. El botón **Índice de Citas** del tema se arma solo con todos los enlaces `verse-link` de la página, sin repetidos.

Formato del enlace:

```
https://www.bible.com/es/bible/149/<LIBRO>.<capítulo>.<versículos>.RVR1960
```

Ejemplos: `JHN.3.16`, `PSA.19.1-2`, `ROM.1.19-20`, `1CO.8.5-6`, `2TI.3.15-16`. `149` es el código de la versión Reina-Valera 1960. El código del libro es el estándar de tres caracteres de Bible.com (`GEN`, `EXO`, `PSA`, `ISA`, `MAT`, `MRK`, `JHN`, `ROM`, `1CO`, `2CO`, `HEB`, `JAS`, `1JN`, etc.).

Enlace en el HTML:

```html
<a class="verse-link" href="https://www.bible.com/es/bible/149/JHN.3.16.RVR1960" target="_blank" rel="noopener noreferrer">Jn 3:16 <i class="fa-solid fa-arrow-up-right-from-square text-[10px]"></i></a>
```

## Navegación en las diapositivas

- Botones **Anterior / Siguiente** y puntos clicables.
- Teclado: flechas izquierda y derecha; `Esc` cierra el índice de citas.
- Teléfono y tablet: deslizar a izquierda o derecha.
- Botón de pantalla completa para proyectar en TV.
- No hay avance por clic en la pantalla, a propósito, para poder tocar los enlaces de versículos sin cambiar de diapositiva.

## Compatibilidad con teléfono (ya resuelta, no deshacer)

- `body.modo-slides` usa `100dvh`: la barra del navegador móvil no tapa los botones de abajo.
- Las diapositivas no usan centrado vertical rígido: si el contenido es más alto que la pantalla, empieza arriba y se desplaza.
- En pantallas chicas los botones del pie son solo ícono (mínimo 44 px) y el pie respeta el área segura del teléfono.
- Las páginas de tema llevan `viewport-fit=cover` y `theme-color` oscuro; la barra superior respeta el área segura y el fondo de `html` es oscuro, para que en pantalla completa no aparezca una franja blanca arriba. Copia ese `<meta>` al crear temas nuevos (la plantilla ya lo trae).
- Al crear diapositivas nuevas, revisa que se vean bien en ancho de 360 px.

## Probar en local

Los archivos se pueden abrir directo, pero conviene un servidor local por las rutas relativas:

```bash
python -m http.server 8000
# abrir http://localhost:8000/
```

Se necesita internet para cargar Tailwind, Google Fonts y Font Awesome (CDN).

## Publicación

1. Repositorio `frodorix/Pf`, rama `main`.
2. *Settings → Pages → Build and deployment → Deploy from a branch → `main` / `(root)`*.
3. Después de cada push, espera uno o dos minutos y recarga sin caché (Ctrl+F5) si no ves el cambio.

## Pendientes e ideas para continuar

- [x] Libro Camino completo (13 temas).
- [ ] Integrar los demás libros.
- [ ] Revisar `descripcion` del libro Camino y el `subtitulo` del sitio en `assets/js/catalog.js`.
- [ ] Idea: botones "Tema anterior / siguiente" al final de cada tema, usando el orden del catálogo.
- [ ] Idea: dominio propio (Settings → Pages → Custom domain).
