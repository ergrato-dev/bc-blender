# Glosario — Semana 07

Términos del pipeline sculpting → retopología → baking.

---

| Término | Definición |
|---------|-----------|
| **AO (Ambient Occlusion)** | Técnica que calcula qué tan expuesta está cada zona a la luz ambiental. Las grietas y rincones quedan oscuros. Se bakea como textura para usarla en low-poly. |
| **Bake / Baking** | Pre-calcular información compleja (iluminación, detalle geométrico) y guardarla en una textura. Permite transferir el detalle del high-poly al low-poly. |
| **Brush** | Pincel de Sculpt Mode. Herramienta que modifica la superficie afectando múltiples vértices a la vez según un radio de influencia. |
| **Clay Strips** | Brush que añade o quita material en bandas rectangulares. El más usado para construir volumen desde cero. `Ctrl` lo invierte. |
| **Color Space: Non-Color** | Ajuste en Image Texture que desactiva la corrección gamma (sRGB). Obligatorio para Normal Maps, AO y cualquier mapa de datos no-visual. |
| **Crease** | Brush que crea surcos profundos con bordes afilados. `Ctrl` crea crestas (elevaciones en vez de surcos). |
| **Dyntopo (Dynamic Topology)** | Modo de sculpt que redistribuye los polígonos adaptativamente: añade donde hay detalle, elimina donde la superficie es plana. |
| **Edge Flow** | Principio de topología: las aristas deben fluir siguiendo el contorno de las formas del modelo para que la deformación con bones sea correcta. |
| **Extrusion (bake)** | Distancia máxima que los rayos de bake viajan desde el low-poly hacia el high-poly. Si es muy pequeña, hay manchas negras; si es muy grande, captura geometría incorrecta. |
| **Flatten** | Brush que aplana la superficie hacia un plano implícito calculado de los vértices vecinos. Útil para crear facetas anguladas. |
| **Float Buffer** | Opción al crear una imagen en Blender que usa 32 bits por canal en lugar de 8. Necesario para Normal Maps de alta precisión. |
| **Grab** | Brush que desplaza un grupo de vértices como si se "agarrara" la superficie con la mano. No añade ni quita volumen. |
| **High-poly** | Malla de alta resolución (miles a millones de polígonos) que captura el detalle completo del asset. No apta para animación directa ni game engines. |
| **Low-poly** | Malla optimizada de quads (cientos a pocos miles de polígonos) con topología limpia. Lista para animación, game engines y UV mapping. |
| **Margin (bake)** | Extensión en píxeles que el bake añade alrededor de cada UV island. Previene artefactos en los bordes de las islas. |
| **Mask** | Brush de Sculpt Mode que pinta una máscara sobre la superficie. Las zonas enmascaradas quedan protegidas del efecto de otros brushes. |
| **Multiresolution** | Modifier que subdivide una malla en niveles. Permite esculpir en alta resolución (nivel 3–4) y volver a la base (nivel 0) para editar topología. |
| **Normal Map** | Textura que codifica la dirección de la normal de superficie en los canales RGB (R=X, G=Y, B=Z). Crea la ilusión de detalle alto en una malla low-poly. |
| **Quad** | Polígono con exactamente 4 vértices. Tipo de cara preferido para animación, subdivision y UV mapping limpio. |
| **Remesh** | Genera una nueva malla uniforme basada en el volumen del objeto (voxel remesh). Útil para homogenizar topología irregular antes de esculpir. |
| **Retopología** | Proceso de crear una nueva malla limpia de quads sobre un high-poly, con la topología correcta para el uso final del asset. |
| **Seam (UV)** | Arista marcada como costura para el UV Unwrap. Define dónde se "corta" la malla para aplanarla en 2D sin distorsión excesiva. |
| **Selected to Active (bake)** | Configuración de bake donde los rayos van del objeto seleccionado (low-poly) hacia el objeto activo (high-poly). El high-poly debe ser el último seleccionado. |
| **Shrinkwrap** | Modifier que proyecta los vértices de un objeto sobre la superficie de otro. En retopología, mantiene la malla adherida al sculpt automáticamente. |
| **Smooth** | Brush que promedia posiciones de vértices vecinos, suavizando irregularidades. Disponible temporalmente con `Shift` usando cualquier otro brush. |
| **Tangent Space** | Sistema de coordenadas local relativo a la superficie del mesh. Los Normal Maps en tangent space son portables: se mueven con el objeto y funcionan con animación. |
| **UV Island** | Grupo de caras del mesh que forman una región continua sin costuras en el UV Unwrap. Cada island ocupa un área del espacio UV 0–1. |
