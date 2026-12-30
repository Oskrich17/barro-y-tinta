# Barro y Tinta
Canal de YouTube de historia de España: «La historia de España y cómo la sabemos».

## Decisiones aprobadas
- Nombre e identidad: Barro y Tinta. Barro #d9552b, tinta #12235a, engobe #ffe8da, blanco. Young Serif y Archivo.
- Orden mixto: tres episodios cronológicos y uno «cumbre».
- Calendario pedido por el propietario el 25-12-2026: episodio y short juntos, uno cada dos días a las 12:00 peninsular (11:00 UTC). T01E06, 26-12; T01E07, 28-12; T01E08, 30-12; T01E09, 1-1-2027; T01E10, 3-1. Cada guion y cada vídeo se aprueban antes de programarlos.
- Trabajo en la nube. El minuto de prueba está aprobado como nivel visual de referencia.
- Voz: sintética, no la del propietario; elección delegada en Claude. Actual: Kokoro v1.0, em_alex (locutor 29), velocidad 0,95.
- Motor: escena.html (canvas) + render.js + ffmpeg. Remotion solo si se queda corto.

## Normas
- No publicar, borrar, gastar ni cambiar la cuenta sin permiso del propietario. Pruebas siempre en privado.
- Nunca guardar credenciales en el código ni pedirlas por el chat.
- Cada afirmación del guion, vinculada a una fuente leída. No inventar fechas, citas ni referencias.
- Indicador de certeza: trazo grabado = hecho; pluma = interpretación; discontinuo = hipótesis; mancha = leyenda.
- Avisar en pantalla de toda recreación. Sin fotorrealismo que se confunda con documentos.
- Transcribir siempre la narración final con un reconocedor y corregir las frases ambiguas.
- Revisar el vídeo montado, incluida la duración: no usar -shortest con subtítulos.

## Voz: cómo se regenera
- sherpa-onnx 1.13.x (la 2.x no incluye el módulo fonético), modelo kokoro-multi-lang-v1_0, lang=es, sin lexicon.

## Cómo se produce un episodio (en episodios/TxxEyy, siguiendo este orden)
1. guion.md aprobado y fuentes.md. 2. voz.py (narración) y asr.py (comprobación). 3. tiempos.py crea tiempos.js. 4. Escenas en escenas1.js y escenas2.js, sobre motor.js y dibujos.js. 5. `node render.js prueba` y `node render.js hoja` para revisar. 6. sonido.py, subs.py y descripcion.py. 7. `node render.js seg` en cuatro tramos paralelos; unir y montar con ffmpeg. Audio: volume +2.6 dB, alimiter 0.74, AAC 320k con -aac_tns 0 (con los valores normales saltó un chasquido a 0 dBFS). 8. Revisar el montaje: duración, volumen (cerca de -14 LUFS), tramos negros y transcripción de la mezcla.
- Desde T01E02, cada episodio reutiliza ../T01E01/motor.js, dibujos.js, lib, voz.py y asr.py; las piezas nuevas van en dibujos2.js y siluetas2.js del episodio.
- En las escenas, usar siempre el tiempo relativo (t-a) para mover cosas: con t absoluto se salen de la pantalla.
- WAV, segmentos y vídeo final no se guardan en el repositorio: se regeneran.

## Estado
- Fases 1 y 2 terminadas. Minuto de prueba y guion del piloto aprobados.
- Piloto T01E01 publicado en abierto con aprobación del propietario: https://www.youtube.com/watch?v=7rYRduHTZEo. Esa aprobación vale solo para este vídeo.
- YouTube conectado con publicar/youtube.py: el cliente OAuth está en el entorno «barro-y-tinta»; el permiso se pide de nuevo en cada sesión con un código en google.com/device. Orden: codigo, permiso, canal, subir (privado), estado, miniatura, visibilidad.
- Piloto: miniatura puesta. Pendientes los subtítulos (a mano en Studio) y revisar un aviso en rojo en la descripción.
- Correcciones al guion posteriores a la aprobación: ver el final de fuentes.md.
- Subtítulos: la API no los admite con este tipo de permiso; se suben a mano en YouTube Studio.
- T01E02 «El caníbal de la Gran Dolina» publicado en abierto con aprobación del propietario: https://www.youtube.com/watch?v=rdhWJLPVPXw. Miniatura puesta; subtítulos pendientes, a mano en Studio. Cambios posteriores al guion: final de su fuentes.md.
- T01E03 «La Sima de los Huesos» publicado en abierto con aprobación del propietario: https://www.youtube.com/watch?v=HsiLpKFLkx0. Miniatura puesta; subtítulos pendientes, a mano en Studio. Piezas nuevas en dibujos3.js y siluetas3.js: pozo, cráneos, mandíbula, bifaz.
- T01E04 publicado: WFKDn-VvYFQ, y su short pN7kc3mHYR0 (24-12-2026). La descripción de YouTube no puede pasar de 5.000 bytes.
- T01E05 «¿El último neandertal vivió en Gibraltar?» publicado con aprobación del propietario: I1DMuXk1Nag, y su short hUMDbPXR6FQ (24-12-2026). Miniatura puesta; subtítulos y «vídeo relacionado», a mano en Studio. Tras voz.py hay que pasar pron.py (nombres portugueses). 
- T01E06 «Los primeros como nosotros» (niño del Lapedo) y su short: guiones aprobados por el propietario el 24-12-2026; vídeo, short y miniatura aprobados por el propietario el 25-12-2026 para salir, con su short, el 26-12-2026 a las 12:00 peninsular (11:00 UTC). Subidos y programados el 25-12-2026: XJPT_XgFJkA y short lKIfXVQ9wrw. YouTube limita las subidas diarias (uploadLimitExceeded con 10 en 24 horas).
- T01E07 «¿Pintaron los neandertales?» y su short: guiones aprobados por el propietario el 25-12-2026. Vídeo, short y miniatura aprobados por el propietario el 25-12-2026 para salir juntos el 28-12-2026 a las 12:00 peninsular (11:00 UTC). Subidos y programados el 25-12-2026: MHzODGX-GCg y short 5tE3bKZDT3Y. El cierre anuncia Altamira como T01E08.
- T01E08 «Altamira: los bisontes que nadie quiso creer» y su short: guiones aprobados por el propietario el 25-12-2026. Vídeo, short y miniatura aprobados por el propietario el 26-12-2026 para salir juntos el 30-12-2026 a las 12:00 peninsular (11:00 UTC). Subidos y programados el 26-12-2026: bUteMQmZAuc y short FVd3qIc9_60. El cierre anuncia como T01E09 la vida en la Edad de Hielo.
- T01E09 «Un día en la Edad de Hielo» y su short 9: guiones aprobados por el propietario el 28-12-2026. Vídeo, short y miniatura aprobados por el propietario el 28-12-2026 para salir juntos el 1-1-2027 a las 12:00 peninsular (11:00 UTC). Subidos y programados el 28-12-2026: 1jmECKDLo8M y short sLknWG96QJI. El cierre anuncia la llegada de la agricultura como T01E10.
- Shorts aprobados y subidos: T01E01 heQyLEfXVUc (público), T01E02 GlEGhqbhmw0 (24-12-2026, 18:00 UTC), T01E03 2KHRxYM1Cyk (24-12-2026, 18:00 UTC). Todo en shorts/. El «vídeo relacionado» se pone a mano en Studio. Las fechas las cambió la persona dueña del canal. Norma suya: desde el T01E04, cada vídeo sale a la vez que su short; se preparan y se aprueban juntos.
- Pendiente: marca (OEPM) y dominio.

## Avisos
- El repositorio es público: no subir nada confidencial, credenciales ni datos personales.
- mezcla.wav no se guarda: se regenera con prueba-01/sonido.py.
- T01E10 «Los que cambiaron la caza por el trigo» y su short 10 (sandalias de Albuñol): guiones aprobados por el propietario el 28-12-2026. Vídeo, short y miniatura aprobados por el propietario el 30-12-2026, subidos (B60kk3iT-oo y tF1La1yIaWo) y programados para el 3-1-2027 a las 11:00 UTC. El cierre anuncia los megalitos como T01E11.
