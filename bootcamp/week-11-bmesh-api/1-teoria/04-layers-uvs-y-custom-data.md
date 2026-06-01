# Layers, UVs y Datos Personalizados por Loop

## Objetivos

- Entender por qué las UVs en BMesh se acceden por loop y no por vértice
- Crear y asignar coordenadas UV con `bm.loops.layers.uv`
- Acceder a vertex colors con `bm.loops.layers.color`
- Crear y usar float layers personalizados en vértices

---

## ¿Por Qué Loops y No Vértices?

Un **loop** es la relación entre un vértice y la cara que lo contiene.
Un vértice puede pertenecer a múltiples caras, y en cada cara puede tener
una coordenada UV diferente (por ejemplo, en la esquina de un seam de UV).

```
Cara A       Cara B
  v1           v1
 /    \       /    \
v2 -- v3     v3 -- v4

v3 en cara A puede tener UV=(0.5, 0.5)
v3 en cara B puede tener UV=(0.0, 1.0)

→ La UV no pertenece al vértice, pertenece al par (vértice, cara) = loop
```

Por eso BMesh almacena UVs en `bm.loops.layers.uv`, accesible por loop dentro de cada cara.

---

## Acceder y Crear UV Layers

```python
import bpy, bmesh

bm = bmesh.new()
bm.from_mesh(bpy.context.active_object.data)

# Verificar si ya existe una UV layer, o crearla
# bm.loops.layers.uv.verify() devuelve la layer existente o crea una nueva
uv_layer = bm.loops.layers.uv.verify()

# Ver todas las UV layers
for layer in bm.loops.layers.uv.values():
    print(f"UV layer: {layer.name}")

# Crear una nueva layer con nombre específico
# (si ya existe una con ese nombre, devuelve la existente)
uv_layer_2 = bm.loops.layers.uv.new("LightmapUV")

bm.free()
```

---

## Leer y Escribir Coordenadas UV

```python
import bpy, bmesh

bm = bmesh.new()
bm.from_mesh(bpy.context.active_object.data)
uv_layer = bm.loops.layers.uv.verify()

# Leer UVs
for face in bm.faces:
    for loop in face.loops:
        uv = loop[uv_layer].uv   # mathutils.Vector(2D)
        print(f"  Face {face.index}, vert {loop.vert.index}: UV={uv.x:.3f},{uv.y:.3f}")

# Escribir UVs (proyección planar simple basada en X, Y del vértice)
for face in bm.faces:
    for loop in face.loops:
        co = loop.vert.co
        # Proyección planar: mapear X,Y del espacio 3D al espacio UV
        loop[uv_layer].uv.x = co.x * 0.5 + 0.5
        loop[uv_layer].uv.y = co.y * 0.5 + 0.5

bm.to_mesh(bpy.context.active_object.data)
bpy.context.active_object.data.update()
bm.free()
```

---

## UV Planar desde Bounding Box

Patrón más robusto: normalizar las UVs según el bounding box del objeto.

```python
import bpy, bmesh

def apply_planar_uv(bm: bmesh.types.BMesh, axis: str = 'XY') -> None:
    """
    Asigna UVs planares normalizadas al espacio 0-1.
    axis: 'XY', 'XZ' o 'YZ' según la cara de proyección.
    """
    uv_layer = bm.loops.layers.uv.verify()

    # Calcular el bounding box
    all_co = [v.co for v in bm.verts]
    min_x = min(v.x for v in all_co)
    max_x = max(v.x for v in all_co)
    min_y = min(v.y for v in all_co)
    max_y = max(v.y for v in all_co)
    min_z = min(v.z for v in all_co)
    max_z = max(v.z for v in all_co)

    def normalize(val: float, vmin: float, vmax: float) -> float:
        r = vmax - vmin
        return (val - vmin) / r if r > 1e-6 else 0.5

    for face in bm.faces:
        for loop in face.loops:
            co = loop.vert.co
            if axis == 'XY':
                u = normalize(co.x, min_x, max_x)
                v = normalize(co.y, min_y, max_y)
            elif axis == 'XZ':
                u = normalize(co.x, min_x, max_x)
                v = normalize(co.z, min_z, max_z)
            else:  # YZ
                u = normalize(co.y, min_y, max_y)
                v = normalize(co.z, min_z, max_z)
            loop[uv_layer].uv = (u, v)
```

---

## Vertex Colors

Disponibles en versiones recientes de Blender como color attributes:

```python
import bpy, bmesh

bm = bmesh.new()
bm.from_mesh(bpy.context.active_object.data)

# Crear o acceder a una capa de color
color_layer = bm.loops.layers.color.new("Col")

for face in bm.faces:
    for loop in face.loops:
        # Color RGBA normalizado (0.0–1.0)
        loop[color_layer] = (1.0, 0.5, 0.0, 1.0)   # naranja

bm.to_mesh(bpy.context.active_object.data)
bpy.context.active_object.data.update()
bm.free()
```

---

## Float Layers en Vértices

Para datos numéricos personalizados por vértice (pesos, alturas, etc.):

```python
import bpy, bmesh, math

bm = bmesh.new()
bm.from_mesh(bpy.context.active_object.data)

# Crear una capa float en vértices
weight_layer = bm.verts.layers.float.new("height_weight")

for vert in bm.verts:
    # Almacenar la altura normalizada como dato personalizado
    vert[weight_layer] = vert.co.z   # valor arbitrario

bm.to_mesh(bpy.context.active_object.data)
bpy.context.active_object.data.update()
bm.free()
```

---

## Resumen del Sistema de Layers

| Capa | Acceso | Tipo por elemento | Uso |
|------|--------|------------------|-----|
| UV | `bm.loops.layers.uv` | `Vector` 2D (por loop) | Coordenadas de textura |
| Color | `bm.loops.layers.color` | Tupla RGBA (por loop) | Vertex painting |
| Float (vert) | `bm.verts.layers.float` | `float` (por vértice) | Pesos, alturas custom |
| Int (vert) | `bm.verts.layers.int` | `int` (por vértice) | IDs, grupos custom |
| Float (face) | `bm.faces.layers.float` | `float` (por cara) | Datos por polígono |

---

## Checklist de Verificación

- [ ] Entiendo por qué las UVs pertenecen a los loops y no a los vértices
- [ ] Puedo crear una UV layer con `bm.loops.layers.uv.verify()` o `.new()`
- [ ] Sé iterar `face.loops` y asignar `loop[uv_layer].uv = (u, v)`
- [ ] Conozco el patrón de proyección planar para asignar UVs programáticamente
- [ ] Sé crear float layers en vértices para datos personalizados
