# Biblioteca de Estudio (frodorix/Pf)

Sitio estático en GitHub Pages (`https://frodorix.github.io/Pf/`), rama `main`; cada push publica en 1–2 minutos. Sin build: HTML + Tailwind/Font Awesome/Google Fonts por CDN + JS.

## Reglas clave

- **Crear o cambiar un tema:** usa el skill `.claude/skills/presentacion-tema/SKILL.md`. El contenido vive en `temas/<libro>/tema-NN.json`; el HTML en `libros/<libro>/` se genera con `python3 scripts/generar_tema.py <json>`. No edites a mano un HTML generado: todos los temas, incluido el 3, salen del generador.
- **Importar un libro completo desde una URL (PDF, Google Doc o Word):** skill `.claude/skills/importar-libro/SKILL.md` (usa `scripts/extraer_libro.py`; la carpeta `trabajo/` no se sube).
- **Catálogo único:** `assets/js/catalog.js`. `libros[].id` = carpeta y `data-libro`; `temas[].id` = `data-tema`; `archivo` presente = publicado, ausente = "Próximamente"; `pagina` = página del PDF `fuente`.
- **Citas bíblicas:** siempre enlaces a Bible.com RVR1960 (`https://www.bible.com/es/bible/149/<USFM>.<cap>.<vers>.RVR1960`), que el generador arma desde texto como `Jn 3:16`. Versículos citados completos: texto exacto de la RVR1960.
- **No tocar sin motivo:** `assets/js/slides.js` (barra, navegación, índice de citas, ícono del original) y `assets/css/estilos.css` (100dvh, safe-area, theme-color: arreglos de móvil y pantalla completa).
- **Antes de push:** `python3 scripts/validar_tema.py` debe dar todo OK.
- Commits en español, uno por tema.

Más detalle: `README.md`.
