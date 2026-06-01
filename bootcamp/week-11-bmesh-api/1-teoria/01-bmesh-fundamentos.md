# BMesh: Fundamentos, Flujos de Trabajo y Ciclo de Vida

## Objetivos

- Entender qué es BMesh y en qué se diferencia de `bpy.types.Mesh`
- Dominar los dos flujos de trabajo: Object Mode y Edit Mode
- Aplicar el ciclo de vida correcto: crear → editar → sincronizar → liberar
- Saber cuándo llamar `ensure_lookup_table()` para habilitar acceso por índice

---

## ¿Qué es BMesh?

`bpy.types.Mesh` es la representación de malla optimizada para el render y la serialización.
No tiene capacidades de edición topológica directa desde Python.

**BMesh** (`bmesh`) es la representación de malla para **edición**: vértices, aristas
y caras con conectividad completa, listo para operar, sin pasar por la UI.

```python
import bmesh

# BMesh no es un tipo de objeto de Blender — es una estructura Python temporal
# que se crea, se usa y se destruye dentro del script
bm = bmesh.new()      # BMesh vacío
bm.free()             # liberarlo siempre
```

![Flujos de trabajo de BMesh](../0-assets/01-bmesh-flujos-de-trabajo.svg)

---

## Flujo A — Object Mode (copia independiente)

Úsalo cuando el objeto NO está en Edit Mode. Trabaja sobre una copia del mesh.

```python
import bpy, bmesh

obj = bpy.data.objects.get("Cube")
if obj and obj.type == 'MESH':
    # 1. Crear BMesh desde la malla del objeto (copia en memoria)
    bm = bmesh.new()
    bm.from_mesh(obj.data)

    # 2. Editar el BMesh (mover vértices, añadir caras, etc.)
    for vert in bm.verts:
        vert.co.z += 0.1   # elevar todos los vértices en Z

    # 3. Escribir los cambios de vuelta a la malla del objeto
    bm.to_mesh(obj.data)
    obj.data.update()      # notifica a Blender que la malla cambió

    # 4. Liberar el BMesh de memoria (OBLIGATORIO)
    bm.free()
```

**Cuándo**: scripts que se ejecutan en Object Mode, pipelines batch sobre múltiples objetos.

---

## Flujo B — Edit Mode (edición en tiempo real)

Úsalo cuando el objeto ESTÁ en Edit Mode. Edita el mismo BMesh que usa la UI.

```python
import bpy, bmesh

obj = bpy.context.active_object    # debe estar en Edit Mode

# 1. Obtener el BMesh del objeto activo en Edit Mode
bm = bmesh.from_edit_mesh(obj.data)

# 2. Editar el BMesh (el viewport actualiza mientras editas)
for vert in bm.verts:
    vert.co.z += 0.1

# 3. Sincronizar los cambios con la UI de Blender
bmesh.update_edit_mesh(obj.data)

# 4. Liberar
bm.free()
```

**Cuándo**: operadores modales, herramientas interactivas, scripts que el artista ejecuta
desde Edit Mode. **No llames `bm.to_mesh()` en este flujo** — `update_edit_mesh()` es suficiente.

---

## Flujo C — BMesh desde cero (sin objeto existente)

Para crear geometría nueva que luego se vuelca en una malla de objeto:

```python
import bpy, bmesh

# 1. BMesh vacío
bm = bmesh.new()

# 2. Construir geometría (verts, edges, faces)
v1 = bm.verts.new((0, 0, 0))
v2 = bm.verts.new((1, 0, 0))
v3 = bm.verts.new((0.5, 1, 0))
bm.faces.new([v1, v2, v3])

# 3. Volcar a una malla de Blender
mesh = bpy.data.meshes.new("TrianguloMesh")
bm.to_mesh(mesh)
bm.free()

# 4. Crear el objeto y vincularlo
obj = bpy.data.objects.new("Triangulo", mesh)
bpy.context.scene.collection.objects.link(obj)
mesh.update()
```

Este flujo combina BMesh con el patrón directo de la semana 10.

---

## ensure_lookup_table() — Acceso por Índice

Por defecto, las secuencias BMesh (verts, edges, faces) no permiten acceso por índice:

```python
bm.verts[0]   # IndexError: BMVertSequence[index]: index 0 out of range
```

Para habilitar el acceso por índice, debes llamar primero:

```python
bm.verts.ensure_lookup_table()    # habilita bm.verts[i]
bm.edges.ensure_lookup_table()    # habilita bm.edges[i]
bm.faces.ensure_lookup_table()    # habilita bm.faces[i]

# Ahora funciona:
primer_vert = bm.verts[0]
```

**Cuándo es necesario**: cuando necesitas acceder por índice. Si solo iteras
con `for vert in bm.verts:` no es necesario.

---

## bm.free() — El Contrato de Memoria

`bm.free()` libera la memoria del BMesh. **Sin esta llamada, el proceso de Python
de Blender acumula memoria** con cada ejecución del script.

```python
# ✅ Patrón correcto: siempre liberar, incluso si hay un error
bm = bmesh.new()
try:
    # ... operaciones ...
    bm.to_mesh(mesh)
finally:
    bm.free()   # se ejecuta aunque haya una excepción
```

---

## Tabla Comparativa de Flujos

| | Flujo A (Object Mode) | Flujo B (Edit Mode) | Flujo C (Nuevo) |
|-|:---------------------:|:-------------------:|:----------------:|
| Obtener BMesh | `bm.from_mesh(m)` | `bmesh.from_edit_mesh(m)` | `bmesh.new()` |
| Sincronizar | `bm.to_mesh(m)` + `m.update()` | `bmesh.update_edit_mesh(m)` | `bm.to_mesh(m)` |
| Modo requerido | Object Mode | Edit Mode | Cualquiera |
| Vista previa | No (hasta `to_mesh`) | Sí (en tiempo real) | No |

---

## Checklist de Verificación

- [ ] Entiendo la diferencia entre `bpy.types.Mesh` (para render) y `BMesh` (para edición)
- [ ] Puedo usar el Flujo A (Object Mode) con `bm.from_mesh()` → `bm.to_mesh()` → `bm.free()`
- [ ] Puedo usar el Flujo B (Edit Mode) con `from_edit_mesh()` → `update_edit_mesh()` → `bm.free()`
- [ ] Sé cuándo llamar `ensure_lookup_table()` y por qué no es siempre necesario
- [ ] Entiendo que `bm.free()` debe llamarse siempre, preferentemente en un bloque `finally`
