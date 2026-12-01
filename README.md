# NekoPark

Juego relajante en pixel art para móvil y ordenador, en horizontal. Eres el dueño de un parque jurásico: incuba huevos, deja que tus dinos crezcan, gana monedas con ellos y completa el Dinodex. Neko, la guarda del parque, te enseña a jugar.

**Jugar:** https://alvaro057.github.io/dino-chef/

- Todo el juego está en `index.html` (HTML, CSS y JavaScript; los dinos se dibujan con código, sin imágenes).
- El progreso se guarda en el navegador. Si inicias sesión con Google, también en la nube (Supabase, tabla `dv_saves`), para seguir en otro dispositivo.
- Un solo parque: los biomas (Desierto, Glaciar, Volcán) son paisajes desbloqueables y sus huevos se abren por nivel.
- Copia de seguridad: exportar/importar partida desde el Menú; copia automática en el navegador.
- Equilibrio: `tests/` incluye la prueba automática; para simular la economía se abre el juego con `window.NP_SIM=1` y se usa `window.__np`.
- Ranking semanal por monedas ganadas (tabla `dv_leaderboard`, funciones `dv_submit_score` y `dv_get_leaderboard`). Se reinicia cada lunes.
- Prueba automática: `python3 tests/smoke.py [index.html] [ruta/chrome]`.

Dino Chef, el juego anterior de este repositorio, sigue en el historial de Git (último commit: `3c4b390`).
