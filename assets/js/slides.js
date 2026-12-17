/* ==========================================================
   Motor de diapositivas.
   Las páginas de tema solo traen el <main id="slides-wrapper">
   con sus <section class="slide">; este script agrega la barra
   superior, los controles, el índice de citas y la navegación.
   ========================================================== */
(function () {
  'use strict';

  const body = document.body;
  const root = body.dataset.root || './';
  const cat = window.CATALOG || { libros: [] };
  const libro = cat.libros.find((l) => l.id === body.dataset.libro) || null;
  const tema = libro ? libro.temas.find((t) => t.id === body.dataset.tema) || null : null;

  const main = document.getElementById('slides-wrapper');
  if (!main) return;
  const slides = main.querySelectorAll('.slide');
  const total = slides.length;
  let actual = 0;

  const esc = (s) =>
    String(s == null ? '' : s).replace(/[&<>"']/g, (c) =>
      ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c])
    );

  if (libro && tema) {
    document.title = `Tema ${tema.numero}: ${tema.titulo} — ${libro.titulo}`;
  }

  const volverHref = libro ? `${root}libro.html?id=${encodeURIComponent(libro.id)}` : `${root}index.html`;
  const volverTxt = libro ? libro.titulo : 'Inicio';
  const etiquetaTema = tema ? `Tema ${tema.numero}` : 'Tema';
  const tituloTema = tema ? tema.titulo : '';

  /* ---------- Barra superior ---------- */
  const header = document.createElement('header');
  header.className =
    'bg-slate-900 text-amber-50 px-3 sm:px-8 py-2.5 sm:py-3 flex items-center justify-between gap-2 border-b border-slate-800 shrink-0 z-40';
  header.innerHTML = `
    <div class="flex items-center gap-2 sm:gap-3 min-w-0">
      <a href="${esc(volverHref)}" aria-label="Volver a ${esc(volverTxt)}" title="Volver a ${esc(volverTxt)}"
         class="text-xs sm:text-sm bg-slate-800 hover:bg-slate-700 text-amber-200 border border-slate-700 px-3 py-1.5 rounded-lg flex items-center gap-1.5 transition shrink-0">
        <i class="fa-solid fa-arrow-left text-amber-400"></i>
        <span class="hidden sm:inline">${esc(volverTxt)}</span>
      </a>
      <span class="bg-amber-600 text-white text-xs font-bold px-2.5 py-1 rounded-md tracking-wider uppercase shrink-0">${esc(etiquetaTema)}</span>
      <span class="font-serif-title text-base sm:text-lg font-semibold text-amber-100 hidden sm:inline truncate">${esc(tituloTema)}</span>
      ${libro ? `<span class="text-xs text-slate-400 hidden lg:inline truncate">• ${esc(libro.titulo)}${libro.subtitulo ? ' — ' + esc(libro.subtitulo) : ''}</span>` : ''}
    </div>
    <div class="flex items-center gap-2 sm:gap-3 shrink-0">
      ${libro && libro.fuente ? `<a href="${esc(libro.fuente)}${tema && tema.pagina ? '#page=' + encodeURIComponent(tema.pagina) : ''}" target="_blank" rel="noopener noreferrer"
         title="Ver en el libro original${tema && tema.pagina ? ' (pág. ' + esc(tema.pagina) + ' del PDF)' : ''}" aria-label="Ver en el libro original${tema && tema.pagina ? ', página ' + esc(tema.pagina) : ''}"
         class="text-xs sm:text-sm text-slate-400 hover:text-amber-300 px-2 py-1.5 rounded-lg transition flex items-center gap-1">
        <i class="fa-regular ${/docs\.google\.com\/document|\.docx?(\?|$)/i.test(libro.fuente) ? 'fa-file-lines' : 'fa-file-pdf'}"></i>${tema && tema.pagina ? `<span class="text-[11px] hidden sm:inline">p. ${esc(tema.pagina)}</span>` : ''}
      </a>` : ''}
      <button type="button" id="btn-indice" title="Abrir índice de todas las citas bíblicas" aria-label="Índice de citas"
        class="text-xs sm:text-sm bg-slate-800 hover:bg-slate-700 text-amber-200 border border-slate-700 px-3 py-1.5 rounded-lg flex items-center gap-1.5 transition cursor-pointer">
        <i class="fa-solid fa-book-bible text-amber-400"></i>
        <span class="hidden sm:inline">Índice de Citas</span>
      </button>
      <button type="button" id="btn-fullscreen" title="Alternar pantalla completa" aria-label="Pantalla completa"
        class="text-xs sm:text-sm bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 px-3 py-1.5 rounded-lg transition cursor-pointer">
        <i class="fa-solid fa-expand"></i>
      </button>
    </div>`;
  header.style.paddingTop = 'max(0.625rem, env(safe-area-inset-top))';
  main.before(header);

  /* ---------- Barra inferior ---------- */
  const footer = document.createElement('footer');
  footer.className =
    'bg-white border-t border-amber-900/15 px-3 sm:px-8 py-2.5 sm:py-3 flex items-center justify-between gap-2 shrink-0 z-40';
  footer.style.paddingBottom = 'max(0.625rem, env(safe-area-inset-bottom))';
  footer.innerHTML = `
    <button type="button" id="btn-prev" aria-label="Diapositiva anterior"
      class="flex items-center justify-center gap-2 min-w-[44px] min-h-[44px] px-3 sm:px-4 py-2 rounded-xl bg-slate-100 hover:bg-slate-200 disabled:opacity-40 disabled:pointer-events-none text-slate-800 font-semibold text-sm transition cursor-pointer shrink-0">
      <i class="fa-solid fa-chevron-left"></i>
      <span class="hidden sm:inline">Anterior</span>
    </button>
    <div class="flex flex-col items-center gap-1.5 min-w-0">
      <div id="dots-container" class="flex items-center gap-1 sm:gap-1.5 flex-wrap justify-center"></div>
      <span id="slide-counter" class="text-xs font-medium text-slate-500"></span>
    </div>
    <button type="button" id="btn-next" aria-label="Diapositiva siguiente"
      class="flex items-center justify-center gap-2 min-w-[44px] min-h-[44px] px-3 sm:px-4 py-2 rounded-xl bg-amber-700 hover:bg-amber-800 disabled:opacity-40 disabled:pointer-events-none text-white font-semibold text-sm transition cursor-pointer shadow-sm shrink-0">
      <span class="hidden sm:inline">Siguiente</span>
      <i class="fa-solid fa-chevron-right"></i>
    </button>`;
  main.after(footer);

  /* ---------- Modal: índice de citas ---------- */
  const modal = document.createElement('div');
  modal.id = 'index-modal';
  modal.className =
    'hidden fixed inset-0 bg-slate-950/70 backdrop-blur-sm z-50 flex items-center justify-center p-4';
  modal.innerHTML = `
    <div class="bg-white rounded-2xl max-w-3xl w-full max-h-[82vh] flex flex-col shadow-2xl border border-slate-200 overflow-hidden">
      <div class="px-6 py-4 bg-slate-900 text-white flex items-center justify-between">
        <div class="flex items-center gap-2.5">
          <i class="fa-solid fa-book-bible text-amber-400"></i>
          <h3 class="font-serif-title text-xl font-bold">Índice de Citas Bíblicas${tema ? ' — Tema ' + esc(tema.numero) : ''}</h3>
        </div>
        <button type="button" id="btn-cerrar-indice" class="text-slate-300 hover:text-white p-1.5 rounded-lg cursor-pointer" aria-label="Cerrar índice">
          <i class="fa-solid fa-xmark text-lg"></i>
        </button>
      </div>
      <div class="p-6 overflow-y-auto space-y-4">
        <p class="text-sm text-slate-600">
          Todas las citas de este tema apuntan directamente a <strong>Bible.com (Reina-Valera 1960)</strong>. Haz clic en cualquiera para abrirla en una pestaña nueva:
        </p>
        <div id="all-verses-list" class="flex flex-wrap gap-2"></div>
      </div>
    </div>`;
  footer.after(modal);

  const btnPrev = document.getElementById('btn-prev');
  const btnNext = document.getElementById('btn-next');
  const counter = document.getElementById('slide-counter');
  const dotsContainer = document.getElementById('dots-container');

  /* ---------- Navegación ---------- */
  function construirPuntos() {
    dotsContainer.innerHTML = '';
    for (let i = 0; i < total; i++) {
      const dot = document.createElement('button');
      dot.type = 'button';
      dot.setAttribute('aria-label', `Ir a diapositiva ${i + 1}`);
      dot.className = `h-2.5 rounded-full transition-all cursor-pointer ${
        i === actual ? 'w-7 bg-amber-700' : 'w-2.5 bg-slate-300 hover:bg-slate-400'
      }`;
      dot.addEventListener('click', () => irA(i));
      dotsContainer.appendChild(dot);
    }
  }

  function actualizarControles() {
    counter.textContent = `Diapositiva ${actual + 1} de ${total}`;
    btnPrev.disabled = actual === 0;
    btnNext.disabled = actual === total - 1;
    construirPuntos();
  }

  function irA(i) {
    if (i < 0 || i >= total) return;
    slides[actual].classList.remove('active');
    actual = i;
    slides[actual].classList.add('active');
    slides[actual].scrollTop = 0;
    actualizarControles();
  }

  const cambiar = (delta) => irA(actual + delta);
  btnPrev.addEventListener('click', () => cambiar(-1));
  btnNext.addEventListener('click', () => cambiar(1));

  // Teclado: flechas izquierda/derecha, Escape cierra el índice
  document.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight') cambiar(1);
    else if (e.key === 'ArrowLeft') cambiar(-1);
    else if (e.key === 'Escape') modal.classList.add('hidden');
  });

  // Táctil: deslizar a izquierda/derecha
  let tx = 0, ty = 0;
  main.addEventListener('touchstart', (e) => {
    tx = e.changedTouches[0].clientX;
    ty = e.changedTouches[0].clientY;
  }, { passive: true });
  main.addEventListener('touchend', (e) => {
    const dx = e.changedTouches[0].clientX - tx;
    const dy = e.changedTouches[0].clientY - ty;
    if (Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(dy) * 1.5) cambiar(dx < 0 ? 1 : -1);
  }, { passive: true });

  /* ---------- Pantalla completa ---------- */
  document.getElementById('btn-fullscreen').addEventListener('click', () => {
    try {
      if (!document.fullscreenElement) document.documentElement.requestFullscreen();
      else document.exitFullscreen();
    } catch (err) { /* el navegador puede restringirlo */ }
  });

  /* ---------- Índice de citas ---------- */
  function llenarIndice() {
    const lista = document.getElementById('all-verses-list');
    const vistos = new Set();
    main.querySelectorAll('a.verse-link, a.verse-link-dark').forEach((link) => {
      const etiqueta = link.textContent.replace('— Leer en Bible.com', '').trim();
      const href = link.getAttribute('href');
      const clave = `${etiqueta}|${href}`;
      if (vistos.has(clave)) return;
      vistos.add(clave);
      const a = document.createElement('a');
      a.href = href;
      a.target = '_blank';
      a.rel = 'noopener noreferrer';
      a.className = 'verse-link';
      a.innerHTML = `${esc(etiqueta)} <i class="fa-solid fa-arrow-up-right-from-square text-[10px]"></i>`;
      lista.appendChild(a);
    });
  }

  const alternarIndice = () => modal.classList.toggle('hidden');
  document.getElementById('btn-indice').addEventListener('click', alternarIndice);
  document.getElementById('btn-cerrar-indice').addEventListener('click', alternarIndice);
  modal.addEventListener('click', (e) => {
    if (e.target === modal) modal.classList.add('hidden');
  });

  /* ---------- Inicio ---------- */
  actualizarControles();
  llenarIndice();
})();
