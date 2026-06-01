# bpy.data — La Base de Datos Global de Blender

## Objetivos

- Entender qué es un ID block y por qué `bpy.data` es un namespace plano
- Acceder a objetos, mallas, materiales, escenas e imágenes por nombre
- Distinguir `bpy.data.objects["X"]` (KeyError si no existe) vs `.get("X")` (None si no existe)
- Recorrer colecciones de datos con `for`
- Entender la relación de linkeo entre ID blocks

---

## ¿Qué es bpy.data?

`bpy.data` es el **namespace global** de todos los datos del archivo `.blend` actual.
Contiene colecciones de **ID blocks** — los bloques fundamentales de datos de Blender.

![Jerarquía de ID blocks](../0-assets/02-data-hierarchy.svg)

A diferencia de `bpy.context` (que depende de la selección actual), `bpy.data`
siempre contiene todos los datos del archivo, estén o no en la escena activa,
estén o no seleccionados.

```python
import bpy

# bpy.data tiene una colección por cada tipo de ID block
print(type(bpy.data))  # <class 'bpy.types.BlendData'>

# Las colecciones principales
bpy.data.objects     # todos los objetos
bpy.data.meshes      # todas las mallas
bpy.data.materials   # todos los materiales
bpy.data.scenes      # todas las escenas
bpy.data.images      # todas las imágenes
bpy.data.texts       # todos los scripts de texto
bpy.data.collections # todas las colecciones
bpy.data.cameras     # todas las cámaras
bpy.data.lights      # todas las luces
bpy.data.armatures   # todas las armaduras
bpy.data.actions     # todas las acciones de animación
```

---

## ID Blocks — El Concepto Central

Un **ID block** es cualquier recurso de datos de Blender que tiene:
- Un nombre único dentro de su tipo
- Puede ser referenciado (linkeado) desde múltiples lugares
- Se accede globalmente desde `bpy.data`

Los tipos de ID block más importantes:

| Tipo Python | Colección | Qué es |
|-------------|-----------|--------|
| `bpy.types.Object` | `bpy.data.objects` | Objeto en la escena (contenedor) |
| `bpy.types.Mesh` | `bpy.data.meshes` | Datos de geometría (vértices, caras) |
| `bpy.types.Material` | `bpy.data.materials` | Material y shader |
| `bpy.types.Scene` | `bpy.data.scenes` | Escena completa |
| `bpy.types.Image` | `bpy.data.images` | Imagen / textura |
| `bpy.types.Light` | `bpy.data.lights` | Datos de luz (tipo, energía, color) |
| `bpy.types.Camera` | `bpy.data.cameras` | Datos de cámara (focal, FOV) |
| `bpy.types.Armature` | `bpy.data.armatures` | Esqueleto (bones) |

---

## Acceder a un ID Block por Nombre

```python
import bpy

# Acceso directo: lanza KeyError si no existe
cubo = bpy.data.objects["Cube"]
print(cubo.name)    # "Cube"
print(cubo.type)    # "MESH"

# Acceso seguro: devuelve None si no existe
cubo = bpy.data.objects.get("Cube")
if cubo:
    print(f"Encontrado: {cubo.name}")
else:
    print("El objeto 'Cube' no existe en la escena")
```

**Regla**: usa `.get()` cuando no estés seguro de que el objeto existe.
Usa `["nombre"]` cuando el objeto debe existir (y quieres un error claro si no).

---

## La Relación Object → Data

Un `Object` es un contenedor. Sus datos reales (la geometría, la luz, la cámara)
viven en un ID block separado, accesible via `.data`:

```python
import bpy

obj = bpy.data.objects["Cube"]

# obj.data apunta al ID block de la malla
mesh = obj.data
print(type(mesh))           # <class 'bpy.types.Mesh'>
print(mesh.name)            # "Cube" (mismo nombre por defecto)
print(len(mesh.vertices))   # número de vértices
print(len(mesh.polygons))   # número de caras

# Verificar tipo antes de acceder a .data
if obj.type == 'MESH':
    mesh = obj.data
elif obj.type == 'LIGHT':
    light_data = obj.data   # bpy.types.Light
    print(light_data.type)  # 'SUN', 'AREA', 'POINT', 'SPOT'
    print(light_data.energy)
elif obj.type == 'CAMERA':
    cam_data = obj.data     # bpy.types.Camera
    print(cam_data.lens)    # focal length en mm
```

---

## Recorrer Colecciones

```python
import bpy

# Iterar todos los objetos
for obj in bpy.data.objects:
    print(f"{obj.name:25s} | {obj.type}")

# Filtrar por tipo
meshes = [obj for obj in bpy.data.objects if obj.type == 'MESH']
lights = [obj for obj in bpy.data.objects if obj.type == 'LIGHT']

print(f"Meshes en la escena: {len(meshes)}")
print(f"Luces en la escena:  {len(lights)}")

# Iterar materiales
for mat in bpy.data.materials:
    print(f"Material: {mat.name}")

# Iterar escenas
for scene in bpy.data.scenes:
    print(f"Escena: {scene.name} | Objetos: {len(scene.objects)}")
```

---

## Propiedades Clave de bpy.types.Object

```python
import bpy

obj = bpy.data.objects["Cube"]

# Identidad
print(obj.name)               # str
print(obj.type)               # 'MESH', 'LIGHT', 'CAMERA', 'EMPTY', 'ARMATURE', ...

# Transformaciones
print(obj.location)           # Vector(x, y, z)
print(obj.rotation_euler)     # Euler(x, y, z)
print(obj.scale)              # Vector(x, y, z)
print(list(obj.location))     # [0.0, 0.0, 0.0]

# Visibilidad
print(obj.hide_viewport)      # bool
print(obj.hide_render)        # bool

# Materiales (solo meshes)
if obj.type == 'MESH':
    print(f"Materiales: {len(obj.data.materials)}")
    for mat in obj.data.materials:
        if mat:
            print(f"  {mat.name}")
        else:
            print("  (slot vacío)")

# Colección padre
for col in obj.users_collection:
    print(f"  En colección: {col.name}")
```

---

## bpy.data.objects vs scene.objects

Una distinción importante:

```python
import bpy

# bpy.data.objects: TODOS los objetos del .blend file
# (incluye objetos en escenas no activas, objetos huérfanos)
todos = list(bpy.data.objects)

# bpy.context.scene.objects: solo los objetos de la escena activa
en_escena = list(bpy.context.scene.objects)

print(f"Total en bpy.data:    {len(todos)}")
print(f"En escena activa:     {len(en_escena)}")
```

En la mayoría de scripts, querrás `scene.objects` — es más predecible.
Usa `bpy.data.objects` cuando necesites acceder a datos que pueden no estar en ninguna escena.

---

## Checklist de Verificación

- [ ] Entiendo qué es un ID block y por qué `bpy.data` es un namespace plano
- [ ] Puedo acceder a cualquier objeto por nombre con `bpy.data.objects["X"]` y `.get("X")`
- [ ] Sé acceder a la malla de un objeto con `obj.data` y verificar `obj.type == 'MESH'`
- [ ] Puedo recorrer todas las colecciones de `bpy.data` con un bucle `for`
- [ ] Entiendo la diferencia entre `bpy.data.objects` y `scene.objects`
