# Recursos — Semana 10

## Documentación Oficial de Blender

- **bpy.types.Object** — propiedades completas de un objeto
  `https://docs.blender.org/api/current/bpy.types.Object.html`

- **bpy.types.Mesh** — propiedades de una malla (vertices, polygons, uv_layers)
  `https://docs.blender.org/api/current/bpy.types.Mesh.html`

- **Mesh.from_pydata()** — crear geometría a partir de listas Python
  `https://docs.blender.org/api/current/bpy.types.Mesh.html#bpy.types.Mesh.from_pydata`

- **bpy.types.Collection** — colecciones, children, objects
  `https://docs.blender.org/api/current/bpy.types.Collection.html`

- **mathutils** — módulo de matemáticas 3D
  `https://docs.blender.org/api/current/mathutils.html`

- **mathutils.Vector** — operaciones con vectores
  `https://docs.blender.org/api/current/mathutils.html#mathutils.Vector`

- **mathutils.Euler** — rotaciones Euler
  `https://docs.blender.org/api/current/mathutils.html#mathutils.Euler`

---

## Atajos de bpy.data para Objetos

```python
import bpy, math, mathutils

# ── Crear objeto con geometría mínima ────────────────────────
def quick_box(name: str, w: float = 1, d: float = 1, h: float = 1,
              loc: tuple = (0, 0, 0)) -> bpy.types.Object:
    m = bpy.data.meshes.new(name + "_mesh")
    o = bpy.data.objects.new(name, m)
    bpy.context.scene.collection.objects.link(o)
    o.location = loc
    v = [(-w/2,-d/2,0),(w/2,-d/2,0),(w/2,d/2,0),(-w/2,d/2,0),
         (-w/2,-d/2,h),(w/2,-d/2,h),(w/2,d/2,h),(-w/2,d/2,h)]
    f = [(0,1,2,3),(4,7,6,5),(0,4,5,1),(2,6,7,3),(1,5,6,2),(3,7,4,0)]
    m.from_pydata(v, [], f)
    m.update()
    return o


# ── Eliminar un objeto y su malla ────────────────────────────
def remove_obj(obj: bpy.types.Object) -> None:
    mesh = obj.data if obj.type == 'MESH' else None
    bpy.data.objects.remove(obj, do_unlink=True)
    if mesh and mesh.users == 0:
        bpy.data.meshes.remove(mesh)


# ── Crear o reutilizar colección ─────────────────────────────
def get_or_create_col(name: str,
                      parent: bpy.types.Collection) -> bpy.types.Collection:
    col = bpy.data.collections.get(name)
    if col is None:
        col = bpy.data.collections.new(name)
        parent.children.link(col)
    return col


# ── Rotación en grados (más legible) ─────────────────────────
def set_rotation_deg(obj: bpy.types.Object,
                     x: float = 0, y: float = 0, z: float = 0) -> None:
    obj.rotation_euler = (
        math.radians(x),
        math.radians(y),
        math.radians(z),
    )


# ── Leer transformación global de un objeto ──────────────────
def global_transform(obj: bpy.types.Object) -> tuple:
    loc, rot, scale = obj.matrix_world.decompose()
    return list(loc), rot.to_euler(), list(scale)


# ── Verificar estructura de colecciones ──────────────────────
def print_collection_tree(col: bpy.types.Collection,
                          indent: int = 0) -> None:
    prefix = "  " * indent
    n_objs = len(col.objects)
    print(f"{prefix}{col.name}/ ({n_objs} objetos directos)")
    for child in col.children:
        print_collection_tree(child, indent + 1)
    for obj in col.objects:
        print(f"{prefix}  - {obj.name}")
```

---

## Convenciones de Nombres (Recordatorio CLAUDE.md)

```python
# Objetos y mallas: siempre con sufijo _mesh para las mallas
"Building_R01_C03"       # objeto
"Building_R01_C03_mesh"  # malla (obj.data.name)

# Colecciones: PascalCase o descriptivo
"City"
"Row_01"
"Characters"
"ProceduralAssets"
```

---

## Lecturas Complementarias

- **Blender Python API: Creating Meshes** — `https://docs.blender.org/api/current/info_tips_and_tricks.html#use-from-pydata`
- **CG Cookie: Blender Python Tutorial** — scripting de objetos procedurales
- **Blender Artists: Python & Scripting** — foro oficial con ejemplos avanzados
