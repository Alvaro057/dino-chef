# Dinovalle

Juego relajante de dinosaurios para móvil y ordenador, en horizontal. Abre huevos, deja que tus dinos crezcan en el valle, véndelos y completa el Dinodex con sus 21 especies y 4 colores.

**Jugar:** https://alvaro057.github.io/dino-chef/

- Todo el juego está en `index.html` (HTML, CSS y JavaScript; los dinos se dibujan con código, sin imágenes).
- El progreso se guarda en el navegador. Si inicias sesión con Google, también en la nube (Supabase, tabla `dv_saves`), para seguir en otro dispositivo.
- Ranking semanal por monedas ganadas (tabla `dv_leaderboard`, funciones `dv_submit_score` y `dv_get_leaderboard`). Se reinicia cada lunes.
- Prueba automática: `python3 tests/smoke.py [index.html] [ruta/chrome]`.

Dino Chef, el juego anterior de este repositorio, sigue en el historial de Git (último commit: `3c4b390`).
