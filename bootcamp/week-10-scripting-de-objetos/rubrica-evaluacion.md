# Rúbrica de Evaluación — Semana 10

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Condición para evaluar:** la entrega incluye `USO-IA.md` completo, según la
> [política de uso de IA](../../docs/uso-de-ia.md). Si falta, se devuelve sin nota y se puede corregir una vez. Ocultar
> el uso de IA se trata como plagio. Declararlo no baja la nota.
<!-- uso-ia:fin -->

## Conocimiento · 30%

**Quiz de scripting de objetos** (≥70% para aprobar)

| Criterio | Logrado | En proceso | No logrado |
|----------|:-------:|:----------:|:----------:|
| Explica la diferencia entre crear un objeto con `bpy.ops` vs `bpy.data.objects.new()` | 100% | 70–99% | <70% |
| Describe los 3 pasos del método directo: `meshes.new()` → `objects.new()` → `collection.objects.link()` | 100% | 70–99% | <70% |
| Explica qué hace `mesh.from_pydata(verts, edges, faces)` y qué significa cada parámetro | 100% | 70–99% | <70% |
| Describe cómo anidar colecciones: `parent_col.children.link(child_col)` | 100% | 70–99% | <70% |
| Explica por qué eliminar un `Object` no elimina su `Mesh` y cómo evitar huérfanos | 100% | 70–99% | <70% |

---

## Desempeño · 40%

| Ejercicio | Completo | Parcial | No entregado |
|-----------|:--------:|:-------:|:------------:|
| 01 — Crear primitivas: captura del viewport con objetos creados por ambos métodos | 15% | 8% | 0% |
| 02 — Transformar: captura mostrando objetos con posiciones, rotaciones y escalas distintas | 15% | 8% | 0% |
| 03 — Colecciones: captura del Outliner mostrando colecciones anidadas con objetos vinculados | 10% | 5% | 0% |

---

## Producto · 30%

**Proyecto: City Generator**

| Criterio | Puntos |
|----------|:------:|
| Script ejecuta sin errores y genera la cuadrícula completa | 6% |
| Edificios creados con API directa (`from_pydata`), no con `bpy.ops` | 6% |
| Nombres correctos: `Building_R{row:02d}_C{col:02d}` | 4% |
| Alturas distintas y reproducibles con `random.seed(seed)` | 4% |
| Colección raíz `"City"` con sub-colecciones `"Row_01"`, `"Row_02"`, etc. | 5% |
| Re-ejecución limpia: la segunda ejecución no duplica edificios | 5% |

---

## Calificación Final

| Rango | Nivel |
|-------|-------|
| 90–100% | Sobresaliente |
| 70–89% | Aprobado |
| <70% | Requiere refuerzo |

> Mínimo **70% en cada tipo de evidencia** para aprobar la semana.

---

## Nota sobre ID Blocks Huérfanos

Un script que elimina objetos con `bpy.data.objects.remove(obj)` pero no elimina
la malla correspondiente con `bpy.data.meshes.remove(mesh)` deja datos huérfanos
en `bpy.data`. Se penaliza parcialmente. La función correcta:

```python
mesh = obj.data
bpy.data.objects.remove(obj, do_unlink=True)
if mesh.users == 0:
    bpy.data.meshes.remove(mesh)
```
