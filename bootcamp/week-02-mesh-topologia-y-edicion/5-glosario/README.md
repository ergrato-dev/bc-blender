# Glosario — Semana 02

Términos de anatomía de mesh, topología y shading.

---

| Término | Definición |
|---------|-----------|
| **Arista (Edge)** | Elemento de un mesh que conecta exactamente dos vértices. Forma los bordes de las caras. En bpy: `obj.data.edges`. |
| **Bevel** | Operación que redondea bordes o vértices creando nuevas geometrías intermedias. Atajo: `Ctrl+B`. |
| **Cara (Face)** | Superficie plana delimitada por tres o más aristas. En producción casi siempre son quads. En bpy: `obj.data.polygons`. |
| **Edge Loop** | Secuencia de aristas conectadas que rodean un objeto formando un anillo cerrado. Fundamental para la topología de personajes. |
| **Edge Ring** | Secuencia de aristas paralelas que corren perpendicularmente a un edge loop. Se selecciona con `Ctrl+Alt+Click` en una arista. |
| **Extrude** | Operación que crea nueva geometría extendiendo caras, aristas o vértices. Atajo: `E`. |
| **Flat Shading** | Modo de shading donde cada cara se renderiza con su propio normal (ángulos duros entre caras). |
| **Inset** | Operación que inserta una cara más pequeña dentro de otra, creando un borde interior. Atajo: `I`. |
| **Loop Cut** | Operación que añade un corte cerrado (edge loop) a lo largo de una malla. Atajo: `Ctrl+R`. |
| **Manifold** | Geometría "cerrada y correcta": cada arista pertenece a exactamente dos caras. Sin agujeros, sin aristas sueltas, sin caras internas. |
| **Merge** | Fusionar dos o más vértices en uno solo. Atajo: `M`. |
| **N-gon** | Cara con 5 o más vértices. Problemática para subdivisión, animación y algunos motores de juego. Evitar en áreas críticas. |
| **Normal** | Vector perpendicular a una cara que indica su "dirección de frente". Los normals determinan cómo interactúa la luz con la superficie. |
| **Pole** | Vértice donde confluyen un número de aristas distinto a 4. Polo de 3 aristas = tri-pole. Polo de 5+ = n-pole. |
| **Quad** | Cara con exactamente 4 vértices. El tipo de cara preferido en producción 3D. |
| **Smooth Shading** | Modo de shading donde los normals se interpolan entre caras para simular superficies curvas suaves. |
| **Topology** | La forma en que están organizados los vértices, aristas y caras de un mesh. Una buena topología facilita la animación y la subdivisión. |
| **Triángulo (Tri)** | Cara con 3 vértices. Aceptable en algunos contextos (game assets) pero problemático en animación de personajes. |
| **Vértice (Vertex)** | El elemento más básico del mesh: un punto en el espacio 3D con coordenadas X, Y, Z. En bpy: `obj.data.vertices`. |
