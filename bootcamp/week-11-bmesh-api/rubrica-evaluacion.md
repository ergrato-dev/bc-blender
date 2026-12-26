# Rúbrica de Evaluación — Semana 11

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Condición para evaluar:** la entrega incluye `USO-IA.md` completo, según la
> [política de uso de IA](../../docs/uso-de-ia.md). Si falta, se devuelve sin nota y se puede corregir una vez. Ocultar
> el uso de IA se trata como plagio. Declararlo no baja la nota.
<!-- uso-ia:fin -->

## Conocimiento · 30%

**Quiz de BMesh API** (≥70% para aprobar)

| Criterio | Logrado | En proceso | No logrado |
|----------|:-------:|:----------:|:----------:|
| Explica la diferencia entre `bmesh.from_mesh()` y `bmesh.from_edit_mesh()` y cuándo usar cada uno | 100% | 70–99% | <70% |
| Describe por qué `bm.free()` es obligatorio y qué sucede si se omite | 100% | 70–99% | <70% |
| Explica para qué sirve `bm.verts.ensure_lookup_table()` y cuándo llamarlo | 100% | 70–99% | <70% |
| Describe la diferencia entre `bmesh.ops` y `bpy.ops` en términos de contexto y undo | 100% | 70–99% | <70% |
| Explica por qué las UVs en BMesh se acceden por loop y no por vértice | 100% | 70–99% | <70% |

---

## Desempeño · 40%

| Ejercicio | Completo | Parcial | No entregado |
|-----------|:--------:|:-------:|:------------:|
| 01 — Leer/deformar: captura del viewport mostrando la deformación senoidal sobre la malla | 15% | 8% | 0% |
| 02 — Extrude/bevel: captura del viewport con la columna extruida y aristas biseladas | 15% | 8% | 0% |
| 03 — Cilindro procedural: captura del viewport y output de consola con estadísticas | 10% | 5% | 0% |

---

## Producto · 30%

**Proyecto: Terrain Patch**

| Criterio | Puntos |
|----------|:------:|
| Grid creado con `bmesh.ops.create_grid()` (no con `from_pydata`) | 6% |
| Desplazamiento Z senoidal visible en viewport (no terreno plano) | 6% |
| UVs asignadas por loop (verificable con UV Editor en Blender) | 6% |
| Reporte en consola: N verts, N faces, Z mín, Z máx, manifold | 7% |
| `bm.free()` llamado en todos los flujos (no hay memory leaks) | 5% |

---

## Calificación Final

| Rango | Nivel |
|-------|-------|
| 90–100% | Sobresaliente |
| 70–89% | Aprobado |
| <70% | Requiere refuerzo |

> Mínimo **70% en cada tipo de evidencia** para aprobar la semana.

---

## Nota sobre bmesh.ops vs bpy.ops

`bmesh.ops` opera **directamente sobre el BMesh** sin contexto de UI ni historial de undo.
Un script que usa `bpy.ops.mesh.extrude_*` en lugar de `bmesh.ops.extrude_face_region()`
es funcionalmente correcto pero no demuestra comprensión de la API BMesh.
Se acepta como parcialmente correcto en ejercicios, pero no en el proyecto.
