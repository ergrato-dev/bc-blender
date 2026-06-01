# Glosario — Semana 11

Términos de la API BMesh de Blender.

---

| Término | Definición |
|---------|-----------|
| **bm.edges** | Secuencia de todas las aristas del BMesh (`BMEdgeSequence`). Iterable con `for`. Acceso por índice solo después de `ensure_lookup_table()`. |
| **bm.faces** | Secuencia de todas las caras del BMesh (`BMFaceSequence`). Cada cara tiene `.verts`, `.edges` y `.loops`. |
| **bm.free()** | Libera la memoria ocupada por el BMesh. Obligatorio al final de todo flujo de trabajo. Sin esta llamada, el proceso acumula memoria con cada ejecución. |
| **bm.normal_update()** | Recalcula las normales de todos los vértices y caras tras modificar posiciones. No recalcula si la topología no ha cambiado. |
| **bm.verts** | Secuencia de todos los vértices del BMesh (`BMVertSequence`). Cada elemento es un `BMVert`. |
| **BMEdge** | Arista del BMesh. Propiedades: `.verts` (2 BMVerts), `.calc_length()`, `.is_manifold`, `.is_boundary`, `.link_faces`. |
| **BMFace** | Cara del BMesh. Propiedades: `.verts`, `.edges`, `.loops`, `.normal`, `.calc_area()`, `.calc_perimeter()`, `.calc_center_median()`. |
| **BMLoop** | La relación entre un vértice y la cara que lo contiene. Necesario para datos por-loop: UVs y vertex colors. Acceso: `for loop in face.loops:`. |
| **BMesh** | La representación de malla para edición en Blender. Mantiene conectividad completa (qué vért pertenece a qué cara). Independiente de `bpy.types.Mesh`. |
| **bmesh.from_edit_mesh(mesh)** | Obtiene el BMesh del objeto activo en Edit Mode. No crea copia — edita en vivo. Requiere sincronizar con `update_edit_mesh()`. |
| **bmesh.from_mesh(mesh)** | Crea un BMesh copiando los datos de un `bpy.types.Mesh`. El original no se modifica hasta `bm.to_mesh()`. Flujo Object Mode. |
| **bmesh.new()** | Crea un BMesh vacío en memoria, sin datos de ningún objeto de Blender. Punto de partida para el Flujo C (creación desde cero). |
| **bmesh.ops** | Módulo con operaciones de edición de malla que operan directamente sobre un BMesh. Sin contexto de UI, sin historial de undo. Distinto de `bpy.ops`. |
| **bmesh.ops.create_grid()** | Operación BMesh que genera un grid de quads. Parámetros: `x_segments`, `y_segments`, `size`. Devuelve `{"verts": [...]}`. |
| **bmesh.ops.extrude_face_region()** | Extruye caras generando la geometría lateral. Devuelve `{"geom": [...]}` con la nueva geometría mezclada (verts + edges + faces). |
| **bmesh.ops.translate()** | Desplaza un conjunto de vértices en el espacio BMesh. Parámetros: `verts`, `vec` (mathutils.Vector). |
| **bmesh.ops.bevel()** | Bisela aristas o vértices. Parámetros: `geom`, `offset`, `segments`, `profile`, `affect`. |
| **bmesh.ops.recalc_face_normals()** | Recalcula las normales de las caras para que sean consistentes. Útil tras construir geometría manualmente. |
| **bmesh.update_edit_mesh(mesh)** | Sincroniza los cambios del BMesh con el viewport en Edit Mode. Par de `bmesh.from_edit_mesh()`. |
| **bm.to_mesh(mesh)** | Escribe los datos del BMesh de vuelta a un `bpy.types.Mesh`. Necesario en Flujos A y C para que los cambios sean persistentes. |
| **ensure_lookup_table()** | Método de `bm.verts`, `bm.edges` y `bm.faces` que habilita el acceso por índice (`bm.verts[i]`). Necesario cuando la topología cambió o el BMesh es nuevo. |
| **Loop (BMLoop)** | Instancia de un vértice dentro del contexto de una cara específica. Un vértice compartido por N caras tiene N loops. Las UVs se almacenan en loops, no en vértices. |
| **Manifold** | Adjetivo de una malla donde cada arista tiene exactamente 2 caras adyacentes. Necesario para operaciones como bevel, boolean y solidify. `edge.is_manifold` en BMesh. |
| **UV Layer** | Capa de coordenadas UV asociada al BMesh. Acceso: `bm.loops.layers.uv`. Cada loop tiene su propia coordenada UV en esta capa. |
| **Winding Order** | El orden de los vértices al crear una cara determina la dirección de su normal. Antihorario visto desde fuera → normal hacia afuera (convención Blender). |
