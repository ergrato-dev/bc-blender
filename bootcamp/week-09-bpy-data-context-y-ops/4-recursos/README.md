# Recursos — Semana 09

## Documentación Oficial de Blender

- **API Overview** — introducción a la API de bpy
  `https://docs.blender.org/api/current/info_overview.html`

- **Quickstart bpy** — primeros pasos con Python en Blender
  `https://docs.blender.org/api/current/info_quickstart.html`

- **bpy.data (BlendData)** — colecciones de datos globales
  `https://docs.blender.org/api/current/bpy.types.BlendData.html`

- **bpy.context (Context)** — propiedades del estado actual
  `https://docs.blender.org/api/current/bpy.types.Context.html`

- **bpy.ops** — índice de todos los operadores
  `https://docs.blender.org/api/current/bpy.ops.html`

- **bpy.types.Object** — propiedades de un objeto
  `https://docs.blender.org/api/current/bpy.types.Object.html`

- **bpy.types.Mesh** — propiedades de una malla
  `https://docs.blender.org/api/current/bpy.types.Mesh.html`

---

## Atajos del Script Editor

| Acción | Atajo |
|--------|-------|
| Ejecutar script | `Alt+P` |
| Nuevo script | `Ctrl+N` (dentro del editor) |
| Guardar script | `Ctrl+S` |
| Abrir archivo externo | `Text > Open` |
| Autocompletar (consola) | `Tab` |
| Línea anterior (consola) | `↑` |

---

## bpy — Snippets de la Semana

```python
import bpy

# ── Iterar la escena activa ───────────────────────────────────
for obj in bpy.context.scene.objects:
    print(f"{obj.name:20s} | {obj.type}")


# ── Acceso seguro a datos ─────────────────────────────────────
obj = bpy.data.objects.get("Cube")   # None si no existe
mat = bpy.data.materials.get("Mat")  # None si no existe


# ── Seleccionar solo los meshes ───────────────────────────────
for obj in bpy.context.scene.objects:
    obj.select_set(obj.type == 'MESH')

first_mesh = next(
    (o for o in bpy.context.scene.objects if o.type == 'MESH'), None
)
if first_mesh:
    bpy.context.view_layer.objects.active = first_mesh


# ── Leer propiedades de una malla ─────────────────────────────
obj = bpy.data.objects.get("Cube")
if obj and obj.type == 'MESH':
    mesh = obj.data
    print(f"Vértices:  {len(mesh.vertices)}")
    print(f"Aristas:   {len(mesh.edges)}")
    print(f"Caras:     {len(mesh.polygons)}")
    print(f"UV layers: {len(mesh.uv_layers)}")


# ── Leer propiedades de una luz ───────────────────────────────
for obj in bpy.data.objects:
    if obj.type == 'LIGHT':
        light = obj.data  # bpy.types.Light
        print(f"{obj.name:20s} | tipo: {light.type:6s} | "
              f"energy: {light.energy:.1f} | color: {list(light.color)}")


# ── Ejecutar operadores con temp_override ─────────────────────
obj = bpy.data.objects.get("Cube")
if obj:
    with bpy.context.temp_override(active_object=obj):
        bpy.ops.object.shade_smooth()


# ── Descubrir la API con dir() ────────────────────────────────
obj = bpy.context.active_object
if obj:
    # Filtrar solo propiedades públicas (sin guión bajo)
    props = [a for a in dir(obj) if not a.startswith('_')]
    print("Primeras 15 propiedades de Object:")
    print(props[:15])
```

---

## Lecturas Complementarias

- **"Script It" — Blender YouTube** — tutoriales oficiales de Python en Blender
- **Blender Python Scripting** — libro de Chris Conlan (avanzado)
- **CGMatter** (YouTube) — tutoriales de bpy prácticos
- **Real Python: Python REPL** — para familiarizarse con el patrón REPL (como la consola de Blender)

---

## Debugging: Dónde ver los errores

Si un script falla, el traceback aparece en:

| Plataforma | Dónde ver el error |
|------------|-------------------|
| Linux / macOS | Terminal donde se ejecutó Blender |
| Windows | `Window > Toggle System Console` |
| Cualquiera | El Info Editor muestra el tipo de error (sin el traceback completo) |

El traceback completo siempre está en la consola del sistema operativo —
es la herramienta más importante para depurar scripts de Blender.
