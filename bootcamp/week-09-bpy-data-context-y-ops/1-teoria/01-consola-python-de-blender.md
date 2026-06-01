# La Consola Python de Blender y el Script Editor

## Objetivos

- Activar los tooltips de Python para encontrar el código de cualquier acción de la UI
- Usar la consola interactiva para probar expresiones en tiempo real
- Escribir y ejecutar scripts desde el Script Editor
- Usar `dir()`, `type()` y `help()` para explorar la API de `bpy`

---

## Python en Blender

Blender expone toda su funcionalidad a través del módulo `bpy` (Blender Python).
Hay dos formas de ejecutar Python en Blender:

| Herramienta | Para qué |
|-------------|---------|
| **Python Console** | Exploración interactiva, probar expresiones, autocompletar |
| **Script Editor (Text Editor)** | Escribir y ejecutar scripts completos, guardar el código |

Ambas comparten el mismo intérprete Python y tienen acceso a `bpy`.

---

## Activar el Workspace de Scripting

Blender incluye un workspace dedicado a Python:

```
Header principal → Workspaces (fila de pestañas) → Scripting
```

Este workspace abre automáticamente:
- Un **3D Viewport** (para ver el resultado de los scripts)
- Un **Script Editor** (editor de texto con ejecución)
- Una **Python Console** (consola interactiva)
- Un **Info Editor** (muestra el historial de operaciones Python)

---

## Python Console — Exploración Interactiva

La consola de Python es el REPL (Read-Eval-Print Loop) de Blender.
Úsala para explorar, probar expresiones y entender la API.

### Abrir la consola

```
Editor Type (header izquierda del editor) → Python Console
```

O desde el workspace Scripting: ya está abierta en el panel inferior.

### Autocomplete

`Tab` activa el autocompletado. Escribe `bpy.` y pulsa `Tab` para ver todos los submodulos.

```python
>>> bpy.          # Tab → muestra: app, context, data, msgbus, ops, path, props, types, utils
>>> bpy.data.     # Tab → muestra: actions, armatures, brushes, cameras, collections, ...
>>> bpy.data.objects[  # Tab → autoompleta con los nombres de los objetos actuales
```

### Variables especiales de la consola

La consola de Blender tiene variables precargadas:

```python
>>> C   # shortcut para bpy.context
>>> D   # shortcut para bpy.data
```

Úsalas solo en la consola interactiva — en scripts siempre usa `bpy.context` y `bpy.data`.

---

## Script Editor — Scripts Completos

El Script Editor es un editor de texto con botón de ejecución.
Los scripts se guardan dentro del archivo `.blend` (o pueden vincularse externamente).

### Crear un nuevo script

```
Editor Type → Text Editor
Text (header) → New   (o Ctrl+N dentro del editor)
```

Aparece un editor vacío. Escribe el script y ejecútalo con el botón **▶ Run Script**
o con `Alt+P` (con el cursor dentro del editor).

### Script mínimo de prueba

```python
import bpy

# Imprimir todos los objetos de la escena
for obj in bpy.data.objects:
    print(obj.name, obj.type)
```

El output aparece en:
1. La **System Console** del sistema operativo (Terminal → `./blender` en Linux/macOS)
2. O en el **Info Editor** (versiones recientes muestran el output del último script)

> En Windows: `Window > Toggle System Console` para ver el output de `print()`.
> En Linux/macOS: ejecuta Blender desde terminal para ver la salida estándar.

---

## Tooltips de Python — Encontrar Cualquier Operación

Esta es la herramienta más poderosa para aprender la API de `bpy`.

### Activar Developer Extras

```
Edit > Preferences > Interface > Developer Extras ✅
```

Con esto activado, hovear sobre cualquier botón o campo de la UI muestra
el **operador Python** o la **ruta de propiedad** en el tooltip.

### Ejemplos

| Acción en la UI | Tooltip muestra |
|-----------------|----------------|
| Botón "Add Cube" | `bpy.ops.mesh.primitive_cube_add()` |
| Campo "Location X" | `bpy.context.object.location[0]` |
| Checkbox "Hide Viewport" | `bpy.context.object.hide_viewport` |
| Slider "Roughness" | `bpy.context.object.active_material.roughness` (aproximado) |

### Uso práctico

1. Realiza la acción manualmente en la UI
2. Mira el tooltip o el Info Editor — aparece el equivalente Python
3. Copia esa línea a tu script

El **Info Editor** (`Editor Type → Info`) es especialmente útil: muestra el log de
todas las operaciones recientes como código Python ejecutable.

---

## Exploración con dir() y type()

`dir(obj)` lista todos los atributos y métodos de un objeto.
`type(obj)` muestra el tipo de un objeto.

```python
import bpy

obj = bpy.context.active_object

# Ver todos los atributos del objeto activo
print(type(obj))           # <class 'bpy.types.Object'>
print(dir(obj))            # ['active_material', 'active_material_index', ...]

# Filtrar solo los que no empiezan por _
attrs = [a for a in dir(obj) if not a.startswith('_')]
print(attrs[:20])          # primeros 20 atributos

# Ver el tipo de la malla
print(type(obj.data))      # <class 'bpy.types.Mesh'>
print(type(obj.location))  # <class 'bpy.types.Float3'>
```

---

## Dónde Está la Documentación

La API de `bpy` se documenta en:
`https://docs.blender.org/api/current/`

Navegar por la documentación:
- `bpy.types.Object` — todas las propiedades de un objeto
- `bpy.types.Mesh` — propiedades de una malla
- `bpy.ops.mesh` — operadores del módulo de mallas

La documentación también está embebida en Blender:
```python
help(bpy.ops.mesh.primitive_cube_add)
```

---

## Checklist de Verificación

- [ ] Sé abrir la consola Python y el Script Editor en Blender
- [ ] Puedo usar el autocompletado con Tab en la consola
- [ ] Tengo Developer Extras activado y sé leer el tooltip de Python de cualquier botón
- [ ] Sé ejecutar un script desde el Script Editor con `Alt+P`
- [ ] Sé usar `dir()` para explorar los atributos de cualquier objeto `bpy`
- [ ] Sé dónde ver el output de `print()` en mi sistema operativo
