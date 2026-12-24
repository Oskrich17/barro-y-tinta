# Barro y Tinta
Canal de YouTube de historia de España: «La historia de España y cómo la sabemos».

## Decisiones aprobadas
- Nombre e identidad: Barro y Tinta. Barro #d9552b, tinta #12235a, engobe #ffe8da, blanco. Young Serif y Archivo.
- Orden mixto: tres episodios cronológicos y uno «cumbre». Un vídeo cada dos semanas al principio.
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

## Estado
- Fases 1 y 2 terminadas. Fase 3: minuto de prueba aprobado.
- Repositorio creado. Guion del piloto (episodios/T01E01/guion.md) escrito y pendiente de la aprobación del propietario: no producir el vídeo antes.
- fuentes.md indica qué se ha leído de cada fuente. pagina.py genera la página de lectura.
- Pendiente antes de grabar: fuente sobre la orientación magnética de los sedimentos (clave PEND); texto completo de G24, W20 y N25; dibujar ATE7-1 según las figuras publicadas; marca (OEPM) y dominio.

## Avisos
- El repositorio es público: no subir nada confidencial, credenciales ni datos personales.
- mezcla.wav no se guarda: se regenera con prueba-01/sonido.py.
