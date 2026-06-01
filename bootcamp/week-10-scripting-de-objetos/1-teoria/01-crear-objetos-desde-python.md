# Crear Objetos desde Python

## Objetivos

- Dominar los dos métodos de creación de objetos: `bpy.ops` y API directa
- Crear geometría propia con `mesh.from_pydata(verts, edges, faces)`
- Enlazar objetos a la escena correctamente con `collection.objects.link()`
- Eliminar objetos y mallas sin dejar ID blocks huérfanos

---

## Dos Métodos de Creación

![Comparación de métodos](../0-assets/01-dos-formas-de-crear-objetos.svg)

### Método A — bpy.ops (simple, context-dependent)

```python
import bpy

# Crea el objeto, lo hace activo y lo añade a scene.collection automáticamente
bpy.ops.mesh.primitive_cube_add(size=2.0, location=(0, 0, 0))
obj = bpy.context.active_object  # el objeto recién creado es el activo
obj.name = "MiCubo"
```

**Cuándo usarlo**: prototipado rápido, scripts cortos, cuando necesitas
una primitiva estándar sin geometría personalizada.

**Limitaciones**: depende del contexto, va al historial de undo, no permite
crear geometría arbitraria, lento en bucles de muchos objetos.

---

### Método B — API directa (explícita, sin contexto)

```python
import bpy

scene = bpy.context.scene

# 1. Crear el ID block de malla (sin geometría todavía)
mesh = bpy.data.meshes.new("MiCubo_mesh")

# 2. Crear el objeto y vincularlo a la malla
obj = bpy.data.objects.new("MiCubo", mesh)

# 3. Enlazar el objeto a la escena
scene.collection.objects.link(obj)

# 4. Establecer posición
obj.location = (0, 0, 0)
```

**Cuándo usarlo**: pipelines automatizados, creación en bucle, geometría
personalizada, scripts que no deben afectar el historial de undo.

---

## mesh.from_pydata() — Crear Geometría Personalizada

`from_pydata()` construye la geometría de una malla a partir de listas Python.
Es el método más directo para crear formas arbitrarias sin necesitar BMesh.

```python
import bpy

mesh = bpy.data.meshes.new("Triangulo_mesh")
obj  = bpy.data.objects.new("Triangulo", mesh)
bpy.context.scene.collection.objects.link(obj)

# Vértices: lista de tuplas (x, y, z)
verts = [
    (0.0,  0.0, 0.0),   # vértice 0
    (1.0,  0.0, 0.0),   # vértice 1
    (0.5,  1.0, 0.0),   # vértice 2
]

# Aristas: lista de tuplas (i, j) — opcional, [] si no se necesitan explícitas
edges = []

# Caras: lista de tuplas de índices de vértices (3 = triángulo, 4 = quad)
faces = [
    (0, 1, 2),   # triángulo que une los tres vértices
]

mesh.from_pydata(verts, edges, faces)
mesh.update()          # recalcula normales e índices internos
mesh.validate()        # opcional: detecta errores de geometría (devuelve bool)
```

> **Importante**: después de `from_pydata()` siempre llama `mesh.update()`.
> Sin este paso, el mesh existe en memoria pero el viewport no lo muestra.

---

## Crear una Caja Personalizada con from_pydata()

El ejemplo más usado: una caja de dimensiones arbitrarias.

```python
import bpy

def create_box(name: str, w: float, d: float, h: float) -> bpy.types.Object:
    """Crea una caja de ancho w, profundidad d y altura h."""
    mesh = bpy.data.meshes.new(name + "_mesh")
    obj  = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)

    # 8 vértices: base inferior (0-3), base superior (4-7)
    verts = [
        (-w/2, -d/2, 0),   # 0  base inferior
        ( w/2, -d/2, 0),   # 1
        ( w/2,  d/2, 0),   # 2
        (-w/2,  d/2, 0),   # 3
        (-w/2, -d/2, h),   # 4  base superior
        ( w/2, -d/2, h),   # 5
        ( w/2,  d/2, h),   # 6
        (-w/2,  d/2, h),   # 7
    ]

    # 6 caras quad (winding order consistente para normales hacia afuera)
    faces = [
        (0, 1, 2, 3),   # base inferior
        (4, 7, 6, 5),   # tapa superior (orden invertido = normal hacia arriba)
        (0, 4, 5, 1),   # frente
        (2, 6, 7, 3),   # atrás
        (1, 5, 6, 2),   # derecha
        (3, 7, 4, 0),   # izquierda
    ]

    mesh.from_pydata(verts, [], faces)
    mesh.update()
    return obj

# Uso
edificio = create_box("Edificio_01", w=2.0, d=2.0, h=5.0)
edificio.location = (0, 0, 0)
```

---

## Eliminar Objetos sin Dejar Huérfanos

Eliminar solo el `Object` deja la `Mesh` como ID block huérfano (sin usuarios).
Los datos huérfanos se eliminan al cerrar Blender, pero ensucian `bpy.data`.

```python
import bpy

def remove_object(obj: bpy.types.Object) -> None:
    """Elimina el objeto Y su malla si no tiene más usuarios."""
    mesh = obj.data if obj.type == 'MESH' else None

    # Desvincula el objeto de todas las colecciones y lo elimina de bpy.data
    bpy.data.objects.remove(obj, do_unlink=True)

    # Eliminar la malla solo si ya no la usa nadie más
    if mesh is not None and mesh.users == 0:
        bpy.data.meshes.remove(mesh)
```

---

## Limpiar una Colección Completa

Patrón útil antes de regenerar objetos:

```python
import bpy

def clear_collection(col: bpy.types.Collection) -> None:
    """Elimina todos los objetos de la colección y sus mallas huérfanas."""
    for obj in list(col.objects):
        mesh = obj.data if obj.type == 'MESH' else None
        bpy.data.objects.remove(obj, do_unlink=True)
        if mesh and mesh.users == 0:
            bpy.data.meshes.remove(mesh)
```

---

## Checklist de Verificación

- [ ] Puedo crear un objeto con `bpy.data.objects.new()` y vincularlo con `collection.objects.link()`
- [ ] Sé construir geometría con `mesh.from_pydata(verts, [], faces)` y llamar `mesh.update()`
- [ ] Conozco el winding order correcto para que las normales apunten hacia afuera
- [ ] Puedo eliminar un objeto y su malla sin dejar huérfanos usando `mesh.users == 0`
- [ ] Sé cuándo usar el método `bpy.ops` vs el método directo
