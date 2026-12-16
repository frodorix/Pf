/* ==========================================================
   CATÁLOGO — única fuente de verdad de libros y temas.
   Para agregar un tema o un libro, edita SOLO este archivo
   (y crea el HTML del tema). Ver README.md.
   ========================================================== */
window.CATALOG = {
  sitio: {
    titulo: 'Biblioteca de Estudio',
    subtitulo: 'Libros y temas para estudiar y proyectar en grupo'
  },

  libros: [
    {
      id: 'camino',                         // nombre de la carpeta en /libros/
      titulo: 'Camino',
      subtitulo: 'Grupo de Estudio Personal',
      descripcion: 'Temas de estudio bíblico del libro Camino.',
      temas: [
        {
          id: 'tema-03',                    // debe coincidir con data-tema del HTML
          numero: 3,
          titulo: '¿Quién es Dios?',
          resumen: 'La Biblia declara que Dios existe y presenta sus atributos, sus acciones y su auto-revelación.',
          archivo: 'tema-03.html'           // archivo dentro de /libros/camino/
        }
        // Siguiente tema: copia el bloque anterior y cambia los datos.
      ]
    }
    // Siguiente libro: copia el bloque del libro, cambia id/título y crea /libros/<id>/
  ]
};
