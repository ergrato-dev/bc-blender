# Glosario — Semana 04

Términos de UV mapping, materiales, PBR y render engines.

---

| Término | Definición |
|---------|-----------|
| **Albedo** | Color base de un material sin información de iluminación. Equivale al parámetro Base Color del Principled BSDF. |
| **AO (Ambient Occlusion)** | Técnica que oscurece áreas donde la luz tiene difícil acceso (grietas, esquinas). Simula oclusión indirecta. |
| **Base Color** | Parámetro del Principled BSDF que define el color difuso del material (lo que ves en luz blanca). |
| **BSDF** | Bidirectional Scattering Distribution Function — función matemática que describe cómo un material dispersa la luz. |
| **Cycles** | Motor de render de trazado de rayos (path tracing) de Blender. Produce resultados fotorrealistas a costa de tiempo de render. |
| **EEVEE Next** | Motor de render en tiempo real de Blender (rasterización + ray tracing limitado). Render rápido, adecuado para visualización y animación. |
| **Emission** | Parámetro del Principled BSDF que hace que el material emita luz propia. Útil para pantallas, neón, fuego. |
| **HDRI** | High Dynamic Range Image — imagen panorámica de 360° usada como fuente de iluminación ambiental. Carga en World Properties. |
| **IOR (Index of Refraction)** | Índice de refracción — controla cómo se dobla la luz al atravesar un material transparente (vidrio = 1.45, agua = 1.33). |
| **Material Slot** | Ranura de material en un objeto. Un objeto puede tener múltiples slots, cada uno asignado a caras distintas. |
| **Metallic** | Parámetro del Principled BSDF: 0 = material dieléctrico (plástico, madera), 1 = metal puro. |
| **Node Tree** | Grafo de nodos que define el shader de un material. Cada nodo es una operación matemática sobre la luz. |
| **Normal Map** | Textura que simula microdatos de superficie (bumps, surcos) sin añadir geometría real. Los canales RGB codifican XYZ del normal. |
| **PBR (Physically Based Rendering)** | Enfoque de shading basado en física real. Usa parámetros medibles (roughness, metallic) en lugar de parámetros artísticos arbitrarios. |
| **Principled BSDF** | Shader todo-en-uno de Blender basado en el modelo Disney PBR. Combina difuso, especular, transmisión, emisión y subsurface en un solo nodo. |
| **Roughness** | Parámetro del Principled BSDF: 0 = completamente liso (espejo), 1 = completamente rugoso (sin brillo). |
| **Seam** | Marca en una arista del mesh que define dónde se "corta" la malla para desplegarse en el UV Editor. |
| **Shader** | Programa que calcula el color de cada punto visible de una superficie en función de la luz y los parámetros del material. |
| **Specular** | Reflejo especular — la luz que se refleja directamente en la superficie. En PBR se calcula automáticamente desde Roughness e IOR. |
| **Subsurface Scattering (SSS)** | Fenómeno donde la luz penetra ligeramente en un material translúcido (piel, cera, leche) y emerge en otro punto. |
| **Transmission** | Parámetro del Principled BSDF que hace el material transparente o translúcido (vidrio, agua, plástico transparente). |
| **UV** | Coordenadas 2D (U horizontal, V vertical) que mapean una textura 2D sobre un mesh 3D. |
| **UV Editor** | Editor de Blender donde se visualizan y editan las coordenadas UV desplegadas en espacio 2D. |
| **UV Unwrap** | Proceso de desplegar un mesh 3D en un espacio 2D para poder aplicar texturas correctamente. |
