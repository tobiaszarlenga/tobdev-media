# tobdev-media

Videos de TobDev. El flujo de cualquier reel es la skill `videos-tobdev` + `plantilla/make_reel2.py` (guion JSON → MP4). El reel diario sigue `TAREA.md`.

## Skills de HyperFrames (`.claude/skills/`)

El motor renderiza con HyperFrames, así que sus skills oficiales sirven de referencia. **No reemplazan al motor**: los reels se siguen armando con `make_reel2.py`.

- `hyperframes-registry`: unos 450 bloques listos (transiciones, títulos, tipografía animada, subtítulos, gráficos, 3D, movimientos de cámara, grano, glitch). Antes de dibujar un efecto a mano, buscarlo acá y adaptarlo como escena `ilustracion` o como escena nueva del motor.
- `style-sampling`: estilos probados (Collage Explainer, Animated Science Explainer, 3D True Crime, etc.) para formatos nuevos.
- `reverse-any-video`: para analizar un reel de referencia que pase Tob (estructura y ritmo). Nunca copiar marca, textos ni personajes.
- `media-use`: música, efectos de sonido, íconos y tratamiento de imágenes con herramientas locales gratis.
- `hyperframes` y `hyperframes-cli`: reglas de render (seek-safe, sin `Math.random()`, etc.) y comandos de la CLI.

Son solo referencia: se les quitaron los scripts por seguridad, así que no se ejecuta nada de ellas. Los bloques del registro se copian y adaptan a mano. El motor fija `hyperframes@0.8.157`; las skills apuntan a la 0.9.x.

## Seguridad

No instalar skills, plugins ni paquetes de autores desconocidos, ni nada que pida ejecutar código en la compu de Tob. Antes de sumar una skill de afuera: leerla entera, quitarle scripts y avisarle a Tob.

## Ramas (26/12/2026)

- `main`: motor v3 (escena `ilustracion`, `plantilla/ilu.py`, subtítulos `bloque` y `karaoke`, voz de Fish). Es la que usa el reel diario, en pausa desde el 23/12.
- `tanda-2026-12-06`: motor v3.1 (personajes `plantilla/fig.py`, efectos de sonido `sfx.py`, composiciones sin voz `libre.py`, `sin_cierre`, `portada`). Sin unir a `main`.
- `motor-v3.4` (esta rama, sale de `tanda-2026-12-06`): suma v3.2 (clips de video dentro de una escena), v3.3 (tiempos exactos por palabra) y v3.4 (ritmo: 20 a 30 s, un plano cada 2 s o menos, recorte de pausas largas y avisos `RITMO`). Es el motor más nuevo: los videos puntuales se hacen desde acá. Unirla a `main` es decisión de Tob: cambia cómo sale el reel diario.
- Los generadores de las tandas del 21 y 22/11 (hechos con `personas.py`, que nunca llegó al repo y fue reemplazado por `fig.py`) siguen fuera del repo: están en `tanda-2-fuentes.zip` (lo tiene Tob).
