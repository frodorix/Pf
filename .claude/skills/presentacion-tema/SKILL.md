---
name: presentacion-tema
description: Convierte el texto de un tema de un libro de estudio bíblico (como "Camino") en una presentación de diapositivas para el sitio Biblioteca de Estudio (repo frodorix/Pf), con citas enlazadas a Bible.com RVR1960. Úsalo para agregar un tema o un libro nuevo al sitio.
---

# Crear una presentación de tema para la Biblioteca de Estudio

El sitio es estático (GitHub Pages, rama `main` de `frodorix/Pf`). Cada tema se escribe como **una especificación JSON** en `temas/<libro>/tema-NN.json` y se convierte en HTML con `scripts/generar_tema.py`. No escribas el HTML a mano: edita el JSON y vuelve a generar.

## Flujo

1. **Obtener el texto del tema.** Del archivo, Drive o texto pegado. Si viene de un PDF, ubica el tema por su encabezado (p. ej. `Biblia 1. ¿Qué es la Biblia?`) y anota la **página del PDF** donde empieza (`pdftotext -f N -l N`).
2. **Leer el tema completo** y armar la lista de secciones: en estos libros cada sección es una pregunta en MAYÚSCULAS (`¿QUÉ ES LA PROFECÍA?`), con listas a, b, c…, citas bíblicas, ilustraciones y dinámicas, y cierra con **“Cristiano de Buen Perfil”** y un versículo.
3. **Escribir `temas/<libro>/tema-NN.json`** con las reglas de abajo (copia uno existente como base, p. ej. `temas/camino/tema-01.json`).
4. **Generar:** `python3 scripts/generar_tema.py temas/<libro>/tema-NN.json` → `libros/<libro>/tema-NN.html`.
5. **Registrar en `assets/js/catalog.js`:** en el tema, agregar `archivo: 'tema-NN.html'` (sin `archivo` aparece como “Próximamente”). Para un libro nuevo, ver “Libro nuevo”.
6. **Verificar** (ver “Verificación”) y hacer commit + push a `main`; Pages publica en 1–2 minutos.

## Mapeo texto → diapositivas

- **Portada** (siempre la primera): `titulo` = la pregunta del tema, `resaltar` = una palabra clave del título en ámbar, `texto` = el párrafo de introducción resumido en 2–3 frases.
- **Una diapositiva por sección** del libro. Título = la pregunta o el subtítulo de la sección; `eyebrow` = la sección o el término griego/hebreo/latino que la abre.
- **Listas largas** (más de 4–6 ítems) se parten en dos diapositivas (“• Parte 1”, “• Parte 2”), conservando las letras del libro (a, b, c…) en `marca`.
- **Cada cita del libro va como enlace**, en `refs` o en línea con `[[...]]`. Al terminar no debe faltar ninguna (ver Verificación).
- **El versículo más representativo** de cada sección va como cita completa (`cita` o `citas`), con el texto exacto de la **Reina-Valera 1960**, aunque el libro use otra redacción. Acórtalo con “…” si es largo.
- **Ilustraciones** del libro (relatos como “el reloj en la playa”) van resumidas en un `texto` o en un `destacado`.
- **Dinámicas y ejercicios para el líder** van en una diapositiva `dinamica`, con todas sus preguntas tal como están en el libro (no omitas ninguna sin consultar).
- **Leyes espirituales** (1ª–4ª) van en `citas` con `destacado` = el enunciado de la ley.
- **Preguntas puente** al final del tema (“¿Entonces, cuál es el problema?”) van en el `texto` del `cierre`.
- **Cierre** (siempre la última): resumen en 1–2 frases + `buen_perfil` con el versículo de “Cristiano de Buen Perfil”.
- **Diagramas:** si el libro dibuja algo, úsalo como diapositiva visual: el abismo hombre–Dios (`abismo`, con o sin `puente`), el círculo de la vida (`centro`), cuadros comparativos (`tabla`), analogías con dibujo (`ilustracion`).
- **No corrijas citas por tu cuenta.** Si una cita parece errónea (el versículo no tiene relación con la frase y otro casi igual sí la tiene), consulta al usuario antes de cambiarla, explicando qué dice cada versículo. Lo mismo para datos históricos de las ilustraciones. Si trabajas sin consultar (skill `importar-libro`), deja la cita del libro y anótala en `temas/<libro>/REVISAR.md`.
- Entre 7 y 14 diapositivas. Texto **resumido con tus palabras**, no párrafos copiados: se proyecta en una TV.
- Correcciones ya aprobadas o hechas en Camino: `Mt 5:7`→`Mt 5:17`, `I 53:7`→`Is 53:7`, `Jn 6:14`→`Jn 14:6`, `1 Co 6:2`→`2 Co 6:2`, `Jn 5:14-15`→`1 Jn 5:14-15`, `Ap 22:7`→`Ap 22:17`; `Is 57:12`→`Is 57:15`; `Jn 20:3` (tema 13) reemplazada por `Jn 14:23; 1 Jn 2:3; 1 Jn 5:3`. Todas aprobadas por el usuario.

## Formato del JSON

```json
{
  "libro": "camino", "libro_titulo": "Camino",
  "tema": "tema-01", "numero": 1, "titulo": "¿Qué es la Biblia?",
  "insignia": "Camino • Grupo de Estudio Personal — Iglesia Cristiana de la Familia",
  "diapositivas": [ { "tipo": "portada", ... }, ... ]
}
```

En cualquier texto: `**negrita**`, `[[Jn 3:16; Ro 1:19-20]]` (enlaces a versículos) y `[texto](https://...)` (enlace a la fuente de un dato histórico). No uses `*cursiva*` (no se interpreta).

**Citas:** `"Jn 3:16"`, `"Mt 13:10-17, 34-35"` (34-35 es del mismo capítulo), `"Ro 5:12-21; 6:23"` (6:23 es del mismo libro), `"Is 40"` (capítulo entero), `"Jonás 1-4"` (rango de capítulos: enlaza al primero), varias separadas por `;`. También se aceptan los nombres completos (`"Efesios 2:8-9"`, `"1 Juan 1:9"`). Abreviaturas aceptadas: las de la RVR (Gn, Ex, Lv, Nm, Dt, Jos, Jue, Rt, 1 S, 2 S, 1 R, 2 R, 1 Cr, 2 Cr, Esd, Neh, Est, Job, Sal, Pr, Ec, Cnt, Is, Jer, Lm, Ez, Dn, Os, Jl, Am, Abd, Jon, Mi, Nah, Hab, Sof, Hag, Zac/Zc, Mal, Mt, Mr, Lc, Jn, Hch, Ro, 1 Co, 2 Co, Gá, Ef, Fil, Col, 1 Ts, 2 Ts, 1 Ti, 2 Ti, Tit, Flm, He, Stg, 1 P, 2 P, 1 Jn, 2 Jn, 3 Jn, Jud, Ap). Una abreviatura desconocida detiene el generador con un mensaje claro; agrégala al diccionario `LIBROS` de `scripts/generar_tema.py` con su código USFM de Bible.com.

**Tipos de diapositiva** (todos aceptan `eyebrow`, `titulo` y opcional `intro`):

| tipo | campos | uso |
|---|---|---|
| `portada` | `titulo`, `resaltar`, `texto`, `nota`?, `cita`? | primera diapositiva |
| `tarjetas` | `columnas` (1–4), `tarjetas[]`: `titulo`, `texto`? o `items[]`?, `refs`?, `marca` (letra/número) o `icono` (Font Awesome, p. ej. `fa-dove`), `oscura`?; `cita`? al pie | listas a, b, c…; atributos; pasos |
| `columnas` | `columnas[]` (2): `etiqueta`, `texto`?, `items[]` (`icono`, `texto`, `refs`?, `nota`?), `cita`? | dos ideas lado a lado; ilustración + versículo |
| `citas` | `citas[]` (`texto`, `ref`), `destacado`? (`titulo`, `texto`) | versículos; leyes espirituales; oración |
| `tabla` | `encabezados[]`, `filas[][]` (celdas con `[[citas]]`), `nota`? | profecías, cuadros comparativos |
| `dinamica` | `titulo`, `intro`?, `pasos[]`, `preguntas[]`?, `nota`? | dinámicas e ilustraciones para el líder (fondo oscuro) |
| `abismo` | `izquierda`, `derecha`, `intentos[]` + `etiqueta_intentos`, o `puente` (p. ej. "Jesús"); `pregunta`?, `cita`? | hombre separado de Dios / Jesús como puente |
| `centro` | `paneles[]`: `titulo`, `centro`, `anillo[]`, `fuera`?, `texto` | quién gobierna la vida (incrédulo / religioso / cristiano) |
| `ilustracion` | `dibujo` (dibujo predefinido en `ILUSTRACIONES`, p. ej. `sol`), `subtitulo`, `texto`, `partes[]` (`etiqueta`, `nombre`, `texto`), `citas[]` | una analogía con dibujo (la Trinidad y el sol) |
| `cierre` | `texto`, `citas[]`?, `buen_perfil` (`texto`, `ref`, `etiqueta`? = "Cristiano de Buen Perfil" por defecto, `icono`?) | última diapositiva; en libros sin ese recuadro usa otra `etiqueta` (p. ej. "Versículo central") |

Si el contenido necesita una forma que ningún tipo cubre, agrega una función `d_<tipo>` en `scripts/generar_tema.py` siguiendo las existentes (Tailwind por CDN, colores slate/ámbar) y regístrala en `TIPOS`; documenta el tipo en esta tabla.

## Libro nuevo

1. En `assets/js/catalog.js` agrega el libro: `id` (minúsculas, sin tildes = nombre de carpeta), `titulo`, `subtitulo`, `descripcion`, `credito` (autorización de uso del libro), `fuente` (URL del PDF original) y `temas[]` con todos sus temas (`id`, `numero`, `titulo`, `clave`, `pagina`, `resumen`); los aún no hechos sin `archivo`.
2. Crea `temas/<id>/` y `libros/<id>/`; en cada JSON usa `"libro": "<id>"` y la `insignia` del libro.

## Verificación

- `python3 scripts/validar_tema.py` → todos `OK` (catálogo ↔ archivos, primera diapositiva activa, enlaces de Bible.com bien formados).
- **Cobertura de citas:** extrae todas las referencias del texto del tema (regex `((?:[123] )?[A-ZÁÉÍÓÚ][a-záéíóú]{0,4}) (\d+(?::\d+(?:-\d+)?)?)`), conviértelas con `parsear_citas` de `scripts/generar_tema.py` y comprueba que cada URL esté en el HTML. Solo pueden faltar las que están dentro de un rango ya enlazado o las erratas corregidas.
- **Mírala:** sirve el sitio (`python3 -m http.server`) y abre el tema a ~1600×900 (TV) y ~390×844 (teléfono): nada cortado, tarjetas legibles, navegación con flechas. Si no hay navegador con internet, captura con Playwright y Tailwind compilado localmente.
- Abre `libro.html?id=<libro>` y confirma que el tema aparece con enlace.
