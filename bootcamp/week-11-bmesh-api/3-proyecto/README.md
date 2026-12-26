# Proyecto — Semana 11: Terrain Patch

> **Fase 2** — bpy Core: Python en Blender
> Tiempo estimado: **1.5 horas**

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## Descripción

Un script que genera un parche de terreno procedural usando exclusivamente la API
BMesh. El terreno es un grid NxN desplazado verticalmente con una función de
onda senoidal parametrizable, con UVs planares asignadas por loop y un reporte
completo de la malla resultante.

El objetivo es demostrar dominio del ciclo de vida BMesh completo: crear →
deformar vértices → asignar UVs → volcar a objeto → liberar.

---

## Especificaciones

### `create_terrain_grid(bm, segments, size)`

- Usa `bmesh.ops.create_grid()` con `x_segments=segments`, `y_segments=segments`, `size=size/2`
- El grid generado estará centrado en el origen, en el plano XY

### `apply_height_function(bm, frequency, amplitude)`

- Itera todos `bm.verts`
- Aplica: `vert.co.z = sin(vert.co.x * frequency) * cos(vert.co.y * frequency) * amplitude`
- Llama `bm.normal_update()` al terminar

### `apply_planar_uv(bm, size)`

- Obtiene o crea la UV layer con `bm.loops.layers.uv.verify()`
- Para cada face en `bm.faces`, para cada loop en `face.loops`:
  - `u = loop.vert.co.x / size + 0.5`  
  - `v = loop.vert.co.y / size + 0.5`
  - Asigna `loop[uv_layer].uv = (u, v)`

### `print_terrain_report(bm, obj_name)`

- Imprime: nombre, vértices, caras, Z mín, Z máx, manifold (bool), tiene UV (bool)

### `build_terrain(name, segments, size, frequency, amplitude)`

- Llama a `create_terrain_grid()`, `apply_height_function()`, `apply_planar_uv()`
- Vuelca el BMesh a un objeto nuevo en `scene.collection` (Flujo C de week-11)
- Llama `print_terrain_report()` sobre el BMesh antes de liberar
- Llama `bm.free()` siempre, en un bloque `finally`
- Retorna el objeto creado

---

## Ejemplo de Uso

```python
terrain = build_terrain(
    name="Terrain_01",
    segments=20,         # 20×20 = 400 quads
    size=10.0,           # 10m × 10m
    frequency=1.0,       # frecuencia de la onda
    amplitude=1.5,       # altura máxima
)
```

---

## Output Esperado

```
=== TERRAIN PATCH: Terrain_01 ===
  Segmentos: 20×20 | Tamaño: 10.0m
  Vértices:   441  (21×21)
  Caras:      400  (quads)
  Z mínimo:  -1.500 | Z máximo: 1.500
  Manifold:  True
  UV layer:  True (UVMap)
```

---

## Criterios de Éxito

| Criterio | Descripción |
|----------|-------------|
| `bmesh.ops.create_grid()` | El grid se crea con la operación, no con `from_pydata` ni `bpy.ops` |
| Desplazamiento visible | El terreno tiene ondulación al renderizar en Wireframe o Solid |
| UVs asignadas | El UV Editor muestra el grid de UVs en el rango 0-1 |
| Reporte correcto | Verts y faces coinciden con la fórmula `(N+1)²` y `N²` |
| `bm.free()` en `finally` | El BMesh se libera siempre, incluso si hay excepción |

---

## Desafío Extra (opcional)

Añade suavizado con `bmesh.ops.smooth_vert()` sobre los vértices del borde
para que la transición entre terrenos adyacentes sea continua:

```python
# Vértices del borde (con link_faces < 4 en un grid interior)
border_verts = [v for v in bm.verts if len(v.link_faces) < 4]
bmesh.ops.smooth_vert(
    bm,
    verts=border_verts,
    factor=0.5,
    mirror_clip_x=False,
    mirror_clip_y=False,
    mirror_clip_z=False,
    clip_dist=0.0,
    use_axis_x=True,
    use_axis_y=True,
    use_axis_z=True,
)
```
