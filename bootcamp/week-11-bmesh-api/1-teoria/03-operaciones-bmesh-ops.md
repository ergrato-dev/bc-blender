# bmesh.ops — Extruir, Biselar y Subdividir

## Objetivos

- Entender la diferencia entre `bmesh.ops` y `bpy.ops`
- Usar `bmesh.ops.extrude_face_region()` con `bmesh.ops.translate()` para extruir
- Aplicar `bmesh.ops.bevel()` para redondear aristas
- Subdividir aristas con `bmesh.ops.subdivide_edges()`
- Leer los resultados que devuelven las operaciones
- Corregir normales con `bmesh.ops.recalc_face_normals()`

---

## bmesh.ops vs bpy.ops

| | `bmesh.ops` | `bpy.ops` |
|-|:-----------:|:---------:|
| Opera sobre | BMesh directamente | La escena + contexto de UI |
| Requiere contexto | No | Sí (modo, selección, área activa) |
| Registra undo | No | Sí |
| Velocidad | Más rápido | Más lento |
| Disponible en | Cualquier flujo BMesh | Object/Edit Mode según operador |

```python
import bmesh

# bmesh.ops siempre opera sobre un bm existente
bm = bmesh.new()
# ... construir o cargar geometría ...
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
bm.free()
```

---

## bmesh.ops.create_grid() — Crear una Cuadrícula

```python
import bpy, bmesh

bm = bmesh.new()

# Crea un grid en el plano XY centrado en el origen
# x_segments, y_segments: divisiones por eje (resultado: (x+1)*(y+1) verts)
# size: mitad del lado (grid total = size*2 × size*2)
result = bmesh.ops.create_grid(
    bm,
    x_segments=4,      # 4 divisiones en X → 5 verts de ancho
    y_segments=4,      # 4 divisiones en Y → 5 verts de alto
    size=1.0,          # va de -1 a +1 en X e Y
    calc_uvs=True,     # genera capa UV automáticamente
)
# result["verts"] → lista de BMVert del grid

mesh = bpy.data.meshes.new("Grid_mesh")
obj  = bpy.data.objects.new("Grid", mesh)
bpy.context.scene.collection.objects.link(obj)
bm.to_mesh(mesh)
bm.free()
mesh.update()
```

---

## bmesh.ops.extrude_face_region() + translate()

Extruir en BMesh es una operación en dos pasos:
1. **extrude_face_region**: duplica las caras y crea la geometría lateral
2. **translate**: mueve la nueva geometría al destino

```python
import bpy, bmesh, mathutils

bm = bmesh.new()

# Crear una cara base (quad)
v1 = bm.verts.new((-0.5, -0.5, 0.0))
v2 = bm.verts.new(( 0.5, -0.5, 0.0))
v3 = bm.verts.new(( 0.5,  0.5, 0.0))
v4 = bm.verts.new((-0.5,  0.5, 0.0))
bm.faces.new([v1, v2, v3, v4])
bm.normal_update()

# 1. Extruir las caras seleccionadas (o todas)
ret = bmesh.ops.extrude_face_region(bm, geom=bm.faces[:])

# 2. Mover la nueva geometría hacia arriba
# ret["geom"] contiene la geometría extruida (verts + aristas + caras nuevas)
nuevos_verts = [g for g in ret["geom"] if isinstance(g, bmesh.types.BMVert)]
bmesh.ops.translate(
    bm,
    verts=nuevos_verts,
    vec=mathutils.Vector((0.0, 0.0, 2.0)),   # extruir 2 unidades en Z
)

# Convertir a malla
mesh = bpy.data.meshes.new("Columna_mesh")
obj  = bpy.data.objects.new("Columna", mesh)
bpy.context.scene.collection.objects.link(obj)
bm.to_mesh(mesh)
bm.free()
mesh.update()
```

> `ret["geom"]` mezcla verts, edges y faces. Filtra por tipo con `isinstance()`.

---

## bmesh.ops.bevel() — Biselar Aristas o Vértices

```python
import bpy, bmesh

bm = bmesh.new()
bm.from_mesh(bpy.data.objects["Columna"].data)

# Biselar las aristas del objeto
bmesh.ops.bevel(
    bm,
    geom=bm.edges[:],      # aristas a biselar (todas en este caso)
    offset=0.1,            # anchura del bisel en unidades de escena
    offset_type='OFFSET',  # 'OFFSET', 'WIDTH', 'DEPTH', 'PERCENT'
    segments=2,            # número de cortes del bisel
    profile=0.5,           # perfil del bisel (0=plano, 1=redondeado)
    affect='EDGES',        # 'EDGES' o 'VERTICES'
    clamp_overlap=True,    # evita que biseles se solapen en aristas pequeñas
)

bm.to_mesh(bpy.data.objects["Columna"].data)
bpy.data.objects["Columna"].data.update()
bm.free()
```

---

## bmesh.ops.subdivide_edges() — Subdividir Aristas

```python
import bpy, bmesh

bm = bmesh.new()
bm.from_mesh(bpy.context.active_object.data)

# Subdividir todas las aristas una vez
bmesh.ops.subdivide_edges(
    bm,
    edges=bm.edges[:],
    cuts=1,               # número de cortes por arista
    smooth=0.0,           # suavizado (0=sin suavizado, 1=Catmull-Rom)
    use_grid_fill=True,   # rellenar caras quads automáticamente
)

bm.to_mesh(bpy.context.active_object.data)
bpy.context.active_object.data.update()
bm.free()
```

---

## bmesh.ops.inset_individual() — Inset de Caras

```python
import bpy, bmesh

bm = bmesh.new()
bm.from_mesh(bpy.context.active_object.data)

# Inset individual de cada cara (crea una cara interior y un borde)
bmesh.ops.inset_individual(
    bm,
    faces=bm.faces[:],
    thickness=0.1,         # grosor del inset
    depth=0.0,             # profundidad (0 = plano)
    use_even_offset=True,
)

bm.to_mesh(bpy.context.active_object.data)
bpy.context.active_object.data.update()
bm.free()
```

---

## bmesh.ops.recalc_face_normals() — Corregir Normales

Cuando construyes geometría manualmente, las normales pueden quedar inconsistentes.
Esta operación las recalcula para que apunten hacia afuera:

```python
import bmesh

bm = bmesh.new()
# ... construir geometría ...

# Recalcular normales en base a la geometría (no a selección)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])

# Alternativamente, usando el método del BMesh:
bm.normal_update()
```

---

## bmesh.ops.remove_doubles() — Fusionar Vértices Coincidentes

```python
bmesh.ops.remove_doubles(
    bm,
    verts=bm.verts[:],
    dist=0.0001,    # distancia máxima para fusionar vértices
)
```

---

## Tabla de Referencia de bmesh.ops

| Operación | Función | Parámetros clave |
|-----------|---------|-----------------|
| Crear grid | `create_grid(bm, x_segments, y_segments, size)` | `calc_uvs` |
| Crear esfera | `create_uvsphere(bm, u_segments, v_segments, radius)` | — |
| Extruir caras | `extrude_face_region(bm, geom)` | devuelve `{"geom": [...]}` |
| Mover (en BMesh) | `translate(bm, verts, vec)` | `vec`: mathutils.Vector |
| Biselar | `bevel(bm, geom, offset, segments)` | `affect`, `profile` |
| Subdividir | `subdivide_edges(bm, edges, cuts)` | `smooth`, `use_grid_fill` |
| Inset | `inset_individual(bm, faces, thickness)` | `depth` |
| Recalc normales | `recalc_face_normals(bm, faces)` | — |
| Fusionar verts | `remove_doubles(bm, verts, dist)` | — |

---

## Checklist de Verificación

- [ ] Entiendo que `bmesh.ops` no requiere contexto de UI ni registra en undo
- [ ] Puedo extruir con `extrude_face_region()` + `translate()` y leer el resultado de `ret["geom"]`
- [ ] Sé usar `bevel()` con `segments` y `profile` para controlar el redondeo
- [ ] Puedo corregir normales con `recalc_face_normals()` o `bm.normal_update()`
- [ ] Entiendo por qué el resultado de `extrude_face_region` mezcla tipos y cómo filtrarlos
