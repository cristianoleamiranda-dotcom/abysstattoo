# ABYSS BLACK FRIDAY — Sistema de Motion Editorial

> Fuente de verdad visual: los dos afiches originales proporcionados por el usuario (Tattoo y Jewelry/Piercing). Son masters de dirección de arte; la animación los interpreta, no los rediseña.

## 1. Identidad visual oficial

- **Dirección:** editorial oscura, sofisticada, técnica y cinematográfica; estética de campaña impresa de lujo.
- **Paleta:** negro profundo, carbón, blanco editorial/blanco hueso, plata y gris humo; acento champagne/oro envejecido muy apagado.
- **Prohibido:** neón violeta, cyberpunk, LED, gradientes dorados saturados, estética futurista genérica o plantilla comercial.
- **Titular:** serif display de alto contraste, monumental: BLACK / FRIDAY.
- **Categorías:** TATTOO / JEWELRY / PIERCING en mayúsculas con tracking amplio.
- **Ofertas:** números serif destacados (01, 02, 03, 04); precios grandes y microcopy sans-serif.
- **Gráfica:** marcos blancos finos superpuestos, retículas, puntos, crosshairs, líneas de construcción, coordenadas, diagramas, emblema circular ABYSS y humo discreto.
- **Fotografía:** usar las fotografías reales de los afiches y assets aprobados. Preservar tatuajes, anatomía, piezas, caras, logotipo y proporciones. No regenerar ni deformar.

## 2. Composición y comportamiento

La composición maestra es asimétrica y editorial: titular serif de gran escala, paneles fotográficos enmarcados, bloques numerados, información técnica pequeña y líneas geométricas. Algunos elementos pueden sobresalir parcialmente de sus marcos, como en los afiches originales.

### Motion language
- Push-in cinematográfico lento, con desplazamiento lateral mínimo.
- Parallax 2.5D entre fondo, fotografía, marcos y elementos gráficos; nunca simular profundidad que deforme los sujetos.
- Reveal tipográfico mediante máscaras, desplazamiento vertical corto y tracking moderado.
- Line-draw de marcos, retículas, crosshairs y líneas técnicas.
- Paneles fotográficos revelados por máscaras; conservar bordes limpios.
- Números de oferta con entrada editorial y pausa para lectura.
- Humo volumétrico sutil, lento y detrás del contenido.
- Reflejos plateados/champagne discretos, grano fino y textura de impresión.
- Transiciones motivadas por los propios marcos y cortes limpios al ritmo sonoro.

### Evitar
- Morph o distorsión de letras, logo, tatuajes, rostros, anatomía o joyería.
- Reescritura generativa de textos, precios o condiciones.
- Glitch intenso, flashes, shake, partículas aleatorias, neón, zooms agresivos y blur excesivo.
- Humo sobre los precios, microtexto o CTA.
- Animar todos los elementos simultáneamente.

## 3. Adaptación a Reels

No aplicar un recorte automático del afiche horizontal. Recomponer en vertical manteniendo su lenguaje: headline arriba, fotografía en paneles, oferta y numeración en zona central, emblema y CTA en la zona inferior. La recomposición debe revisarse en pantalla móvil y respetar las zonas seguras de Instagram/TikTok/Shorts.

- Formato: 9:16, 1080 × 1920, 30 fps, 15 segundos (450 frames).
- Códec: H.264 / MP4, pixel format yuv420p, faststart.
- Audio: el pipeline genera masters silenciosos; música y SFX originales/licenciados se agregan en postproducción.
- El renderer actual genera seis escenas de 2,5 s. Cada escena se compone directamente a 1080 × 1920 (sin master intermedio 720p) y recibe un push-in mínimo.
- Alcance honesto: 2.5D editorial basado en afiches. No es reconstrucción 3D real, ni rig tipográfico por carácter, ni separación automática perfecta de capas.

## 4. Storyboard común (15 s)

- **00–02:** línea fina y marco se dibujan; headline aparece mediante máscara.
- **02–05:** fotografía/paneles se revelan; parallax lento y micrográfica.
- **05–09:** oferta principal; tipografía dominante y pausa legible.
- **09–12:** segundo beneficio, detalle de producto o gift card.
- **12–15:** emblema ABYSS, dirección y WhatsApp; cierre estable.

## 5. Mensajes comerciales aprobados

### Reel 01 — TATTOO
- 25% OFF en tatuajes sobre $50.000.
- Para tatuajes sobre $60.000, el cliente elige **un** beneficio: 25% OFF **o** una perforación básica gratis.
- Los beneficios no son acumulables. No mostrar ambas opciones como beneficio conjunto.
- CTA: RESERVA TU SESIÓN · ABYSS TATTOO STUDIO · SAN BERNARDO · WhatsApp +56 9 4778 6839.

### Reel 02 — JEWELRY
- Compra de joyería sobre $25.000: servicio de perforación gratis con joyería básica incluida.
- Comunicar condiciones/participación de perforaciones sin inventar exclusiones ni prometer upgrades.
- CTA: CONSULTA Y RESERVA · WhatsApp +56 9 4778 6839.

### Reel 03 — PIERCING
- Perforaciones seleccionadas a $25.000; corresponden a las seleccionadas cuyo precio normal supera $30.000.
- No mostrar sangre ni procedimientos inseguros.
- CTA: RESERVA TU PERFORACIÓN · José Joaquín Pérez 528, San Bernardo · WhatsApp +56 9 4778 6839.

### Gift card
- +25% de saldo adicional.
- Ejemplos de saldo solo si se validan con las condiciones comerciales vigentes.
- No añadir restricciones no aprobadas.

## 6. Fechas y datos variables

Los afiches de referencia muestran preventa 26/11 y vigencia 26 NOV — 02 DIC. Antes de reutilizar esta skill o renderizar una campaña posterior, validar que fechas, disponibilidad y condiciones sigan vigentes. No dejar fechas pasadas en nuevas piezas.

## 7. Sound design

Ambiente cinematográfico bajo, impactos metálicos suaves, textura de papel/impresión, reverses breves, bass discreto y detalle cristalino sutil en el CTA. Evitar EDM agresivo y SFX constantes. Sincronizar headline, marcos, números y CTA; no competir con la lectura.

## 8. QA obligatorio

- Comparar cada salida con los afiches fuente: paleta, serif, marcos, retículas, fotografía y emblema.
- Revisar ortografía, precios y condiciones contra el bloque comercial anterior.
- Revisar legibilidad real en móvil y safe areas.
- Confirmar que humo y reflejos no ocultan texto.
- No deformar ni inventar tatuajes, anatomía, joyería o logo.
- Revisar versión muteada y con audio.
- Verificar reproducción, 1080 × 1920, 30 fps, 15 s, H.264 y yuv420p con ffprobe.
- No declarar render completo si faltan los dos archivos de entrada o no se inspeccionaron los MP4 finales.

## 9. Skills, herramientas y referencias

Repositorios de referencia (revisar contenido/licencia antes de integrar; enlazar no equivale a instalar):
- Motion Skills: https://github.com/iart-ai/motion-skills
- Kinetic Typography Skills: https://github.com/iart-ai/kinetic-typography-skills
- Motion Design Skills: https://github.com/iart-ai/motion-design-skills
- Ad Video Skills: https://github.com/iart-ai/ad-video-skills
- Pro Motion Graphics Skill: https://github.com/saisandeep17/pro-motion-graphics-skill
- Remotion: https://www.remotion.dev/
- GSAP: https://gsap.com/
- Blender: https://www.blender.org/
- DaVinci Resolve: https://www.blackmagicdesign.com/products/davinciresolve/

Preferir herramientas gratuitas/open-source cuando cumplan la calidad requerida. Flujo: asset audit → storyboard → recomposición → animación → sonido → export → QA.

## 10. Prompt maestro image-to-video

Use the two supplied ABYSS BLACK FRIDAY posters as the exact art-direction masters. Animate the original dark luxury editorial identity, not a redesign. Preserve the monumental high-contrast serif BLACK FRIDAY headline, original photos, tattoo artwork, jewelry, anatomy, circular skull emblem, fine white frames, overlapping panels, dotted grids, crosshairs, construction lines, microcopy, prices and offer conditions. Use black, charcoal, editorial white, silver, smoke gray and restrained aged-champagne accents only. Create a slow cinematic push-in, subtle 2.5D parallax, clean photo-mask reveals, fine line-draw, restrained tracking/stagger, slow smoke behind the text and subtle print grain. Keep every letter and commercial detail crisp and unchanged. No neon violet, cyberpunk, generic futuristic styling, redesign, new typography, text morphing, altered faces/body/tattoos/jewelry, aggressive glitch, random particles, camera shake or obscured CTA.
