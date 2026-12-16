# Biblioteca de Estudio

Sitio estático (HTML + Tailwind por CDN + JavaScript sin build) para proyectar y estudiar temas bíblicos en forma de diapositivas. Se publica con **GitHub Pages** desde la rama `main`.

- URL pública: `https://frodorix.github.io/Pf/`
- Flujo de uso: **Inicio** (lista de libros) → **Libro** (lista de temas) → **Tema** (diapositivas).
- Cada `push` o merge a `main` republica el sitio solo, en uno o dos minutos (se ve en la pestaña *Actions*).

## Estructura

```
index.html                  Inicio: lista de libros (se dibuja desde el catálogo)
libro.html                  Página genérica de libro: libro.html?id=<id> lista sus temas
assets/
  css/estilos.css           Estilos compartidos (tema crema/azul marino/ámbar, enlaces de versículos, modo diapositivas)
  js/catalog.js             CATÁLOGO: única fuente de verdad de libros y temas
  js/portal.js              Dibuja Inicio y Libro a partir del catálogo
  js/slides.js              Motor de diapositivas (barra superior, controles, índice de citas, teclado y deslizar)
libros/
  camino/
    tema-03.html            Tema 3: ¿Quién es Dios?
  plantilla/
    tema-plantilla.html     Plantilla para crear temas nuevos
```

Los temas solo contienen sus diapositivas (`<section class="slide">`). La barra superior, los botones, los puntos de navegación, el contador y el índice de citas los agrega `assets/js/slides.js`, así que un cambio de diseño se hace una sola vez.

## Agregar un tema nuevo a un libro existente

1. Copia `libros/plantilla/tema-plantilla.html` a `libros/<id-del-libro>/tema-NN.html` (por ejemplo `libros/camino/tema-04.html`).
2. En el `<body>` cambia los dos datos:
   - `data-libro="camino"` (el `id` del libro en el catálogo)
   - `data-tema="tema-04"` (el `id` del tema en el catálogo)
3. En `<title>` pon el título del tema.
4. Reemplaza las diapositivas de ejemplo por las reales. Cada `<section class="slide">` es una diapositiva. **La primera debe llevar además la clase `active`.**
5. Registra el tema en `assets/js/catalog.js`, dentro de `temas` del libro:
   ```js
   {
     id: 'tema-04',
     numero: 4,
     titulo: 'Título del tema',
     resumen: 'Una frase que aparece en la lista de temas.',
     archivo: 'tema-04.html'
   }
   ```
6. Haz commit y push a `main`. El tema aparece solo en la lista del libro.

## Agregar un libro nuevo

1. Crea la carpeta `libros/<id>/` (el `id` va en minúsculas, sin espacios ni tildes, por ejemplo `fundamentos`).
2. Agrega el libro en `assets/js/catalog.js`, dentro de `libros`:
   ```js
   {
     id: 'fundamentos',
     titulo: 'Fundamentos',
     subtitulo: 'Subtítulo opcional',
     descripcion: 'Descripción corta que sale en la tarjeta.',
     temas: []
   }
   ```
3. Agrega sus temas siguiendo los pasos de arriba. No hace falta crear ninguna página de libro: `libro.html?id=fundamentos` la dibuja el catálogo.

## Reglas del catálogo (lo que más se rompe)

- `libros[].id` = nombre de la carpeta en `libros/`.
- `temas[].id` = valor de `data-tema` en el HTML del tema.
- `libros[].id` = valor de `data-libro` en el HTML del tema.
- `temas[].archivo` = nombre del archivo dentro de `libros/<id>/`.
- Los temas se ordenan por `numero` en la lista del libro.
- Si algo no coincide, el tema abre igual pero sin título ni enlace correcto de regreso.

## Patrones de diapositiva ya usados en el Tema 3

Para mantener el mismo estilo, copia el HTML de estas diapositivas de `libros/camino/tema-03.html`:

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

- [ ] Integrar el siguiente tema y los demás libros.
- [ ] Revisar y ajustar `descripcion` del libro Camino y el `subtitulo` del sitio en `assets/js/catalog.js`.
- [ ] Idea: botones "Tema anterior / siguiente" al final de cada tema, usando el orden del catálogo.
- [ ] Idea: dominio propio (Settings → Pages → Custom domain).
