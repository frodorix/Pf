/* ==========================================================
   CATÁLOGO — única fuente de verdad de libros y temas.
   Para agregar un tema o un libro, edita SOLO este archivo
   (y crea el HTML del tema). Ver README.md.
   - Un tema sin "archivo" aparece como "Próximamente".
   - "pagina" es el número de página del PDF original (fuente).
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
      descripcion: 'Programa de Crecimiento de la Familia — Iglesia Cristiana de la Familia. 13 temas de fundamentos de la fe.',
      credito: 'Material de la Iglesia Cristiana de la Familia – Bolivia (3ª edición). Uso autorizado para fines de educación en iglesias cristianas, sin fines de lucro y citando la autorización de la Iglesia Cristiana de la Familia – Bolivia.',
      fuente: 'https://drive.google.com/file/d/1UeT3XS50ttUg4UWocQWvKuQt_NtG_DC2/view',
      temas: [
        { id: 'tema-01', numero: 1,  titulo: '¿Qué es la Biblia?',              clave: 'Biblia',                pagina: 6,
          resumen: 'Qué es la Biblia, su asunto principal, en qué es diferente de otros libros y quién la inspiró.',
          archivo: 'tema-01.html' },
        { id: 'tema-02', numero: 2,  titulo: '¿Puedo creer en la Biblia?',      clave: 'Biblia',                pagina: 11,
          resumen: 'La Biblia presenta pruebas evidentes de que es el mensaje de Dios.',
          archivo: 'tema-02.html' },
        { id: 'tema-03', numero: 3,  titulo: '¿Quién es Dios?',                 clave: 'Dios',                  pagina: 18,
          resumen: 'La Biblia declara que Dios existe y presenta sus atributos, sus acciones y su auto-revelación.',
          archivo: 'tema-03.html' },
        { id: 'tema-04', numero: 4,  titulo: '¿Por qué estoy aquí?',            clave: 'Creación',              pagina: 24,
          resumen: 'Dios es la Causa Primaria de todo lo que existe y tuvo un plan en la creación.',
          archivo: 'tema-04.html' },
        { id: 'tema-05', numero: 5,  titulo: '¿Cuál es el problema?',           clave: 'Hombre',                pagina: 29,
          resumen: 'La distancia entre la perfección del Edén y la vida que tenemos hoy.',
          archivo: 'tema-05.html' },
        { id: 'tema-06', numero: 6,  titulo: '¿Cuáles son las consecuencias?',  clave: 'Pecado',                pagina: 33,
          resumen: 'El pecado es tanto un acto como un estado, con una doble consecuencia.',
          archivo: 'tema-06.html' },
        { id: 'tema-07', numero: 7,  titulo: '¿Existe una solución?',           clave: 'Religión',              pagina: 38,
          resumen: 'La humanidad, creada para la comunión con Dios, sufre la crisis de su ausencia.',
          archivo: 'tema-07.html' },
        { id: 'tema-08', numero: 8,  titulo: '¿Cuál es la solución?',           clave: 'Salvación',             pagina: 42,
          resumen: 'Frente a los efectos del pecado, la solución que Dios mismo proveyó.',
          archivo: 'tema-08.html' },
        { id: 'tema-09', numero: 9,  titulo: '¿Qué quiere Dios que yo haga?',   clave: 'Decisión',              pagina: 48,
          resumen: 'Ninguna obra humana paga la salvación: todo fue provisto por Dios.',
          archivo: 'tema-09.html' },
        { id: 'tema-10', numero: 10, titulo: '¿Cómo iniciar la nueva vida?',    clave: 'Bautismo en las aguas', pagina: 56,
          resumen: 'Los primeros pasos de quien recibió a Jesús como nueva criatura.',
          archivo: 'tema-10.html' },
        { id: 'tema-11', numero: 11, titulo: '¿Cómo mantener la nueva vida?',   clave: 'Bautismo en el Espíritu Santo', pagina: 62,
          resumen: 'El Espíritu Santo habita en el creyente para dirigirlo, capacitarlo y transformarlo.',
          archivo: 'tema-11.html' },
        { id: 'tema-12', numero: 12, titulo: '¿Qué es la comunión del cuerpo?', clave: 'La cena del Señor',     pagina: 68,
          resumen: 'La comunión plena con el cuerpo y la sangre de Cristo.',
          archivo: 'tema-12.html' },
        { id: 'tema-13', numero: 13, titulo: '¿Qué es la Iglesia?',             clave: 'Iglesia',               pagina: 75,
          resumen: 'Una comunidad de personas transformadas por Jesús que se mantienen encendidas juntas.',
          archivo: 'tema-13.html' }
      ]
    },
    {
      id: 'guia-pequenas-familias',
      titulo: 'Guía para Pequeñas Familias',
      subtitulo: 'Rudimentos de la doctrina de Cristo',
      descripcion: 'Guía para conducir las reuniones de grupos pequeños en casa — Iglesia Cristiana de la Familia «La Hermosa». 10 temas en 5 bloques.',
      credito: 'Material de la Iglesia Cristiana de la Familia «La Hermosa» — “Formando a Jesús en nosotros”. Publicado con autorización.',
      fuente: 'https://docs.google.com/document/d/1tvMLbPW8nVYiyhbCpIV_2G7eE2W8pZwg/edit?usp=drivesdk&ouid=104993686308772258440&rtpof=true&sd=true',
      // Documento Word: los temas no llevan "pagina" (no coincide con el original).
      temas: [
        { id: 'tema-01', numero: 1, titulo: 'Nueva Criatura', clave: 'Bloque I · Fundamentos',
          resumen: 'Al arrepentirnos y creer en Jesús, Dios obra en nosotros un nuevo nacimiento.',
          archivo: 'tema-01.html' },
        { id: 'tema-02', numero: 2, titulo: 'Odres Nuevos', clave: 'Bloque I · Fundamentos',
          resumen: 'Renovar cada día nuestra vida en la Palabra y la unción, sin atarnos al pasado ni a la tradición.',
          archivo: 'tema-02.html' },
        { id: 'tema-03', numero: 3, titulo: 'El Arrepentimiento de Obras Muertas', clave: 'Bloque I · Fundamentos',
          resumen: 'El arrepentimiento es un cambio de mentalidad, y la salvación es un don de la gracia.',
          archivo: 'tema-03.html' },
        { id: 'tema-04', numero: 4, titulo: 'Mi Posición en Cristo', clave: 'Bloque I · Fundamentos',
          resumen: 'La nueva identidad y la autoridad que tenemos en Cristo.',
          archivo: 'tema-04.html' },
        { id: 'tema-05', numero: 5, titulo: 'Fe en Dios I', clave: 'Bloque II · La vida de fe',
          resumen: 'Qué es la fe y por qué sin ella es imposible agradar a Dios.',
          archivo: 'tema-05.html' },
        { id: 'tema-06', numero: 6, titulo: 'Fe en Dios II', clave: 'Bloque II · La vida de fe',
          resumen: 'Confesar la fe, ejercerla en la oración y aplicarla a la vida diaria y al ministerio.',
          archivo: 'tema-06.html' },
        { id: 'tema-07', numero: 7, titulo: 'La Oración Transformadora', clave: 'Bloque III · Intimidad con Dios',
          resumen: 'El encuentro íntimo y secreto con Dios que nos escudriña, limpia y transforma.',
          archivo: 'tema-07.html' },
        { id: 'tema-08', numero: 8, titulo: 'Convicción, Compromiso y Carácter', clave: 'Bloque IV · Carácter y santidad',
          resumen: 'La convicción lleva al compromiso, y el compromiso forja el carácter para perseverar.',
          archivo: 'tema-08.html' },
        { id: 'tema-09', numero: 9, titulo: 'Seis cosas en que pensar', clave: 'Bloque IV · Carácter y santidad',
          resumen: 'Las actitudes que Dios aborrece, para guardar el corazón y vivir en santidad.',
          archivo: 'tema-09.html' },
        { id: 'tema-10', numero: 10, titulo: 'Echando Fuera Demonios', clave: 'Bloque V · Autoridad y servicio',
          resumen: 'La autoridad del creyente en el nombre de Jesús, con discernimiento y consagración.',
          archivo: 'tema-10.html' }
      ]
    },
    {
      id: 'un-mensaje-a-la-conciencia',
      titulo: 'Un mensaje a la conciencia',
      subtitulo: 'Guía para Pequeñas Familias · Volumen 2',
      descripcion: 'Reflexiones pastorales para conducir las reuniones de grupos pequeños — Iglesia Cristiana de la Familia «La Hermosa». 12 temas en 3 bloques.',
      credito: 'Material de la Iglesia Cristiana de la Familia «La Hermosa» — “Formando a Jesús en nosotros”. Publicado con autorización.',
      fuente: 'https://docs.google.com/document/d/1oAqb0H6z1GjB_3pNr8MlB9Mi1IGw4BegYsJVnj7GStk/edit?usp=drivesdk',
      // Google Doc: los temas no llevan "pagina" (no coincide con el original).
      temas: [
        { id: 'tema-01', numero: 1, titulo: 'De las pruebas, al borde del abismo', clave: 'Bloque I · Pruebas y perseverancia',
          resumen: 'Las pruebas están hechas a nuestra medida y, resistidas con fe, producen paciencia.',
          archivo: 'tema-01.html' },
        { id: 'tema-02', numero: 2, titulo: 'La parábola del sembrador', clave: 'Bloque I · Pruebas y perseverancia',
          resumen: 'En qué tierra cae la Palabra en nuestra vida y cómo desarrollar raíz para dar fruto.',
          archivo: 'tema-02.html' },
        { id: 'tema-03', numero: 3, titulo: 'Sin reservas: la obediencia de Jonás', clave: 'Bloque I · Pruebas y perseverancia',
          resumen: 'De Dios no se puede huir, y la obediencia sencilla puede salvar a muchos.',
          archivo: 'tema-03.html' },
        { id: 'tema-04', numero: 4, titulo: 'La sal de la tierra', clave: 'Bloque II · Llamado, santidad y servicio',
          resumen: 'Hacer discípulos, servir sin buscar nuestra gloria y tomar la cruz cada día.',
          archivo: 'tema-04.html' },
        { id: 'tema-05', numero: 5, titulo: 'Bástate mi gracia', clave: 'Bloque II · Llamado, santidad y servicio',
          resumen: 'El aguijón en la carne y la gracia de Dios que se perfecciona en la debilidad.',
          archivo: 'tema-05.html' },
        { id: 'tema-06', numero: 6, titulo: 'Dos reyes: Saúl y David', clave: 'Bloque II · Llamado, santidad y servicio',
          resumen: 'Mismo llamado, distinto final: velar, obedecer en lo pequeño y levantarse con arrepentimiento.',
          archivo: 'tema-06.html' },
        { id: 'tema-07', numero: 7, titulo: 'Llamamiento a una vida santa', clave: 'Bloque II · Llamado, santidad y servicio',
          resumen: 'Ser santos en toda nuestra manera de vivir, conscientes del precio de nuestro rescate.',
          archivo: 'tema-07.html' },
        { id: 'tema-08', numero: 8, titulo: 'El pueblo se pierde por falta de conocimiento', clave: 'Bloque III · Vida en el Espíritu',
          resumen: 'Conocer la Palabra y correr la carrera como atletas, con la mirada en Cristo.',
          archivo: 'tema-08.html' },
        { id: 'tema-09', numero: 9, titulo: 'Conflicto espiritual: no apagues el Espíritu', clave: 'Bloque III · Vida en el Espíritu',
          resumen: 'No saltar el proceso, escuchar la Palabra y ocupar nuestro lugar en el cuerpo.',
          archivo: 'tema-09.html' },
        { id: 'tema-10', numero: 10, titulo: 'Recuperando la visión', clave: 'Bloque III · Vida en el Espíritu',
          resumen: 'Recuperar la visión cuando la comodidad o las pruebas nos enfrían.',
          archivo: 'tema-10.html' },
        { id: 'tema-11', numero: 11, titulo: 'Resistiendo al amigo fiel: déjate usar', clave: 'Bloque III · Vida en el Espíritu',
          resumen: 'Dejarnos afinar y usar por el Señor hasta dar el fruto del Espíritu.',
          archivo: 'tema-11.html' },
        { id: 'tema-12', numero: 12, titulo: 'Jesucristo basta', clave: 'Bloque III · Vida en el Espíritu',
          resumen: 'Dios usa lo poco que tenemos cuando respondemos a su llamado.',
          archivo: 'tema-12.html' }
      ]
    }
    // Siguiente libro: copia el bloque del libro, cambia id/título y crea /libros/<id>/
  ]
};
