# Colecciones y Jerarquía de Escena

## Objetivos

- Entender la diferencia entre colecciones, la jerarquía de objetos (parent/child) y las escenas
- Crear colecciones y anidarlas con `collection.children.link()`
- Vincular y desvincular objetos de colecciones
- Saber dónde viven los objetos recién creados y cómo moverlos a la colección correcta

---

## ¿Qué es una Colección?

Una colección es un contenedor organizativo de objetos. Es el equivalente Python
de las "carpetas" del Outliner de Blender. Los objetos pueden pertenecer a varias
colecciones a la vez (multi-linkeo).

![Jerarquía de colecciones](../0-assets/02-jerarquia-de-colecciones.svg)

```python
import bpy

# La colección raíz de la escena activa (siempre existe)
master = bpy.context.scene.collection
print(type(master))    # <class 'bpy.types.Collection'>
print(master.name)     # "Scene Collection" (o similar según versión)

# Acceder a una colección por nombre
col = bpy.data.collections.get("City")
if col:
    print(f"Colección 'City' tiene {len(col.objects)} objetos directos")
```

---

## Crear y Anidar Colecciones

```python
import bpy

scene = bpy.context.scene

# 1. Crear una colección nueva
city_col = bpy.data.collections.new("City")

# 2. Enlazarla a la escena (sin este paso no aparece en el Outliner)
scene.collection.children.link(city_col)

# 3. Crear una sub-colección
row_col = bpy.data.collections.new("Row_01")

# 4. Anidarla dentro de city_col (no en scene.collection directamente)
city_col.children.link(row_col)

# Verificar la estructura
print("Hijos de scene.collection:")
for child in scene.collection.children:
    print(f"  {child.name}")
    for subchild in child.children:
        print(f"    {subchild.name}")
```

---

## Vincular y Desvincular Objetos

```python
import bpy

# Crear una colección y vincularla a la escena
col = bpy.data.collections.new("MiColeccion")
bpy.context.scene.collection.children.link(col)

# Crear un objeto y vincularlo directamente a esa colección
mesh = bpy.data.meshes.new("Cubo_mesh")
obj  = bpy.data.objects.new("Cubo", mesh)
col.objects.link(obj)   # obj pertenece a "MiColeccion"

# ──────────────────────────────────────────────────────────────
# IMPORTANTE: cuando creas un objeto con bpy.data.objects.new()
# NO está vinculado a NINGUNA colección hasta que llames a .link().
# Debe pertenecer al menos a scene.collection para verse en el viewport.
# ──────────────────────────────────────────────────────────────

# Mover un objeto de scene.collection a una colección específica
existing_obj = bpy.data.objects.get("Cube")
if existing_obj:
    # Desvincular del master collection
    bpy.context.scene.collection.objects.unlink(existing_obj)
    # Vincular a la nueva colección
    col.objects.link(existing_obj)

# Verificar a qué colecciones pertenece un objeto
for c in obj.users_collection:
    print(f"'{obj.name}' está en: {c.name}")
```

---

## Patrón: Crear o Reutilizar una Colección

En scripts que se re-ejecutan, necesitas decidir si limpiar o reutilizar:

```python
import bpy

def get_or_create_collection(
    name: str,
    parent: bpy.types.Collection,
) -> bpy.types.Collection:
    """Retorna la colección existente o crea una nueva bajo parent."""
    col = bpy.data.collections.get(name)
    if col is None:
        col = bpy.data.collections.new(name)
        parent.children.link(col)
    return col
```

---

## Patrón: Limpiar y Recrear una Colección

Cuando el script debe regenerar contenido desde cero:

```python
import bpy

def reset_collection(
    name: str,
    parent: bpy.types.Collection,
) -> bpy.types.Collection:
    """Elimina la colección y todo su contenido, luego la recrea."""
    old = bpy.data.collections.get(name)
    if old:
        # Eliminar objetos y sus mallas
        for obj in list(old.objects):
            mesh = obj.data if obj.type == 'MESH' else None
            bpy.data.objects.remove(obj, do_unlink=True)
            if mesh and mesh.users == 0:
                bpy.data.meshes.remove(mesh)
        # Eliminar sub-colecciones recursivamente (simplificado)
        for child in list(old.children):
            bpy.data.collections.remove(child)
        bpy.data.collections.remove(old)

    new_col = bpy.data.collections.new(name)
    parent.children.link(new_col)
    return new_col
```

---

## Visibilidad de Colecciones

```python
import bpy

col = bpy.data.collections.get("City")
if col:
    # Ocultar toda la colección en viewport (equivalente a ojo en Outliner)
    col.hide_viewport = True

    # Ocultar en render
    col.hide_render = True

    # Ocultar por view layer (más granular)
    view_layer = bpy.context.view_layer
    layer_col = view_layer.layer_collection.children.get(col.name)
    if layer_col:
        layer_col.hide_viewport = True
```

---

## Resumen: scene.collection vs bpy.data.collections

| | `scene.collection` | `bpy.data.collections` |
|-|:------------------:|:----------------------:|
| Qué es | La colección raíz de la escena activa | Todas las colecciones del .blend |
| Tipo | `bpy.types.Collection` | `BlendDataCollections` |
| Acceso | `bpy.context.scene.collection` | `bpy.data.collections["Name"]` |
| Incluye | Solo la raíz | Todas, incluso las no enlazadas a ninguna escena |

---

## Checklist de Verificación

- [ ] Puedo crear una colección con `bpy.data.collections.new("Nombre")` y enlazarla a la escena
- [ ] Sé anidar colecciones con `parent_col.children.link(child_col)`
- [ ] Puedo vincular y desvincular objetos de colecciones con `.objects.link()` y `.objects.unlink()`
- [ ] Entiendo por qué un objeto creado con `objects.new()` debe ser explícitamente enlazado para aparecer en el viewport
- [ ] Sé verificar a qué colecciones pertenece un objeto con `obj.users_collection`
