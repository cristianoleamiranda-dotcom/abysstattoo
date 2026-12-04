# ABYSS Reel Factory — primera fase

Flujo controlado para preparar un Reel original de hasta 15 segundos.

## Estado inicial

Esta fase instala el manifiesto de producción, validación automática y un informe descargable de preflight. **No renderiza ni publica un vídeo todavía.** La producción visual queda bloqueada hasta incorporar imágenes originales nuevas y aprobadas en la lista permitida.

## Reglas de producción

- Salida prevista: vertical 9:16, 1080×1920, 30 fps, duración máxima 15 s.
- Identidad: leer siempre `assets/brand/tokens.json`; no inventar paleta ni tipografías.
- Logo: usar el archivo oficial indicado en el manifiesto, sin recrearlo.
- Fuentes visuales: únicamente imágenes fijas originales y aprobadas, enumeradas explícitamente en `manifest.json` y almacenadas en `assets/reel_factory/approved/`.
- No buscar ni reutilizar automáticamente archivos históricos del repositorio.
- Esta primera etapa rechaza vídeos como fuente para impedir la reutilización accidental de material audiovisual antiguo.
- El borrador debe ser de baja resolución y requiere revisión humana.
- El render final exige aprobación explícita.
- No hay publicación automática ni credenciales de redes sociales en este flujo.

## Cómo activar la auditoría

En GitHub: **Actions → ABYSS Reel Factory → Run workflow**. También se ejecuta al abrir o actualizar un Pull Request hacia `main` que modifique el manifiesto, el validador, las pruebas o este flujo.

El job ejecuta pruebas unitarias, valida el manifiesto y adjunta `reel-factory-report.json` como artefacto.

## Añadir material aprobado

1. Subir únicamente fotografías originales nuevas a `assets/reel_factory/approved/`.
2. Añadir cada archivo al array `assets` del manifiesto con `approved: true` y `source_type: "new_original"`.
3. Ejecutar la auditoría. Si no hay imágenes, el estado será `WAITING_FOR_APPROVED_ASSETS`; con imágenes válidas, `READY_FOR_PREVIEW`.

## Próxima fase

Con un conjunto de imágenes aprobado: generar storyboard, preview MP4 de baja resolución, control técnico de duración/formato y revisión visual. El render final permanece separado y bloqueado hasta aprobación. Esta fase no modifica `main`, no publica y no cambia campañas anteriores.
