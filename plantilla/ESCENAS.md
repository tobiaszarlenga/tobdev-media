# Guion del reel v2 (`make_reel2.py`)

El reel se arma desde `guion.json`: una lista de **beats**. Cada beat es una frase que dice la voz y la escena que se ve mientras la dice. La voz (la de `voz_archivo` o `elevenlabs`; sin ninguna de las dos el motor corta con `ERROR sin voz`: Kokoro solo suena con `"kokoro": true`, y en el reel diario nunca), los subtítulos palabra por palabra, la música, las transiciones y los tiempos salen solos del texto.

```json
{
  "etiqueta": "18 OCT",
  "fuente": "OpenAI · centro de ayuda",
  "acento": "#19C37D",
  "tema": "claro",
  "musica": "suave",
  "beats": [
    {"texto": "Escribís *una frase*, y {ChatGPT|chat yi pi ti} te arma la *presentación entera*.",
     "escena": {"tipo": "prompt", "texto": "Armame 6 diapositivas para presentarle el presupuesto a un cliente"}}
  ]
}
```

## Ilustraciones con código (v3)

Para reels de historias, mitos y curiosidades con dibujos animados (sin IA generativa, gratis):

- `plantilla/ilu.py` trae paletas (`PAL`: noche, nordico, sepia, alarma, espia, papel, retro, cielo) y piezas SVG listas: `svg()` (fondo + brillo), `phone`, `browser`, `card`, `doc`, `key`, `lock`, `waves`, `tower`, `plane`, `headset`, `person` (genérico, nunca alguien real), `check`, `cross`, `stamp`, `bubble`, `arrow`, `gear`, `battery`, `qr` (de mentira), `goboard`, `moth`, `chip`, y `beat()` / `guardar()` (chequea la sintaxis JS con node).
- En `anim` hay atajos del motor: `IL.pop`, `IL.in`, `IL.out`, `IL.fade`, `IL.draw`, `IL.shake`, `IL.float`, `IL.spin`, `IL.zoom`, `IL.pulse` (además de `F`). `cue(i)` es el tiempo de la palabra `en[i]`.
- Ejemplos completos en `guiones/gen/` (un `.py` por reel que escribe el guion con su `caption`): bluetooth, contrasenas, bug, incognito, qr, ctrlaltsupr, avion, teclas-fj.
- Reglas: todo lo importante entre y≈520 y y≈1480 y entre x≈100 y x≈980; el texto de los subtítulos ya ocupa arriba. Con fondos claros usá `tema` `claro` o `estudio`; con fondos oscuros, uno oscuro (el color de los subtítulos sale del tema).
- Se pueden mezclar con escenas del motor (`cita`, `numero`, etc.) para variar.

## Campos generales

| Campo | Qué es |
|---|---|
| `etiqueta` | Texto corto arriba a la derecha: la fecha (`18 OCT`) en noticias, serie y número en el resto (`TIP #2`, `HISTORIA #1`). `fecha` también funciona. |
| `fuente` | Medio u organización. Se muestra en el cierre. |
| `acento` | Color de acento de este reel (hex). Usá el color de marca de la empresa de la que se habla si es reconocible (Google `#4285F4`, OpenAI `#19C37D`, Anthropic `#D97757`, Microsoft `#00A4EF`, Meta `#0866FF`, Apple `#A1A1AA`, Mercado Libre `#FFE600`). Si no, alterná entre `#11BFD6`, `#F59E0B`, `#B48CFF`, `#FF6B6B`, `#22C55E`. No repitas el acento del reel anterior. |
| `tema` | **Look del reel**: `noche` (por defecto: aurora azul/violeta y piso de puntos), `claro` (papel cálido, texto oscuro, tipografía Poppins), `grilla` (plano técnico: cuadrícula, bordes rectos, línea de escaneo), `neon` (negro con brillo fuerte y franjas), `editorial` (serif Lora, reglas finas, papel oscuro), `estudio` (blanco roto con cuadrícula fina, texto azul marino, Poppins: el look de los videos de marca). **v2.6**: `alarma` (negro con tinte rojo, líneas de escaneo, franja de peligro y subtítulos en mayúsculas: seguridad, estafas, "esto pasó"), `poster` (fondo azul eléctrico plano con puntos de semitono, tarjetas con borde blanco y sombra dura, Poppins: afiche, consejos, "hacé esto"), `cine` (negro con barras de cine arriba y abajo, grano fuerte y luz cálida: deepfakes, videos, cámara). **v2.7**: `galeria` (papel cálido claro, serif Lora, dos filetes finos, sombras suaves: temas de psicología, diseño, ensayo; el look más "profesional"). **No repitas el tema de los últimos 2 reels.** El cierre y la cabecera son siempre de TobDev. |
| `musica` | Estilo de la música procedural: `tech` (por defecto), `suave` (más lenta, sin batería), `urgente` (rápida, menor), `retro` (plucks cortos), `suspenso` (pad grave sin batería; las escenas `cuenta` suman tic-tac). Distinto al del reel anterior. |
| `transiciones` | Opcional. Lista de transiciones entre escenas (`zoom`, `rise`, `wipe`, `slide`, `iris`, `flip`, `push`, `swing`, `flash` (destello blanco, corte con golpe), `whip` (barrido rápido con desenfoque), `corte`, `continuo` (sin transición ni deriva de cámara: para que dos escenas iguales seguidas se vean como una sola toma, ver `cuenta`)) o un solo nombre para todas. Si no la ponés, el motor baraja el catálogo con la semilla del reel (nunca dos iguales seguidas). |
| `semilla` | Opcional. Entero que fija transiciones, deriva de cámara y variación de la música. Por defecto sale del texto del guion. |
| `estilo` | Opcional. `marca`: look de video de marca (como Tricode o Motion Theory): sin cabecera, subtítulos que entran con desenfoque y no se apagan, y la palabra clave sobre un bloque lleno del color de acento. Ver "Estilo marca" abajo. |
| `fondo` | Opcional. `liso`: saca las líneas y manchas del fondo (queda el color plano del tema; ideal con `claro` para el suspenso). |
| `pausa_inicial` | Opcional. Segundos mudos antes de que arranque la voz (la primera escena ya se ve). Sirve para el suspenso o para que un "llevás cinco segundos mirando…" sea verdad. |
| `voz` | `em_alex` (por defecto, masculina) o `ef_dora` (femenina). Solo para Kokoro. |
| `kokoro` | Opcional, `true` para permitir que se escuche Kokoro (borradores que pida Tob). Sin esto, un guion sin `voz_archivo` ni `elevenlabs` da `ERROR sin voz`. Nunca en el reel diario. |
| `acento_voz` | `rio` (por defecto: "y" y "ll" como "sh") o `latam` (neutro). |
| `velocidad` | 1.1 por defecto. Entre 1.0 y 1.2. |
| `elevenlabs` | Opcional. `{"voice_id": "...", "model_id": "eleven_v4", "stability": 0.5}`: la voz se genera con la API de ElevenLabs y los subtítulos usan los tiempos por carácter que devuelve. Necesita acceso a `api.elevenlabs.io` (secreto de red del entorno o `ELEVENLABS_API_KEY`). Si falla, corta con `ERROR` (solo cae a Kokoro con `"kokoro": true`). El audio queda en caché (`~/.cache/reel-voz`) por texto + voz. |
| `fish` | Opcional (**v3**). `{"voice_id": "...", "modelo": "s2.1-pro-free", "velocidad": 1.05}`: la voz se genera con la API de Fish Audio. `voice_id` es el id de la voz en fish.audio (el que aparece en la URL de la voz, `/app/m/<id>`). `s2.1-pro-free` es gratis bajo uso justo (anunciado hasta fines de noviembre de 2026); `s2.1-pro` cuesta US$ 15 por millón de bytes. Necesita `FISH_API_KEY` y acceso a `api.fish.audio`. Fish no da tiempos por palabra: se alinea contra Kokoro como `voz_archivo`. Si falla, usa Kokoro y avisa. El audio queda en caché (`~/.cache/reel-voz/fish-*.mp3`). Voz elegida por Tob (14/11): "argentino" de glowscontacto, `f2a8c8e905d242859e8a3de2db575bef`. Nunca voces que imiten a famosos o personajes. |
| `subtitulos` | Opcional (**v3**). Estilo de los subtítulos: `clasico` (por defecto: hasta 6 palabras, palabra por palabra, recuadro en la clave), `bloque` (1 a 3 palabras grandes en mayúsculas que entran juntas con un golpe; la clave en el color de acento) o `karaoke` (la frase aparece apagada y una pastilla del color de acento salta a la palabra que suena). Con `"estilo": "marca"` se ignora. **No repitas el estilo del reel anterior.** |
| `voz_archivo` | Opcional. Ruta (relativa al guion) a una voz grabada aparte, por ejemplo de ElevenLabs. También acepta **una lista** de archivos (mp3, wav o el audio de un mp4) que se pegan en orden con 0,3 s entre medio: así el gancho lo dice el clip del avatar con su propio audio y el resto sale de otra toma (`["/tmp/avatar.mp4", "/tmp/voz-resto.mp3"]`). Se usa ese audio tal cual y los subtítulos y escenas se acomodan a sus tiempos (alineación automática contra una referencia Kokoro). El audio tiene que decir exactamente el texto del guion, con la pronunciación de `{Texto\|pronunciación}`. Necesita `librosa` (`pip install --break-system-packages librosa`). |

## Marcado dentro de `texto`

- `*palabras*` → palabras clave: recuadro de selección en el color de acento. **Máximo 1 o 2 por beat**; si todo está destacado, nada lo está.
- `{Texto|pronunciación}` → se ve "Texto" y la voz dice "pronunciación". Obligatorio para siglas, marcas y palabras en inglés:
  `{ChatGPT|chat yi pi ti}`, `{OpenAI|open ei ai}`, `{IA|inteligencia artificial}` (**nunca** `i a`: la voz de ElevenLabs lo junta y suena "i"), `{PDF|pe de efe}`, `{Google|gugol}`, `{Microsoft|maicrosoft}`, `{Gemini|yémini}`, `{Claude|Claude}` y `{Claude Code|Claude Code}` (**en inglés, tal cual**: con ElevenLabs las grafías tipo "clod coud" suenan "cloud cud"; pedido de Tob 26/10), `{WhatsApp|guasap}`, `{iPhone|ai fon}`, `{app|ap}`, atajos con letra en castellano: `{Ctrl+G|control ge}` (pedido de Tob 26/10), `{@tobdev.ia|tob dev}` (en pantalla se ve el usuario completo). Los números escribilos en palabras dentro de la pronunciación si son largos: `{2.000 millones|dos mil millones}`.
- La puntuación manda las pausas: coma = pausa corta, punto = pausa larga. Frases cortas.

## Reglas del guion

1. **20 a 30 segundos en total, 60 a 85 palabras, y un plano nuevo cada 2 segundos o menos** (v3.4, pedido de Tob del 26/12/2026: videos rápidos y sin pausas de más; antes eran 40 a 55 s). Son 10 a 15 beats de una frase corta cada uno (9 palabras como máximo), o menos beats con cambios de plano adentro. Ningún plano dura más de 3 s. Ver "Ritmo" más abajo.
2. **Beat 1 = gancho**: el resultado o la acción concreta, nunca "Hoy les traigo una noticia". Ej.: "Escribís una frase, y ChatGPT te arma la presentación entera."
3. Orden sugerido: gancho → qué es (con la empresa) → cómo funciona (2–3 beats) → límite o dato real (planes, precio, países) → `frase` "¿Y para tu negocio?" → usos concretos → advertencia honesta si corresponde → `cierre`.
4. **Variedad (lo que más se nota)**: cada beat cambia de escena, nunca dos beats seguidos usan el mismo `tipo`, **al menos 5 tipos distintos** por reel y **al menos 2 tipos que no hayan aparecido en los últimos 3 reels** (mirá `escenas` en `historial.json`; `--revisar` te dice cuáles están libres). No arranques con el mismo tipo que el reel anterior, cambiá `tema`, `musica` y `acento` respecto del anterior. Si una idea pide una escena que no existe, se crea (ver `TAREA.md` / la skill).
5. Cada escena tiene que ser la **imagen literal** de lo que dice la frase (si dice "en minutos", `reloj`; si dice "le escribís", `prompt` o `celular`; si da una cifra, `numero` o `anillo`; si muestra algo real, `imagen`).
6. Datos de la noticia: solo los que están en la fuente. Datos dentro de los mockups (nombres, montos, empresas): **inventados y verosímiles** ("Constructora Demo", "Sofi"). Las empresas reales de la noticia van con **su logo** (`marcas`, o `logo` en `titular`, `impacto`, `chips` y `comparacion`): uso editorial para identificarlas, nunca como si patrocinaran el video. Las empresas inventadas de los mockups, sin logo.
7. Ver `CONTENIDO.md` para ganchos y llamados a la acción por pilar.
8. Voz TobDev: rioplatense con voseo, directo, sin hype (nada de "revolucionario", "increíble", "cambia todo"). Sin emojis.
9. El último beat siempre es `cierre`, con "Seguí a {@tobdev.ia|tob dev}" y el remate del pilar (por ejemplo, "para más tips de {Claude|clod}").

## Ritmo (v3.4, 26/12/2026)

Regla de Tob: los videos van rápido, sin momentos quietos ni pausas de más. Sale de medir los reels: en "Llegué tarde 01" (24/12, 85% de salida en 3 s) uno de cada cuatro segundos de la voz era silencio y cada plano duraba 4,6 s; el reel del USB (25/12, el más visto de la cuenta) cambia de plano cada 3,4 s y todavía es lento contra las referencias (Zack D. Films: un plano cada 1,2 s; "Talento vs Disciplina": cada 1,7 s).

- **Duración**: 20 a 30 s. Un video que tiene que ser más largo (demo para un cliente, video de marca) lo declara: `"duracion": [30, 50]`.
- **Planos**: uno nuevo cada 2 s o menos; ninguno de más de 3 s. Un beat = una frase de hasta 9 palabras = un plano. Si una escena cambia de plano adentro (la cámara salta, entra otro clip), se declara `"cortes": n` y cuenta como n + 1 planos. Mover la cámara despacio sobre la misma imagen no es un plano nuevo.
- **Voz**: 2,8 palabras por segundo o más. El motor ya no estira las pausas: cada pausa entre frases queda entre `pausa_frases` (mínimo, 0,14 s por defecto; antes 0,42) y `pausa_max` (máximo, 0,30 s por defecto), y cualquier silencio más largo se recorta solo, sin regenerar la voz. Para una pausa de suspenso a propósito, subí `pausa_max` en ese guion; `"pausa_max": 0` no recorta nada. No uses etiquetas de pausa en el texto de la voz.
- **Arranque**: la imagen del gancho está en el cuadro 0 y ya se mueve; la voz empieza antes de 0,3 s. Sin logo ni título de entrada.
- **Final**: en reels de curiosidades e historias, `"sin_cierre": true`: el remate es la última frase y el último cuadro vuelve al primero (loop). La placa `cierre` queda para el reel diario, las promos y los videos de marca.
- **Control**: el motor avisa antes de la voz (`AVISO ritmo: el beat N tiene X palabras…`, `el guion tiene X palabras…`) y después de armar imprime `RITMO <planos> planos en <D> s (uno cada <x> s) · voz <y> palabras/s · silencio más largo <z> s`, con un `AVISO ritmo` por cada cosa fuera de medida. Se corrigen todos antes de renderizar. Lo que sale de la voz ya generada se arregla sin regenerarla: partir un beat en dos por una coma (mismas palabras) o sumar un plano adentro. `"ritmo": false` apaga estos avisos (solo para videos que no son reels).

## Clips de video y tiempos exactos por palabra (v3.2 y v3.3)

- **Clip dentro de una escena `ilustracion`** (v3.2): `"video": {"archivo": "clips/plano.mp4", "desde": 0.3, "hasta": 3.9, "velocidad": 1}` pone ese tramo del clip a pantalla completa, debajo del SVG de la escena. Sirve para planos generados aparte (Gemini, Kling) con los textos y dibujos del motor encima. `archivo` es relativo al guion; `hasta` y `velocidad` son opcionales. El motor recorta el tramo, lo lleva a 1080x1920 y lo hace durar lo que dura la escena: si el tramo es más corto lo pasa más lento (hasta 0,6x) y al final congela el último cuadro. El segundo 0 del tramo coincide con el arranque de la escena. El clip queda en `#<id>-vw`: desde la escena se le puede animar `scale` o `x` para acercar o sacudir.
- **Tiempos exactos por palabra** (v3.3): `"voz_palabras": "/ruta/voz-palabras.json"` (ruta absoluta, o relativa a la carpeta desde donde se corre el motor) con la lista de palabras y tiempos que devuelve el conector de ElevenLabs (`media[0].words` de `creative_get_flow_run_status`: `[{"text", "start", "end"}, …]`). Los subtítulos y los `cue()` caen exactamente donde suena cada palabra. Si la cantidad de palabras no coincide con la del guion, el motor avisa y sigue con el alineado de siempre.

## Zona segura (v2.9)

En celulares más altos que 9:16 (la mayoría de los iPhone y Android actuales), Instagram **agranda el Reel para llenar la pantalla y corta los costados** (en un iPhone de Tob se midieron ~44 px por lado; Meta pide dejar libre el 6%, ~65 px). En el feed se ve entero, por eso parece que "está bien".

- El motor ya lo resuelve solo: subtítulos y cabecera con 100 px de margen y todas las escenas achicadas al 86% hacia el centro (salvo `presentador`, `logo` y `muro`, que son a pantalla completa a propósito). Con la deriva de cámara, el texto queda a 100 px o más del borde.
- Al crear una escena nueva: diseñala sobre el escenario de siempre (1080x1010) con 40 px de margen como mínimo; el achique la lleva a la zona segura.
- Abajo a la derecha (x > 930, y > 1180) van los botones de Instagram y en los últimos ~280 px el caption: nada de texto ahí.
- `--revisar` imprime hojas `zona-segura-N.jpg` con el recorte dibujado: **rojo** = lo que Instagram puede cortar, **naranja** = botones y caption, **líneas amarillas** = margen de 100 px. Ningún texto puede tocar lo rojo ni lo naranja.

## Escenas (`escena.tipo`)

`en` = palabra del texto del beat en la que aparece ese elemento (sincroniza la animación con la voz). Si no la ponés, se reparte parejo. Ninguna escena arranca vacía: el marco (ventana, tarjeta, teléfono) se ve desde el primer cuadro y las listas aparecen apagadas y se encienden cuando la voz las nombra; los números cuentan desde que empieza la escena y aterrizan cuando se dicen.

| tipo | Para qué | Parámetros |
|---|---|---|
| `terminal` | Comandos en una terminal (Claude Code, scripts) | `titulo` (barra de la ventana, ej. "claude — ~/mi-tienda"), `lineas` [{`tipo`: "cmd" (se tipea) / "out" (respuesta) / "ok" (resultado con tilde), `texto`, `en`}] (1–6) |
| `codigo` | Un archivo con código o configuración (CLAUDE.md, un script, un JSON) | `archivo` (nombre de la pestaña), `lineas` [{`texto`, `en`, `marcar` (true resalta esa línea)}] (2–9), `marcar` (índice de una línea). Colorea solo: comentarios, strings, números, palabras clave |
| `linea_tiempo` | Historia: hitos con año | `hitos` [{`anio`, `texto` (admite `*destacado*`), `en`}] (2–4) |
| `pasos` | Un procedimiento en orden (1, 2, 3) | `pasos` [{`titulo` (admite `*destacado*`), `sub`, `en`}] (2–4) |
| `prompt` | Alguien le escribe a una IA | `texto` (lo que se tipea, ≤90 car.), `etiqueta` (def. "Tu mensaje"), `estado` (def. "Generando…") |
| `capas` | Varias pantallas/diapositivas/documentos apilados en 3D | `items` (3–5 títulos cortos), `en` (cuándo se ilumina la de arriba) |
| `flujo` | Entradas que se convierten en un resultado | `entradas` [{`texto`, `icono`, `en`}] (1–3), `salida`, `en` |
| `cursores` | Trabajo en equipo / edición en vivo / IA que corrige | `personas` (2 nombres), `comentario` (con @mención), `en_comentario`, `antes`, `despues` (título que cambia), `en_cambio`, `aplicado` |
| `chips` estilo `archivo` | Formatos, archivos, exportaciones | `estilo:"archivo"`, `items` [{`texto`, `sub` (extensión), `en`}] (2–4) |
| `chips` estilo `etiqueta` | Planes, países, integraciones, requisitos | `estilo:"etiqueta"`, `items` [{`texto`, `icono`, `en`}], `barra` opcional {`texto`, `valor` 0–1, `en`} |
| `impacto` | **Tipografía cinética**: las palabras del beat entran gigantes y en mayúsculas, golpe por golpe, con las `*claves*` sobre un bloque del color de acento y temblor de cámara. Ideal para el gancho o un remate corto. Oculta los subtítulos | `logo` (marca arriba del texto, opcional), `por_linea` (palabras por renglón, def. 2) |
| `marcas` | **Logos de las empresas** de la noticia: 1 (presentación grande), 2 (enfrentados con `VS`, `→`, `+` o `×`) o 3–4 (grilla) | `logos` [{`marca` (clave de `plantilla/logos/marcas.json`, ej. `walmart`, `amazon`, `openai`, `claude`, `gemini`, `meta`, `microsoft`, `mcp`), `texto` (nombre que se muestra), `estado` (pastilla abajo, ej. "Los bloquea"), `ok` (true verde / false rojo), `en`}], `union` (`vs`, `flecha`, `y`, `x`), `titulo` |
| `frase` | Frase fuerte en grande (oculta los subtítulos) | — usa el texto del beat. Ideal para "¿Y para tu negocio?" o el remate. ≤8 palabras |
| `cita` | Una frase textual de alguien (historia, declaraciones) | `texto` (la cita, ≤160 car.; si no lo ponés usa el texto del beat palabra por palabra), `autor`, `cargo` ("UCLA · 1969"), `en` (cuándo empieza a escribirse), `en_autor` |
| `titular` | Una noticia como tapa de diario | `titulo` (≤70 car., admite `*destacado*`), `bajada`, `medio` (fuente), `fecha`, `etiqueta` (def. "ÚLTIMO"), `en` (cuándo se subraya) |
| `lista` | Usos o beneficios | `items` [{`texto`, `en`}] (2–4), `titulo` opcional |
| `tabla` | Comparar planes, precios o características en filas | `titulo`, `columnas` (2–3 encabezados), `filas` [[...]] (2–5), `marcar` (índice de la fila que se resalta), `en` |
| `planes` | 2 o 3 planes o precios lado a lado | `planes` [{`nombre`, `precio`, `detalle`, `destacado` (true levanta la tarjeta), `tag` (def. "Recomendado"), `en`}] (2–3) |
| `reloj` | Tiempo ahorrado, plazos, velocidad | `antes`, `despues`, `en` |
| `calendario` | Fechas, frecuencia, plazos ("todos los lunes", "desde el 1 de noviembre") | `mes`, `anio`, `inicio` (día de la semana del 1: 0 lunes … 6 domingo), `cantidad` (días del mes), `marcas` [{`dia`, `texto` (corto), `en`}] (1–4) |
| `alerta` | Advertencia, riesgo, "revisá antes" | `titulo`, `filas` [[etiqueta, valor]] (2–5), `marcar` (índice de la fila que se resalta), `en` |
| `numero` | Una cifra o un año | `valor` (número), `prefijo`, `sufijo`, `decimales`, `desde`, `separador` (`false` para años: 1969 y no 1.969), `etiqueta` (admite `*destacado*`), `en` |
| `anillo` | Un porcentaje o una proporción | `valor` (0–100), `sufijo` (def. "%"), `etiqueta` (admite `*destacado*`), `en`, `desde`, `decimales` |
| `navegador` | Algo que pasa en una web o un agente que navega | `url` (inventada), `pestanas` (1–3), `titulo`, `en` (clic) |
| `celular` | Chat, WhatsApp, atención al cliente, app | `app`, `icono`, `estado` (debajo del nombre, def. "en línea"), `mensajes` [{`de`:"yo"/"ia", `texto` (admite saltos de línea `\n` y `*negrita*` como WhatsApp), `hora`, `en`}] (1–4). Un mensaje con `audio` (ej. `"0:14"`) en vez de `texto` se ve como **nota de voz**. `estilo: "whatsapp"`: cabecera verde, fondo beige y burbujas de WhatsApp (ideal para mostrar un pedido que llegó) |
| `llamada` | **Llamada entrante** a pantalla completa: teléfono sonando con ondas, avatar, nombre y número, botones de cortar/atender. Para estafas, llamadas de IA, atención telefónica | `nombre` (def. "Mamá"), `sub` (def. "Llamada entrante"; ej. "Llamada de WhatsApp"), `logo` (app arriba, ej. `whatsapp`), `numero`, `estado` (sello que cae sobre la llamada con golpe, ej. "VOZ CLONADA"), `en` (cuándo cae el sello) |
| `grafico` | Crecimiento, comparación de cifras | `titulo`, `barras` [{`label`, `valor`, `texto`}] (3–5), `marcar` (índice destacado, def. el último), `en` |
| `comparacion` | Antes vs. ahora, o dos opciones | `antes` {`titulo`, `items`, `en`, `icono`}, `despues` {`titulo`, `items`, `en`, `icono`} (la de arriba se ve apagada y la de abajo resaltada) |
| `particulas` | Muchas personas, usuarios o empresas | `valor`, `sufijo`, `etiqueta`, `en` |
| `imagen` | **Una foto o ilustración real** con movimiento lento de cámara (historia, productos, lugares, personas públicas) | `archivo` (ruta relativa al guion) **o** `url` (https; el motor la baja), `credito` (obligatorio salvo imagen propia o generada: "Foto: NASA · dominio público"), `titulo` (texto sobre la foto, admite `*destacado*`), `en`, `encuadre`: `cover` (def., llena la escena) o `tarjeta` (foto impresa inclinada con pie), `movimiento`: `acercar` / `alejar` / `derecha` / `izquierda` (def. por semilla) |
| `presentador` | **Tob hablando a cámara** (avatar con sincronización labial) a pantalla completa, con subtítulos abajo y su nombre. Pensado para el beat 1 (gancho) | `video` (mp4 9:16 del avatar), `nombre`, `cargo`, `marca` (pastilla arriba a la derecha, def. "EN VIVO"; `false` la saca), `video_desde` (segundo de `voz_archivo` donde empieza el audio del clip; def. 0). Necesita `voz_archivo` con el clip primero (ver abajo) |
| `sitio` | **Captura real de una página o sistema** en un navegador y/o un celular, con scroll, toques y pastillas (videos de marca: trabajos de Tob, ver `portfolio/sitios.json`) | `escritorio` y/o `celular`: una ruta (relativa al guion) o una lista de pasos [{`img`, `en` (cuándo aparece), `scroll` (0–1 de la página que recorre; por defecto 0,35 si la captura es una página completa), `toque` ([x, y] de 0 a 1: un dedo toca ahí antes del paso siguiente)}], `layout` (`duo` navegador + celular, `escritorio`, `celular`; sale solo), `url` (barra del navegador), `nombre`, `rubro`, `chips` [{`texto`, `en`}] (hasta 3 pastillas con punto verde) |
| `carrusel` | Muchos trabajos seguidos, uno por palabra ("panaderías, hamburgueserías, ortopedias…") | `items` [{`img`, `nombre`, `rubro`, `url`, `en`}] (hasta 10), `marco` (`navegador` o `celular`). Cada uno entra con barrido y su nombre abajo con contador `03 / 07` |
| `muro` | **"Literalmente, cualquiera"**: pared 3D de capturas que se mueve, con el texto del beat gigante encima y la clave sobre bloque de acento. Oculta los subtítulos | `imagenes` (6–12 rutas) |
| `notificaciones` | Pedidos, pagos, turnos o mensajes que llegan solos ("del sistema me ocupo yo") | `items` [{`logo` (clave de logos) o `icono`, `app`, `titulo`, `texto`, `hora` (def. "ahora"), `en`}] (hasta 5) |
| `caos` | El problema: una persona con el día desbordado y apps con globitos rojos alrededor, notificaciones que se apilan y la tarjeta que tiembla | `foto` (ruta o url, con `credito`), `apps` [{`logo` o `icono` + `color`, `n` (globito), `en`}] (hasta 6), `notis` [{`texto`, `valor`, `tono` (`rojo`, `amarillo`, `verde`, `neutro`), `en`}] (hasta 8) |
| `planilla` | La planilla rota: hoja de cálculo con celdas marcadas y un error que salta | `archivo` (nombre del archivo, ej. `pedidos_FINAL_v7_ahora_si.xlsx`), `formula`, `error` {`titulo`, `texto`, `en`} |
| `logo` | Aparición de la marca TobDev a pantalla completa (círculo que se abre) | `fondo` (`degrade`, `navy`, `oscuro`), `sub`, `lema` (ej. `PÁGINAS · SISTEMAS · IA`). Oculta los subtítulos |
| `cuenta` | **Suspenso** (como el reel de la bala de Motion Theory): un cursor se acerca muy lento a un botón y un contador baja; abajo de 30 se pone rojo. Varias escenas `cuenta` seguidas con transición `continuo` se ven como una sola toma | `boton`, `etiqueta` (def. `FRAMES PARA EL CLIC`), `desde`, `hasta` (el contador), `progreso` [inicio, fin] (0–1 del recorrido del cursor en este beat; el siguiente arranca donde terminó este), `modo: "plano"` (todo pasa a wireframe con cuadrícula: "un cursor que ni siquiera existe"), `nota` (anotación del wireframe), `clic: true` + `en` (hace clic: onda, chispas, destello y el contador a 000) y `confirmado` (texto que reemplaza al del botón después del clic) |
| `ilustracion` | **v3.** Escena dibujada a medida: SVG o HTML propio a pantalla completa + animación GSAP propia. Sirve para el estilo "explicación ilustrada" (un mundo dibujado que se mueve, como los reels de mitos) y para cualquier escena que no exista. Gratis: no usa IA generativa. | `html` (obligatorio; `{id}` se reemplaza por el id de la escena, para ids únicos: `id="{id}-tel"`), `anim` (cuerpo de una función JS con `c` (`c.t0`, `c.t1`), `p`, `id` (`"#s3"`) y `cue(i)` (tiempo de la palabra `en[i]`); usar solo `F(sel, desde, hasta, t)`, sin `Math.random()`), `en` (palabras que disparan cosas), `css` opcional, `pantalla` (`completa` por defecto o `centro`). Ejemplo completo: `guiones/prueba-mitos-apps.json`. Nada de texto importante fuera de la zona segura ni debajo de y≈1480. |
| `cierre` | Marca TobDev + CTA + fuente | `sub`, `cta`, `lema` (línea en mayúsculas espaciadas debajo de la marca) opcionales |
| `glitch` | **Tipografía con glitch** (v2.6): las palabras del beat entran gigantes, en mayúsculas y alineadas a la izquierda, con separación de canales rojo/azul, cortes en franjas y una rasgadura que baja por la pantalla; las `*claves*` en el color de acento con barra. Para ganchos de miedo, seguridad, "esto pasó". Oculta los subtítulos | `por_linea` (def. 2), `etiqueta` (rótulo mono arriba, ej. `REGISTRO · 16:53`) |
| `bandeja` | **Bandeja de correo** (v2.6): los mails llegan uno por uno; el marcado recibe un barrido de escaneo, se resalta y cae un sello | `app` (título de la ventana), `items` [{`de`, `asunto`, `texto`, `hora`, `en`}] (2–5), `marcar` (índice del mail que "lee" el agente), `sello` (texto del sello, ej. `LEÍDO`), `en` (cuándo escanea) |
| `carta` | **Un correo que alguien redacta** (v2.6): Para/Asunto, el cuerpo se tipea y los tramos entre `[[ ]]` se tapan con una barra (censura) apenas se escriben; al final se aprieta Enviar y aparece el estado | `remitente` (rótulo arriba a la derecha), `para`, `asunto`, `texto` (≤260 car., `[[tapado]]`), `firma`, `boton` (def. "Enviar"), `estado` (def. "Enviado") |
| `ranking` | **Barras horizontales con logo** (v2.6): comparar modelos, empresas o países; cada fila entra, la barra crece y el número cuenta | `titulo`, `filas` [{`logo` (clave de logos) o inicial, `texto`, `valor`, `en`}] (2–6), `marcar` (fila en acento, def. 0), `sufijo` (def. "%"), `decimales`, `escala` (`"100"` = barras sobre 100; si no, sobre el máximo), `nota` (línea mono al pie) |
| `triturar` | **Un documento que se traga el modelo** (v2.6): la hoja flota con sus líneas, se hunde en un núcleo brillante y se deshace en partículas (lienzo), con un contador opcional | `archivo`, `lineas` (2–5 textos de la hoja, ficticios), `en` (cuándo se lo traga), `destino` (rótulo del núcleo), `contador` (número que cuenta, opcional), `unidad` (def. "fragmentos") |
| `interruptor` | **Un ajuste con interruptor gigante** (v2.6): ruta, título y descripción del ajuste; un dedo lo toca y pasa de activado a desactivado (o al revés), con confirmación | `ruta` (ej. `Ajustes › Controles de datos`), `titulo`, `sub`, `desde` (`on` def. / `off`), `en` (cuándo lo toca), `texto_on` / `texto_off` (def. ACTIVADO / DESACTIVADO), `nota` (def. "Guardado") |
| `censura` | **Datos que se tapan** (v2.6): líneas de una planilla o chat; los tramos entre `[[ ]]` reciben una barra negra (o de acento) con golpe, y cae un sello | `titulo`, `archivo`, `lineas` [{`texto` con `[[tapado]]`, `en`}] (2–6), `sello`, `en` (cuándo cae el sello) |
| `visor` | **Visor de cámara que analiza un video** (v2.6): silueta genérica con malla facial, REC parpadeando, código de tiempo, línea de escaneo, recuadros y etiquetas que aparecen donde se indica, y un sello final. Sin fotos de personas reales | `etiquetas` [{`texto`, `x`, `y` (0–1 dentro del visor), `en`, `ok` (true verde)}] (1–5), `sello` (ej. `GENERADO CON IA`), `en` (cuándo cae), `rec` (def. "REC") |
| `onda` | **Forma de onda de un audio** (v2.6): barras que laten, cabezal que recorre, un tramo resaltado en acento y chips con el veredicto; sello opcional | `titulo`, `duracion` (ej. `0:14`), `marcar` [inicio, fin] (0–1 del tramo resaltado), `etiquetas` [{`texto`, `en`, `ok`}] (1–4), `sello`, `en` |
| `retrato` | **Foto a pantalla completa con dos medidores** (v2.7): la imagen hace un lento acercamiento; abajo, "parecido humano" sube y "afinidad" sube y después se desploma al color de acento (el valle). Para ilustraciones generadas de rostros ficticios, productos, objetos | `archivo` o `url`, `credito`, `parecido` {`texto`, `valor`, `en`}, `afinidad` {`texto`, `desde` (valor antes de caer), `valor` (final), `en` (cuándo cae)} |
| `curva` | **La curva del valle inquietante dibujándose** (v2.7): ejes, la curva se traza con un punto que la recorre, etiquetas que aparecen en su posición, el valle se sombrea y se rotula, y una segunda curva punteada ("con movimiento") opcional | `puntos` [{`texto`, `pos` (0–1 a lo largo de la curva), `en`}] (2–6), `ejes` {`x`, `y`}, `valle` (rótulo), `en` (cuándo se marca el valle), `movimiento` (texto de la curva punteada), `en_movimiento` |
| `espectro` | **Tres imágenes en fila con un deslizador** (v2.7): el botón recorre el riel, cada imagen se enciende cuando le toca y un medidor grande cambia de valor (si baja de 35 se pone en acento y tiembla) | `items` [{`archivo` o `url`, `texto`, `afinidad` (0–100), `en`}] (3), `medidor` (rótulo del medidor) |
| `diff` | **Dos columnas "vos / casi vos"** (v2.7): el mismo texto escrito por vos y por la IA; las palabras que cambian se marcan solas en la segunda columna (difflib) | `titulo_a`, `titulo_b`, `lineas` [{`a`, `b`, `en`}] (2–4) |
| `cerebro` | **Dos cabezas de perfil con su red de conexiones** (v2.7): en la primera se encienden todas las conexiones, en la segunda solo una parte; abajo un número grande opcional y una etiqueta | `a` {`titulo`}, `b` {`titulo`}, `densidad` [a, b] (fracción de conexiones que se encienden), `en` (cuándo se enciende la segunda), `valor` + `sufijo` + `en_valor` (número grande, opcional), `etiqueta` (admite `*destacado*`), `semilla` |
| `balanza` | **Una balanza que se inclina** (v2.7): dos platos con texto; al cue la barra gira y aparecen las flechas (lo que sube y lo que baja) | `a` {`texto`, `flecha`}, `b` {`texto`, `flecha`}, `en`, `angulo` (def. -11), `nota` (línea mono al pie) |
| `firma` | **Un documento que se firma a mano** (v2.7): hoja con título, líneas de texto, renglones vacíos y una firma que se dibuja (trazo SVG) con el nombre debajo | `titulo`, `lineas` (1–3), `etiqueta` (def. "Revisado por"), `nombre` (def. "vos"), `en` (cuándo firma) |
| `boceto` | **Wireframe de una página en un celular** (v2.8): el marco del teléfono aparece y los bloques (barra, títulos, botón, imagen, filas) se dibujan uno por uno; al cue salta una etiqueta de precio al costado. Para "mirá tu página antes de pagarla" o cualquier "así quedaría" | `etiqueta` (def. `$0`), `boton` (texto del botón, def. "Ver más"), `en` (cuándo salta la etiqueta) |

Logos disponibles (80, en `plantilla/logos/marcas.json`, se suman más según `plantilla/logos/LEEME.md`): IA (`openai`/`chatgpt`, `claude`, `anthropic`, `gemini`, `google`, `meta`, `microsoft`, `copilot`, `mcp`, `deepseek`, `mistral`, `perplexity`, `grok`, `nvidia`, `huggingface`, `cursor`, `elevenlabs`…), comercio (`walmart`, `amazon`, `mercadopago`, `shopify`, `stripe`, `paypal`) y apps (`whatsapp`, `instagram`, `youtube`, `tiktok`, `x`, `linkedin`, `gmail`, `notion`…). `titular`, `impacto`, `chips` (`items[].logo`) y `comparacion` (`antes.logo`, `despues.logo`) también aceptan `logo`.

Iconos disponibles (también para `caos` y `notificaciones`): `archivo`, `chat`, `lista`, `check`, `alerta`, `candado`, `rayo`, `usuario`, `enviar`, `flecha`, `bajar`, `lupa`, `chip`, `globo`, `escudo`, `grafico`, `reloj`, `estrella`, `codigo`, `dinero`, `telefono`, `play`.

### Estilo marca (videos de TobDev con trabajos reales)

Para mostrar lo que hace TobDev con proyectos reales (pilar `marca` de `CONTENIDO.md`). `"estilo": "marca"`, tema `estudio`, `claro` con `"fondo": "liso"` o `noche`. Las capturas salen de `portfolio/sitios.json` (rutas relativas al guion: `../portfolio/...`); lo que se afirma de cada proyecto, solo de su `descripcion`. Tres formatos probados, con su guion de referencia (no se copian: cambiá gancho, sitios, tema, música y orden):

- **Problema → marca → trabajos** (`guiones/marca-sistemas.json`, como Tricode): `caos` → `planilla` → `logo` → `sitio` duo (un sistema) → `sitio` duo (otro) → `impacto` → `carrusel` → `muro` → `sitio` celular → `notificaciones` → `cierre`.
- **Suspenso** (`guiones/marca-clic.json`, como Motion Theory): `pausa_inicial` 1,5 y `musica` `suspenso`; 4 `cuenta` seguidas con `continuo` (la 3.ª en `modo: "plano"`) → `sitio` celular con `toque` en el botón real → `sitio` celular con varios sitios y toques → `notificaciones` → `cuenta` con `clic` → `cierre`. Si la voz dice cuántos segundos llevás mirando, tiene que ser cierto (ajustá `pausa_inicial`).
- **Caso real** (`guiones/marca-pedido.json`): `celular` `estilo: "whatsapp"` con lo que llega al negocio → `sitio` celular con los pasos reales y toques (`portfolio/flujos/`) → `comparacion` → otro proyecto en `sitio` duo → `cierre`.

Cierre con palabra clave para escribir (`"cta": "Escribime “SISTEMA”"`), `lema` y `sub`. Nada de prometer trabajo gratis en la voz ni en el caption.

### Avatar de Tob (`presentador`)

1. Conector de ElevenLabs (`elevenlabs_personalizado`): `creative_create_flow`, después `creative_add_flow_asset_node` con la selfie de Tob (asset `eK9ZCRnHQXw5gyFeUr7h`, en el auto, 9:16; hay otras fotos suyas en el workspace).
2. `creative_generate_speech` con el texto hablado **solo del beat 1** (primera línea de `--texto-voz`), voz `tobias`, `eleven_v4`, 1 toma, en el mismo flujo. El resto de las líneas va en otra generación.
3. `creative_add_flow_node` tipo `avatar`, modelo `heygen-avatar4`, `{"aspect_ratio": "9:16", "talking_style": "stable"}`, `connect_from` = [foto, voz del gancho]. `creative_run_flow_nodes` (primero con `estimate_only`). Tarda ~2 min.
4. Bajar el `content_url` del mp4 y en el guion: `"video": "/tmp/avatar.mp4"` y `"voz_archivo": ["/tmp/avatar.mp4", "/tmp/voz-resto.mp3"]`. El motor alinea solo labios, voz y subtítulos (probado: arranca exacto).

Costo de referencia (23/10/2026): ~3.600 créditos por un gancho de 5 s (US$ 0,73), contra ~730 de la voz de todo el reel. Con la cara de Tob: solo con su consentimiento (ya lo dio) y siempre `isAiGenerated: true`. Con terceros: nunca sin consentimiento escrito.

### Imágenes: de dónde sacarlas

Solo imágenes que se puedan usar en una cuenta comercial. **No** capturas de Google Imágenes ni fotos de prensa sin licencia.

1. **Unsplash / Pexels** (`images.unsplash.com`, `images.pexels.com`): fotos genéricas (oficinas, comercios, teclados, hardware). Crédito: "Foto: <autor> · Unsplash". Funcionan por `url` desde el agente.
2. **Wikimedia Commons** (`upload.wikimedia.org`): fotos históricas de dominio público o CC (ARPANET, ENIAC, Turing, la polilla del Mark II). Crédito: "Foto: <autor> · Wikimedia Commons · <licencia>". **Wikimedia rechaza las descargas automáticas desde la nube (429, política de robots)**: no sirve por `url` desde el agente. Para usar una, Tob la baja y la adjunta (`archivo`), o se usa otra fuente.
3. **Generada con IA** con el conector completo de ElevenLabs (`mcp__elevenlabs_personalizado__creative_generate_image`, modelo `bytedance-seedream-5-pro`, `generations_count` 1, ~820 créditos por imagen; `estimate_only` primero). Salen 16:9 aunque pidas 9:16: bajá el `content_url` con curl, recortá con PIL al encuadre de la escena y guardá en `guiones/img/`. Estilo fotográfico sobrio; sin logos, sin texto, sin personas reales (rostros o manos ficticios están bien: ver `guiones/img/valle-*.jpg`). Crédito: "Ilustración generada con IA". Para avatares o personas reales, nunca.
4. **Propia** de Tob (capturas del pipeline, fotos del local): adjunta en el chat o en el repo, `archivo`.

El dominio de donde se baja la imagen tiene que estar permitido en claude.ai → Ajustes → Capacidades (desde el 23/10: Unsplash, Pexels y `storage.googleapis.com` están permitidos). Si la descarga falla, `--revisar` corta con `ERROR` y hay que adjuntar la imagen como `archivo` o cambiar la escena. Nunca publiques un reel con una `imagen` que no viste en la hoja de contacto.

## Render

```bash
pip install --break-system-packages numpy scipy soundfile kokoro-onnx librosa
python3 plantilla/make_reel2.py guion.json videos/AAAA-MM-DD.mp4 --revisar   # valida, voz, HTML y hoja de contacto (<2 min)
python3 plantilla/make_reel2.py guion.json videos/AAAA-MM-DD.mp4             # render final (4–6 min) y verificación
```

- `--revisar` valida el guion antes de gastar tiempo: `ERROR` (escena inexistente, falta un parámetro, falta el cierre, llaves o asteriscos sin cerrar, tema/transición/música inexistentes, imagen que no se pudo bajar) frena; `AVISO` (palabras en inglés o siglas sin pronunciación, escenas repetidas seguidas, pocos tipos, mismo arranque, acento, tema o música que el reel anterior, menos de 2 escenas nuevas respecto de los últimos 3 reels) avisa. Después imprime `REVISAR <ruta>`: una imagen con un fotograma por escena.
- El segundo comando reusa la voz y el HTML si el guion no cambió (si cambiaste algo, vuelve a armar todo), renderiza con 2 procesos en paralelo y verifica duración y tamaño (`OK`).
- La primera vez baja el modelo de voz (~350 MB) desde GitHub a `~/.cache/kokoro`.
- `--texto-voz` valida el guion e imprime el texto hablado (con las pronunciaciones) para generar la voz afuera, por ejemplo con el conector de ElevenLabs, y usarla con `voz_archivo`.
- `--solo-html` arma voz y HTML sin hoja de contacto ni render. La carpeta de trabajo queda en `/tmp/reel2-<hash>` (o en `$REEL_WORK`).
- Fuentes incluidas (todas con licencia libre): FreeSans (GNU), JetBrains Mono (OFL), Poppins (OFL, tema `claro`), Lora (OFL, tema `editorial`).
