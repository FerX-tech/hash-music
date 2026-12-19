# HASH · Música sin límites

Reproductor de música al estilo Spotify con toda la discografía de Claptone (266 canciones, 114 lanzamientos). Las canciones suenan dentro de la app con el reproductor oficial de YouTube.

**Web:** https://ferx-tech.github.io/hash-music/

## Cómo se usa

1. Abre la web y pulsa cualquier canción de Claptone.
2. La primera vez, HASH te pide una clave de la **API de datos de YouTube (v3)**. Sirve para encontrar el vídeo oficial de cada canción.
   - Créala gratis en [Google Cloud Console](https://console.cloud.google.com/apis/credentials): crea un proyecto, activa "YouTube Data API v3" y crea una "Clave de API".
   - En la clave, en *Restricciones de aplicación*, elige **Sitios web** y añade `https://ferx-tech.github.io/*`, para que nadie más pueda usarla.
3. La clave se guarda solo en tu navegador. Los vídeos encontrados se recuerdan, así que cada canción se busca una sola vez.

Si una canción encuentra un vídeo equivocado, usa el menú **··· → Elegir otro vídeo…** y pega el enlace correcto de YouTube.

## Novedades

- **Tu música:** arrastra tus MP3 a la ventana. HASH lee sus etiquetas y portadas, y los une solos a la canción de Claptone que corresponde (eligiendo la versión por su duración). Las demás aparecen como canciones nuevas. Se guardan solo en tu navegador.
- **App instalable:** en el móvil, «Añadir a pantalla de inicio» la instala como app. Tus archivos siguen sonando con la pantalla bloqueada y se controlan desde la pantalla de bloqueo. En iPhone, activa *Sonido → Priorizar segundo plano*.
- **Niveles, rachas y 17 logros:** ganas XP al escuchar y desbloqueas logros. Están en *Tu actividad*.
- **Radio HASH:** cuando se acaba la cola, sigue sonando música parecida (botón «Radio» en la cola).

YouTube no deja reproducir sus vídeos con la pantalla bloqueada sin YouTube Premium, así que eso solo funciona con tus archivos.

## Qué incluye

- Inicio, búsqueda, biblioteca, página del artista con discografía por años, álbumes y mixes automáticos.
- Listas propias, "Me gusta", cola, aleatorio y repetir.
- Reproductor a pantalla completa, atajos de teclado (pulsa `?`) y teclas multimedia del sistema.
- Tus propios archivos de audio (MP3, M4A, OGG, WAV, FLAC), que se guardan en el navegador. Con ellos funcionan el ecualizador y el visualizador.
- Tus listas, favoritos y estadísticas se guardan en el navegador (no hay cuentas en esta versión).

## Archivos

- `index.html`: toda la app.
- `img/`: portadas oficiales y foto del artista.

Datos y portadas del catálogo: API pública de Deezer. Reproducción: reproductor oficial de YouTube.
