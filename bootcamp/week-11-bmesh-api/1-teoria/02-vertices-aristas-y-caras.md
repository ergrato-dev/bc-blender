# Vértices, Aristas y Caras — Iteración y Modificación

## Objetivos

- Iterar `bm.verts`, `bm.edges` y `bm.faces` y leer sus propiedades
- Modificar posiciones de vértices con `vert.co`
- Usar la conectividad: `vert.link_edges`, `vert.link_faces`, `face.verts`, `edge.link_faces`
- Crear nuevos elementos con `bm.verts.new()`, `bm.edges.new()`, `bm.faces.new()`
- Recalcular normales con `bm.normal_update()`

---

## La Estructura de BMesh

![Estructura topológica de BMesh](../0-assets/02-bmesh-estructura-topologica.svg)

BMesh tiene tres secuencias principales de elementos:

| Secuencia | Tipo de elemento | Acceso |
|-----------|-----------------|--------|
| `bm.verts` | `BMVert` | iterar o índice (con `ensure_lookup_table`) |
| `bm.edges` | `BMEdge` | iterar o índice |
| `bm.faces` | `BMFace` | iterar o índice |

---

## BMVert — Vértice

```python
import bpy, bmesh, mathutils

bm = bmesh.new()
bm.from_mesh(bpy.context.active_object.data)

for vert in bm.verts:
    # Posición en espacio local del objeto
    print(f"Vértice {vert.index}: {list(vert.co)}")

    # Normal del vértice (promedio de normales de las caras adyacentes)
    print(f"  Normal: {list(vert.normal)}")

    # Estado
    print(f"  Seleccionado: {vert.select}")
    print(f"  Oculto:       {vert.hide}")

    # Conectividad
    print(f"  Aristas conectadas: {len(vert.link_edges)}")
    print(f"  Caras conectadas:   {len(vert.link_faces)}")

bm.free()
```

### Modificar la posición de un vértice

```python
for vert in bm.verts:
    # vert.co es un mathutils.Vector — puede modificarse directamente
    vert.co.z += 0.5        # elevar en Z
    vert.co *= 2.0          # escalar desde el origen
    vert.co = (0.0, 0.0, 0.0)  # mover al origen

# Después de modificar posiciones, actualizar normales
bm.normal_update()
```

---

## BMEdge — Arista

```python
for edge in bm.edges:
    # Los dos vértices de la arista
    v1, v2 = edge.verts
    print(f"Arista {edge.index}: ({list(v1.co)}) → ({list(v2.co)})")

    # Longitud
    print(f"  Longitud: {edge.calc_length():.4f}")

    # Propiedades topológicas
    print(f"  Manifold:  {edge.is_manifold}")    # True = exactamente 2 caras adyacentes
    print(f"  Boundary:  {edge.is_boundary}")    # True = bordes sin cara adyacente
    print(f"  Contiguous: {edge.is_contiguous}") # True = mismo winding en ambas caras

    # Caras adyacentes a esta arista
    print(f"  Caras: {len(edge.link_faces)}")
```

---

## BMFace — Cara

```python
import math

for face in bm.faces:
    # Índice y tipo
    n_verts = len(face.verts)
    tipo = {3: "triángulo", 4: "quad"}.get(n_verts, f"n-gon({n_verts})")
    print(f"Cara {face.index}: {tipo}")

    # Propiedades geométricas
    print(f"  Área:       {face.calc_area():.4f}")
    print(f"  Perímetro:  {face.calc_perimeter():.4f}")
    print(f"  Normal:     {list(face.normal)}")
    print(f"  Centro:     {list(face.calc_center_median())}")

    # Estado
    print(f"  Seleccionada: {face.select}")

    # Vértices de la cara (en winding order)
    for v in face.verts:
        print(f"    v{v.index}: {list(v.co)}")

    # Loops (uno por vértice de la cara — necesario para UVs)
    for loop in face.loops:
        print(f"    loop: vert {loop.vert.index}")
```

---

## Análisis de Malla con BMesh

Patrón completo para analizar la topología de cualquier malla:

```python
import bpy, bmesh

def analyze_mesh(obj: bpy.types.Object) -> dict:
    """Retorna estadísticas topológicas de la malla del objeto."""
    if obj.type != 'MESH':
        return {}

    bm = bmesh.new()
    bm.from_mesh(obj.data)

    n_verts = len(bm.verts)
    n_edges = len(bm.edges)
    n_faces = len(bm.faces)

    tris  = sum(1 for f in bm.faces if len(f.verts) == 3)
    quads = sum(1 for f in bm.faces if len(f.verts) == 4)
    ngons = sum(1 for f in bm.faces if len(f.verts) > 4)

    non_manifold_edges = sum(1 for e in bm.edges if not e.is_manifold)
    boundary_edges     = sum(1 for e in bm.edges if e.is_boundary)

    avg_edge_len = (sum(e.calc_length() for e in bm.edges) / n_edges
                   if n_edges > 0 else 0.0)

    z_coords = [v.co.z for v in bm.verts]
    z_min = min(z_coords) if z_coords else 0.0
    z_max = max(z_coords) if z_coords else 0.0

    bm.free()

    return {
        "verts": n_verts, "edges": n_edges, "faces": n_faces,
        "tris": tris, "quads": quads, "ngons": ngons,
        "non_manifold_edges": non_manifold_edges,
        "boundary_edges": boundary_edges,
        "avg_edge_length": avg_edge_len,
        "z_min": z_min, "z_max": z_max,
    }
```

---

## Crear Nuevos Elementos

```python
import bpy, bmesh

bm = bmesh.new()

# Nuevos vértices
v1 = bm.verts.new((0.0, 0.0, 0.0))
v2 = bm.verts.new((1.0, 0.0, 0.0))
v3 = bm.verts.new((0.5, 1.0, 0.0))
v4 = bm.verts.new((0.5, 0.5, 1.0))   # vértice superior

# Nueva arista (opcional si las faces la crean implícitamente)
e12 = bm.edges.new((v1, v2))

# Nueva cara (quad o triángulo — orden importa para la normal)
f_base   = bm.faces.new([v1, v2, v3])           # triángulo base
f_lado_1 = bm.faces.new([v1, v2, v4])           # cara lateral
f_lado_2 = bm.faces.new([v2, v3, v4])
f_lado_3 = bm.faces.new([v3, v1, v4])

# Recalcular normales para que apunten hacia afuera
bm.normal_update()

# Volcar a malla de Blender
mesh = bpy.data.meshes.new("Piramide_mesh")
bm.to_mesh(mesh)
bm.free()

obj = bpy.data.objects.new("Piramide", mesh)
bpy.context.scene.collection.objects.link(obj)
mesh.update()
```

---

## Checklist de Verificación

- [ ] Puedo iterar `bm.verts`, `bm.edges` y `bm.faces` e imprimir sus propiedades
- [ ] Sé modificar `vert.co` y llamar `bm.normal_update()` para actualizar normales
- [ ] Puedo leer `edge.calc_length()`, `edge.is_manifold` y `face.calc_area()`
- [ ] Entiendo la conectividad: `vert.link_edges`, `face.verts`, `edge.link_faces`
- [ ] Puedo crear nuevos vértices y caras con `bm.verts.new()` y `bm.faces.new()`
