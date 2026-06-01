# bpy.ops — Operadores y Acciones de la UI

## Objetivos

- Entender qué es un operador y cuándo usar `bpy.ops` vs acceso directo a propiedades
- Ejecutar operadores con parámetros y leer su valor de retorno
- Usar el Info Editor para descubrir el código Python de cualquier acción manual
- Saber cuándo `bpy.ops` requiere `context.temp_override()`

---

## ¿Qué es bpy.ops?

`bpy.ops` contiene todas las funciones que se ejecutan cuando el usuario
**hace click en un botón o usa un atajo de teclado** en Blender.

Cada acción — añadir un objeto, aplicar un modificador, renombrar algo, renderizar —
tiene un operador Python correspondiente.

```python
import bpy

# Estructura: bpy.ops.<modulo>.<operador>(parametros=valor)
bpy.ops.mesh.primitive_cube_add()           # Shift+A > Mesh > Cube
bpy.ops.object.select_all(action='SELECT') # A (seleccionar todo)
bpy.ops.object.delete()                    # X (eliminar)
bpy.ops.render.render()                    # F12
```

---

## Cómo Descubrir Operadores

### Método 1: Info Editor

El **Info Editor** (`Editor Type → Info`) muestra el log de todas las operaciones
recientes de Blender como código Python. Es la forma más directa de aprender la API:

1. Realiza una acción manual en el viewport (ejemplo: añade un cubo con `Shift+A`)
2. Ve al Info Editor
3. Aparece: `bpy.ops.mesh.primitive_cube_add(enter_editmode=False, align='WORLD', location=(0,0,0), scale=(1,1,1))`
4. Copia esa línea a tu script

### Método 2: Python Tooltips

Con `Edit > Preferences > Interface > Developer Extras` activado:
- Hovea sobre cualquier botón → el tooltip muestra el operador Python
- Hovea sobre cualquier campo → muestra la ruta de propiedad

### Método 3: Dir + Tab

```python
>>> bpy.ops.mesh.  # Tab en la consola
# mesh.bisect, mesh.bridge_edge_loops, mesh.delete, mesh.duplicate, ...

>>> bpy.ops.object.  # Tab
# object.bake, object.camera_add, object.convert, object.delete, ...
```

---

## Estructura de los Módulos de bpy.ops

Los operadores están organizados por módulo funcional:

| Módulo | Contenido |
|--------|-----------|
| `bpy.ops.mesh` | Operadores de malla (add primitives, delete, extrude, etc.) |
| `bpy.ops.object` | Operadores de objeto (select, delete, transform, parent, etc.) |
| `bpy.ops.transform` | Transformaciones (translate, rotate, scale, etc.) |
| `bpy.ops.render` | Render (render image, render animation, bake, etc.) |
| `bpy.ops.uv` | UV editing (unwrap, pack islands, etc.) |
| `bpy.ops.material` | Materiales (new, assign, etc.) |
| `bpy.ops.sculpt` | Sculpting |
| `bpy.ops.anim` | Animación (insert keyframe, etc.) |
| `bpy.ops.export_mesh` | Exportar (OBJ, FBX, etc.) |
| `bpy.ops.export_scene` | Exportar escena (glTF, etc.) |

---

## Ejecutar Operadores con Parámetros

```python
import bpy

# Añadir un cubo en una posición específica
bpy.ops.mesh.primitive_cube_add(
    size=2.0,
    location=(1.0, 0.0, 0.5),
    rotation=(0.0, 0.0, 0.785)  # 45° en radianes
)

# Seleccionar todo
bpy.ops.object.select_all(action='SELECT')

# Deseleccionar todo
bpy.ops.object.select_all(action='DESELECT')

# Invertir selección
bpy.ops.object.select_all(action='INVERT')

# Cambiar de modo (requiere objeto activo)
bpy.ops.object.mode_set(mode='EDIT')    # entrar en Edit Mode
bpy.ops.object.mode_set(mode='OBJECT')  # volver a Object Mode

# Aplicar transformaciones
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
```

---

## Valores de Retorno

Los operadores devuelven un `set` con el estado de la ejecución:

```python
import bpy

result = bpy.ops.mesh.primitive_cube_add()
print(result)  # {'FINISHED'}
```

| Valor | Significado |
|-------|-------------|
| `{'FINISHED'}` | Operador ejecutado correctamente |
| `{'CANCELLED'}` | Operador cancelado (contexto incorrecto, user cancel) |
| `{'PASS_THROUGH'}` | El operador no procesó el evento |
| `{'RUNNING_MODAL'}` | Operador modal activo (espera input del usuario) |

```python
# Verificar si un operador tuvo éxito
result = bpy.ops.object.delete()
if 'FINISHED' in result:
    print("Objetos eliminados")
elif 'CANCELLED' in result:
    print("No había objetos para eliminar o faltaba selección")
```

---

## Requisitos de Contexto

Muchos operadores requieren un estado específico de la UI para funcionar:
- Un objeto activo
- Un modo de edición concreto
- Un área de editor específica

Si el contexto no es el correcto, el operador devuelve `{'CANCELLED'}` o lanza
`RuntimeError: Operator bpy.ops.X.y() failed, context is incorrect`.

```python
import bpy

# ❌ Este operador puede fallar si no hay objeto activo en OBJECT mode
bpy.ops.object.shade_smooth()  # RuntimeError si no hay contexto correcto

# ✅ Usar temp_override para garantizar el contexto (Blender 4.0+)
obj = bpy.data.objects.get("Cube")
if obj:
    with bpy.context.temp_override(active_object=obj):
        bpy.ops.object.shade_smooth()
```

---

## Cuándo NO usar bpy.ops

`bpy.ops` **no es siempre la herramienta correcta**. Tiene tres desventajas:

1. **Depende del contexto** — puede fallar si la UI no está en el estado esperado
2. **Pasa por el historial de undo** — es más lento que el acceso directo
3. **Difícil de parametrizar** — algunos operadores no exponen todos sus parámetros

**Regla práctica**: usa acceso directo a propiedades cuando puedas;
usa `bpy.ops` cuando no haya otra forma o cuando la operación sea compleja.

```python
import bpy

# ❌ Innecesariamente lento y frágil:
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.object.select_pattern(pattern="Cube*")

# ✅ Directo y confiable:
for obj in bpy.context.scene.objects:
    obj.select_set(obj.name.startswith("Cube"))

# ─────────────────────────────────────────────

# ❌ Usar bpy.ops para mover un objeto es excesivo:
bpy.ops.transform.translate(value=(1, 0, 0))

# ✅ Acceso directo a la propiedad:
bpy.context.active_object.location.x += 1.0

# ─────────────────────────────────────────────

# ✅ bpy.ops es la herramienta correcta para operaciones complejas:
bpy.ops.mesh.primitive_cube_add()       # crear objeto
bpy.ops.object.convert(target='MESH')  # convertir a malla
bpy.ops.uv.unwrap()                     # hacer UV Unwrap
bpy.ops.object.bake(type='NORMAL')     # bake de normal map
```

---

## Tabla de Operadores Más Usados

| Operación | Operador Python |
|-----------|----------------|
| Añadir cubo | `bpy.ops.mesh.primitive_cube_add(location=(x,y,z))` |
| Añadir esfera UV | `bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16)` |
| Añadir luz | `bpy.ops.object.light_add(type='SUN', location=(x,y,z))` |
| Eliminar objetos | `bpy.ops.object.delete()` (requiere selección) |
| Duplicar | `bpy.ops.object.duplicate()` |
| Aplicar transformaciones | `bpy.ops.object.transform_apply(scale=True)` |
| Shade Smooth | `bpy.ops.object.shade_smooth()` |
| Entrar en Edit Mode | `bpy.ops.object.mode_set(mode='EDIT')` |
| UV Unwrap | `bpy.ops.uv.unwrap(method='ANGLE_BASED')` |
| Bake Normal Map | `bpy.ops.object.bake(type='NORMAL')` |
| Export glTF | `bpy.ops.export_scene.gltf(filepath="//asset.glb")` |

---

## Checklist de Verificación

- [ ] Puedo usar el Info Editor para descubrir el operador Python de cualquier acción manual
- [ ] Sé ejecutar `bpy.ops.mesh.primitive_cube_add()` y otros operadores de primitivas
- [ ] Entiendo los valores de retorno (`FINISHED`, `CANCELLED`) y cómo usarlos
- [ ] Sé cuándo usar acceso directo a propiedades en lugar de `bpy.ops`
- [ ] Puedo usar `context.temp_override()` para garantizar el contexto correcto
