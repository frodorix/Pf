/* ==========================================================
   Portal: dibuja la página de inicio (lista de libros) y la
   página de libro (lista de temas) a partir de catalog.js.
   ========================================================== */
(function () {
  'use strict';

  const cat = window.CATALOG || { sitio: {}, libros: [] };
  const sitio = cat.sitio || {};
  const app = document.getElementById('app');
  const pagina = document.body.dataset.pagina;
  if (!app) return;

  const esc = (s) =>
    String(s == null ? '' : s).replace(/[&<>"']/g, (c) =>
      ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c])
    );
  const contar = (n) => (n === 1 ? '1 tema' : `${n} temas`);

  const pie = `
    <footer class="border-t border-amber-900/10 mt-12 py-6 text-center text-xs text-slate-500">
      ${esc(sitio.titulo || 'Biblioteca de Estudio')}
    </footer>`;

  /* ---------- Inicio: lista de libros ---------- */
  function renderInicio() {
    document.title = sitio.titulo || 'Biblioteca de Estudio';

    const tarjetas = cat.libros.map((l) => {
      const n = (l.temas || []).length;
      return `
        <a href="libro.html?id=${encodeURIComponent(l.id)}"
           class="group block bg-white rounded-2xl border border-amber-900/15 shadow-sm hover:shadow-lg hover:-translate-y-0.5 transition overflow-hidden">
          <div class="bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 text-amber-50 px-6 py-6 flex items-center gap-4">
            <div class="w-12 h-12 rounded-xl bg-amber-500/20 border border-amber-400/30 text-amber-300 flex items-center justify-center text-xl shrink-0">
              <i class="fa-solid fa-book-open"></i>
            </div>
            <div class="min-w-0">
              <h3 class="font-serif-title text-2xl font-bold text-white truncate">${esc(l.titulo)}</h3>
              ${l.subtitulo ? `<p class="text-sm text-slate-300 truncate">${esc(l.subtitulo)}</p>` : ''}
            </div>
          </div>
          <div class="px-6 py-4 flex items-center justify-between gap-3">
            <p class="text-sm text-slate-600">${esc(l.descripcion || '')}</p>
            <span class="shrink-0 text-xs font-bold text-amber-800 bg-amber-100 px-2.5 py-1 rounded-full whitespace-nowrap">${contar(n)}</span>
          </div>
        </a>`;
    }).join('');

    app.innerHTML = `
      <header class="bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 text-amber-50 px-6 py-12 sm:py-16">
        <div class="max-w-5xl mx-auto">
          <div class="inline-flex items-center gap-2 bg-amber-500/15 border border-amber-400/30 text-amber-300 px-3.5 py-1.5 rounded-full text-xs sm:text-sm font-semibold tracking-wide uppercase mb-5">
            <i class="fa-solid fa-book-bible"></i><span>Estudio bíblico</span>
          </div>
          <h1 class="font-serif-title text-4xl sm:text-5xl font-bold text-white leading-tight mb-4">${esc(sitio.titulo || 'Biblioteca de Estudio')}</h1>
          <div class="w-16 h-1.5 bg-amber-500 rounded-full mb-5"></div>
          <p class="text-lg text-slate-300 max-w-2xl">${esc(sitio.subtitulo || '')}</p>
        </div>
      </header>
      <main class="max-w-5xl mx-auto px-5 sm:px-8 py-10">
        <h2 class="text-xs font-bold uppercase tracking-widest text-amber-700 mb-5">Libros</h2>
        ${tarjetas
          ? `<div class="grid grid-cols-1 sm:grid-cols-2 gap-6">${tarjetas}</div>`
          : '<p class="text-slate-600">Aún no hay libros publicados.</p>'}
      </main>
      ${pie}`;
  }

  /* ---------- Libro: lista de temas ---------- */
  function renderLibro() {
    const id = new URLSearchParams(location.search).get('id');
    const libro = cat.libros.find((l) => l.id === id);

    if (!libro) {
      document.title = `Libro no encontrado — ${sitio.titulo || ''}`;
      app.innerHTML = `
        <main class="max-w-3xl mx-auto px-6 py-20 text-center">
          <h1 class="font-serif-title text-3xl font-bold mb-3">No encontramos ese libro</h1>
          <p class="text-slate-600 mb-6">Revisa el enlace o vuelve a la lista de libros.</p>
          <a href="index.html" class="inline-flex items-center gap-2 px-4 py-2 rounded-xl bg-amber-700 hover:bg-amber-800 text-white font-semibold text-sm transition">
            <i class="fa-solid fa-arrow-left"></i> Todos los libros
          </a>
        </main>`;
      return;
    }

    document.title = `${libro.titulo} — ${sitio.titulo || 'Biblioteca de Estudio'}`;
    const temas = (libro.temas || []).slice().sort((a, b) => a.numero - b.numero);

    const filas = temas.map((t) => {
      const listo = Boolean(t.archivo);
      const etiqueta = `
          <p class="text-xs font-bold uppercase tracking-widest ${listo ? 'text-amber-700' : 'text-slate-400'} flex flex-wrap items-center gap-2">
            <span>Tema ${esc(t.numero)}</span>
            ${t.clave ? `<span class="normal-case tracking-normal font-semibold ${listo ? 'bg-amber-50 text-amber-800 border-amber-200' : 'bg-slate-50 text-slate-500 border-slate-200'} border px-2 py-0.5 rounded-full">${esc(t.clave)}</span>` : ''}
            ${listo ? '' : '<span class="normal-case tracking-normal font-semibold bg-slate-100 text-slate-500 px-2 py-0.5 rounded-full">Próximamente</span>'}
          </p>`;
      const cuerpo = `
        <div class="w-12 h-12 sm:w-14 sm:h-14 rounded-xl ${listo ? 'bg-amber-100 text-amber-800' : 'bg-slate-100 text-slate-400'} flex items-center justify-center font-serif-title font-bold text-xl sm:text-2xl shrink-0">${esc(t.numero)}</div>
        <div class="min-w-0 flex-1">
          ${etiqueta}
          <h3 class="font-serif-title text-xl font-bold ${listo ? 'text-slate-900' : 'text-slate-500'}">${esc(t.titulo)}</h3>
          ${t.resumen ? `<p class="text-sm ${listo ? 'text-slate-600' : 'text-slate-400'} mt-1">${esc(t.resumen)}</p>` : ''}
        </div>`;
      if (!listo) {
        return `<div class="flex items-center gap-4 bg-white/60 rounded-2xl border border-dashed border-slate-300 p-4 sm:p-5" aria-disabled="true">${cuerpo}</div>`;
      }
      return `
      <a href="libros/${encodeURIComponent(libro.id)}/${esc(t.archivo)}"
         class="group flex items-center gap-4 bg-white rounded-2xl border border-amber-900/15 shadow-sm hover:shadow-lg hover:-translate-y-0.5 transition p-4 sm:p-5">
        ${cuerpo}
        <i class="fa-solid fa-chevron-right text-amber-700 group-hover:translate-x-1 transition shrink-0"></i>
      </a>`;
    }).join('');
    const listos = temas.filter((t) => t.archivo).length;

    app.innerHTML = `
      <header class="bg-gradient-to-br from-slate-900 via-slate-800 to-slate-900 text-amber-50 px-6 py-10 sm:py-14">
        <div class="max-w-3xl mx-auto">
          <a href="index.html" class="inline-flex items-center gap-2 text-sm text-amber-300 hover:text-amber-200 mb-6 transition">
            <i class="fa-solid fa-arrow-left"></i> Todos los libros
          </a>
          <h1 class="font-serif-title text-4xl sm:text-5xl font-bold text-white leading-tight mb-2">${esc(libro.titulo)}</h1>
          ${libro.subtitulo ? `<p class="text-lg text-amber-200">${esc(libro.subtitulo)}</p>` : ''}
          ${libro.descripcion ? `<p class="text-slate-300 mt-4 max-w-2xl">${esc(libro.descripcion)}</p>` : ''}
        </div>
      </header>
      <main class="max-w-3xl mx-auto px-5 sm:px-8 py-10">
        <h2 class="text-xs font-bold uppercase tracking-widest text-amber-700 mb-5">Temas · ${contar(temas.length)}${listos < temas.length ? ` · ${listos} disponibles` : ''}</h2>
        ${filas
          ? `<div class="space-y-4">${filas}</div>`
          : '<p class="text-slate-600">Aún no hay temas publicados en este libro.</p>'}
        ${libro.credito || libro.fuente ? `
        <p class="mt-10 text-xs text-slate-500 leading-relaxed border-t border-amber-900/10 pt-5">
          ${esc(libro.credito || '')}
          ${libro.fuente ? ` <a href="${esc(libro.fuente)}" target="_blank" rel="noopener noreferrer" class="inline-flex items-center gap-1 text-amber-800 underline underline-offset-2"><i class="fa-regular fa-file-pdf"></i> Libro original</a>` : ''}
        </p>` : ''}
      </main>
      ${pie}`;
  }

  if (pagina === 'libro') renderLibro();
  else renderInicio();
})();
