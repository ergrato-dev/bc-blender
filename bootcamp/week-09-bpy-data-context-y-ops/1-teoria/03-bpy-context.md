# bpy.context — El Estado Actual del Editor

## Objetivos

- Leer el objeto activo y la lista de objetos seleccionados
- Acceder a la escena, el view layer y el modo actual
- Entender por qué `bpy.context` es read-only en muchas propiedades
- Usar `context.temp_override()` para cambiar el contexto de forma segura (Blender 4.0+)

---

## ¿Qué es bpy.context?

`bpy.context` refleja el **estado actual de la interfaz** de Blender en tiempo real.
Cuando seleccionas un objeto diferente, `bpy.context.active_object` cambia.
Cuando cambias de modo, `bpy.context.mode` cambia.

![Los tres módulos de bpy](../0-assets/01-bpy-tres-modulos.svg)

A diferencia de `bpy.data` (que es estático y global), `bpy.context` es dinámico:
su valor depende de lo que esté ocurriendo en la UI en el momento de la lectura.

```python
import bpy

# bpy.context es global, siempre refleja el estado actual
print(type(bpy.context))  # <class 'bpy.types.Context'>
```

---

## Propiedades Fundamentales

### active_object y selected_objects

```python
import bpy

# El objeto activo (contorno naranja en viewport)
# Puede ser None si no hay ningún objeto activo
obj = bpy.context.active_object

if obj is not None:
    print(f"Activo: {obj.name} ({obj.type})")
else:
    print("No hay objeto activo")

# Lista de todos los objetos seleccionados
# Incluye el activo + los que tienen contorno más claro
selected = bpy.context.selected_objects
print(f"Seleccionados: {len(selected)} objetos")
for s in selected:
    print(f"  {s.name}")

# Verificar si un objeto específico está seleccionado
cubo = bpy.data.objects.get("Cube")
if cubo:
    print(f"Cube seleccionado: {cubo.select_get()}")
```

**Diferencia clave:**
- `active_object`: solo uno, puede ser `None`, se accede desde `bpy.context`
- `selected_objects`: lista, puede estar vacía, siempre incluye el activo si hay uno
- `obj.select_get()`: estado de selección individual, se puede leer desde `bpy.data`

---

### scene y view_layer

```python
import bpy

# La escena activa
scene = bpy.context.scene
print(f"Escena: {scene.name}")
print(f"Fotograma actual: {scene.frame_current}")
print(f"FPS: {scene.render.fps}")

# El view layer activo (lo que está visible en el viewport)
view_layer = bpy.context.view_layer
print(f"View Layer: {view_layer.name}")

# Iterar objetos de la escena activa (recomendado sobre bpy.data.objects)
for obj in bpy.context.scene.objects:
    print(f"  {obj.name} | visible: {obj.visible_get()}")
```

---

### mode

```python
import bpy

# El modo actual del viewport activo
# Valores posibles: 'OBJECT', 'EDIT_MESH', 'SCULPT', 'POSE', etc.
print(f"Modo actual: {bpy.context.mode}")

# Verificar modo antes de ejecutar operaciones
if bpy.context.mode == 'OBJECT':
    print("Estamos en Object Mode")
elif bpy.context.mode == 'EDIT_MESH':
    print("Estamos en Edit Mode de una malla")
```

---

## Propiedades del Editor

`bpy.context` también expone el editor activo:

```python
import bpy

# El área activa (donde está el cursor del ratón)
area = bpy.context.area
if area:
    print(f"Tipo de área: {area.type}")
    # 'VIEW_3D', 'TEXT_EDITOR', 'CONSOLE', 'NODE_EDITOR', etc.

# El espacio activo dentro del área
space = bpy.context.space_data
if space and hasattr(space, 'shading'):
    print(f"Modo de viewport: {space.shading.type}")
    # 'WIREFRAME', 'SOLID', 'MATERIAL', 'RENDERED'
```

---

## Lectura vs Escritura

La mayoría de propiedades de `bpy.context` son de **solo lectura** —
no puedes cambiarlas directamente:

```python
# ❌ Esto NO funciona
bpy.context.active_object = bpy.data.objects["Cube"]  # AttributeError

# ✅ Para cambiar el objeto activo, usa la propiedad del view_layer
bpy.context.view_layer.objects.active = bpy.data.objects["Cube"]
```

Para **seleccionar** un objeto:

```python
import bpy

# Primero deseleccionar todo
for obj in bpy.context.scene.objects:
    obj.select_set(False)

# Luego seleccionar el objeto deseado
cubo = bpy.data.objects.get("Cube")
if cubo:
    cubo.select_set(True)
    bpy.context.view_layer.objects.active = cubo
    print(f"Activo ahora: {bpy.context.active_object.name}")
```

---

## context.temp_override() — Blender 4.0+

Algunos operadores requieren que el contexto tenga un objeto activo o un modo específico.
La forma correcta de forzarlo en Blender 4.0+ es `context.temp_override()`:

```python
import bpy

obj = bpy.data.objects.get("Cube")

# ✅ CORRECTO — Blender 4.0+ (temp_override es un context manager)
if obj:
    with bpy.context.temp_override(active_object=obj):
        bpy.ops.object.shade_smooth()

# ❌ INCORRECTO — API antigua, deprecated en Blender 4.0+
# override = {"active_object": obj}
# bpy.ops.object.shade_smooth(override)
```

`temp_override` acepta cualquier clave de `bpy.context` y la sobreescribe
solo durante el bloque `with`. El contexto original se restaura al salir.

---

## Tabla de Propiedades Más Usadas

| Propiedad | Tipo | Descripción |
|-----------|------|-------------|
| `bpy.context.active_object` | `Object` o `None` | Objeto activo |
| `bpy.context.selected_objects` | `list[Object]` | Objetos seleccionados |
| `bpy.context.scene` | `Scene` | Escena activa |
| `bpy.context.view_layer` | `ViewLayer` | View layer activo |
| `bpy.context.mode` | `str` | Modo actual (`'OBJECT'`, `'EDIT_MESH'`, etc.) |
| `bpy.context.area` | `Area` o `None` | Área del editor activo |
| `bpy.context.space_data` | subclase de `Space` | Espacio del editor activo |
| `bpy.context.window` | `Window` | Ventana activa |

---

## Checklist de Verificación

- [ ] Puedo leer el objeto activo con `bpy.context.active_object` y verificar si es `None`
- [ ] Sé iterar los objetos seleccionados con `bpy.context.selected_objects`
- [ ] Puedo cambiar el objeto activo con `bpy.context.view_layer.objects.active = obj`
- [ ] Entiendo que `bpy.context` es dinámico y cambia con la interacción de la UI
- [ ] Sé usar `context.temp_override()` para ejecutar operadores con contexto personalizado
