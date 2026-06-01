# Glosario — Semana 08

Términos integrados de toda la Fase 1. Referencia para el quiz y el proyecto.

---

| Término | Definición |
|---------|-----------|
| **3-Point Lighting** | Esquema de iluminación con key (principal), fill (relleno) y rim (contorno). Estándar en fotografía, cine y 3D. |
| **AO (Ambient Occlusion)** | Técnica que oscurece las zonas donde la luz ambiental no llega fácilmente (grietas, esquinas). Se bakea como textura o se activa en el renderer. |
| **Bake** | Pre-calcular información compleja (iluminación, normales) y guardarla en una textura para usarla en el lowpoly. |
| **Base Mesh** | La malla de partida antes de aplicar modificadores o sculpt. Debe ser quads limpios. |
| **Bevel** | Modificador o herramienta que redondea aristas añadiendo geometría. Hace los objetos más realistas y evita aristas perfectamente infinitas. |
| **Color Space: Non-Color** | Ajuste en Image Texture que desactiva la corrección gamma. Obligatorio para Normal Maps, AO y cualquier textura de datos (no visual). |
| **Edge Loop** | Anillo de aristas que rodea un objeto o región. Define la forma del modelado y la deformación con bones. |
| **EEVEE** | Render engine en tiempo real de Blender. Usa rasterización en lugar de ray tracing. Rápido; no fotorrealista pero suficiente para game art. |
| **Energy (luz)** | Intensidad de una fuente de luz en Blender. Sun y Area miden en W/m²; Point en W. |
| **Extrusion (bake)** | Distancia máxima en metros que los rayos de bake viajan desde el lowpoly hacia el highpoly. |
| **Fill Light** | Fuente de luz secundaria que suaviza las sombras del key light sin crear nuevas sombras. Generalmente más débil y de color frío. |
| **Game-Ready** | Asset optimizado para uso en un motor de videojuegos: lowpoly + UV + baked maps + materiales eficientes. |
| **HDRI (High Dynamic Range Image)** | Imagen panorámica de 360° usada como World para proporcionar iluminación ambiental realista. |
| **Key Light** | Fuente de luz principal. Define la dirección de las sombras y el carácter de la iluminación de una escena. |
| **Manifold** | Mesh sin errores geométricos: sin aristas sueltas, sin faces dobles, sin huecos. Necesario para sculpting y baking correcto. |
| **Metallic** | Canal del Principled BSDF. 0.0 = no metálico (reflexión difusa), 1.0 = metálico puro (reflexión especular). |
| **Modifier Stack** | Lista de modificadores en un objeto, aplicados en orden de arriba a abajo. El orden importa (Bevel antes de Subdivision). |
| **Normal Map** | Textura que codifica la dirección de la normal de superficie en RGB. Crea la ilusión de alto detalle sobre geometría simple. |
| **Principled BSDF** | Shader PBR todo-en-uno de Blender. Parámetros principales: Base Color, Metallic, Roughness, Normal. |
| **Quad** | Polígono de 4 vértices. Tipo de cara requerida en mallas para animación, UV y subdivision limpio. |
| **Render** | El proceso de calcular la imagen final a partir de la escena 3D. |
| **Retopo / Retopología** | Crear una nueva malla limpia de quads sobre un sculpt highpoly. El resultado es el lowpoly game-ready. |
| **Rim Light** | Fuente de luz que ilumina el borde del sujeto por detrás. Separa visualmente el objeto del fondo. |
| **Roughness** | Canal del Principled BSDF. 0.0 = espejo perfecto, 1.0 = completamente mate. Controla la difusión de la reflexión. |
| **Sculpt Mode** | Modo de edición donde la malla se deforma con pinceles (brushes) como arcilla digital. |
| **Selected to Active (bake)** | Configuración de bake donde los rayos parten del objeto seleccionado (lowpoly) hacia el objeto activo (highpoly). |
| **Sky Texture** | Nodo de Blender que genera un cielo procedural basado en parámetros físicos de atmósfera. |
| **Subdivision Surface** | Modificador que subdivide la malla y la suaviza. El objeto base sigue siendo de pocos polígonos. |
| **Sun Lamp** | Fuente de luz direccional en Blender que simula el sol: rayos paralelos, sombras duras, sin atenuación por distancia. |
| **UV Island** | Grupo de caras del mesh proyectadas en el UV Editor como una región 2D continua. |
| **UV Unwrap** | Proceso de proyectar la malla 3D en un espacio 2D para mapear texturas correctamente. |
| **World** | El entorno global de la escena en Blender. Controla la iluminación ambiental y el fondo visible en renders. |
