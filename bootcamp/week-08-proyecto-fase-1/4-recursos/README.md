# Recursos — Semana 08

Compilación de la documentación y recursos más relevantes de toda la Fase 1.

---

## Documentación Oficial de Blender

### Modelado y Modificadores
- **Modifiers** `https://docs.blender.org/manual/en/latest/modeling/modifiers/index.html`
- **Edit Mode** `https://docs.blender.org/manual/en/latest/modeling/meshes/editing/index.html`
- **Bevel Modifier** `https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/bevel.html`
- **Subdivision Surface** `https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/subdivision_surface.html`

### Materiales y Shading
- **Principled BSDF** `https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/principled.html`
- **Normal Map node** `https://docs.blender.org/manual/en/latest/render/shader_nodes/vector/normal_map.html`
- **Texture nodes** `https://docs.blender.org/manual/en/latest/render/shader_nodes/textures/index.html`

### Sculpting y Baking
- **Sculpt Mode** `https://docs.blender.org/manual/en/latest/sculpt_paint/sculpting/index.html`
- **Multiresolution** `https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/multiresolution.html`
- **Baking** `https://docs.blender.org/manual/en/latest/render/cycles/baking.html`
- **Retopología** `https://docs.blender.org/manual/en/latest/modeling/meshes/retopology.html`

### Iluminación
- **Light objects** `https://docs.blender.org/manual/en/latest/render/lights/light_object.html`
- **Sky Texture** `https://docs.blender.org/manual/en/latest/render/shader_nodes/textures/sky.html`
- **EEVEE Render** `https://docs.blender.org/manual/en/latest/render/eevee/index.html`

---

## Atajos Clave del Proyecto

### Modelado
| Acción | Atajo |
|--------|-------|
| Loop cut | `Ctrl+R` |
| Bevel aristas | `Ctrl+B` |
| Aplicar transformaciones | `Ctrl+A` |
| Duplicar objeto | `Shift+D` |
| Snap Snap activo | `Shift+Tab` |

### Sculpt y Retopo
| Acción | Atajo |
|--------|-------|
| Ajustar radio brush | `F` + arrastrar |
| Suavizar temporal | `Shift` + arrastrar |
| Invertir brush | `Ctrl` + arrastrar |
| Vértice snap-to-surface | `Ctrl+Click` (con snap activo) |

### Render
| Acción | Atajo |
|--------|-------|
| Render imagen | `F12` |
| Guardar render | `Alt+S` (en Image Editor) |
| Vista cámara | `Numpad 0` |
| Viewport Rendered | `Z > Rendered` |

---

## bpy — Snippets de la Semana

```python
import bpy
import bmesh

# --- Verificar todos los modificadores de un objeto ---
def check_modifiers(obj_name: str) -> None:
    obj = bpy.data.objects.get(obj_name)
    if not obj:
        print(f"Objeto '{obj_name}' no encontrado")
        return
    if not obj.modifiers:
        print(f"{obj_name}: sin modificadores")
        return
    for mod in obj.modifiers:
        print(f"  {mod.name:20s} | {mod.type:20s} | show_viewport: {mod.show_viewport}")

check_modifiers("relicario_plinth")

# --- Verificar calidad topológica ---
def check_topology(obj_name: str) -> None:
    obj = bpy.data.objects.get(obj_name)
    if not obj or obj.type != 'MESH':
        return
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    tris  = sum(1 for f in bm.faces if len(f.verts) == 3)
    quads = sum(1 for f in bm.faces if len(f.verts) == 4)
    ngons = sum(1 for f in bm.faces if len(f.verts) > 4)
    print(f"{obj_name}: {len(bm.faces)} caras | Q:{quads} T:{tris} N:{ngons}")
    bm.free()

check_topology("fragment_lowpoly")

# --- Verificar materials y nodos en todos los meshes ---
for obj in bpy.context.scene.objects:
    if obj.type != 'MESH' or not obj.data.materials:
        continue
    mat = obj.data.materials[0]
    if not mat or not mat.use_nodes:
        continue
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        r = bsdf.inputs["Roughness"].default_value
        m = bsdf.inputs["Metallic"].default_value
        print(f"{obj.name:20s} | {mat.name:25s} | R:{r:.2f} M:{m:.2f}")
```

---

## Recursos Complementarios

- **Blender Studio Open Movies** — ejemplos de producción real con pipeline completo
- **Stylized Station** (YouTube) — tutoriales de game art stylized en Blender
- **Grant Abbitt** (YouTube) — modelado low-poly y materiales para game art
- **Blender Guru** (YouTube) — Donut tutorial y fundamentos de iluminación
- **Pablo Dobarro** (YouTube/Blender Studio) — sculpting avanzado en Blender

### Packs de referencia libres

| Recurso | Qué incluye |
|---------|-------------|
| **ambientCG** `ambientcg.com` | Texturas PBR libres (piedra, madera, metal) |
| **Poly Haven** `polyhaven.com` | HDRIs, texturas y modelos CC0 |
| **BlenderKit** (add-on) | Materiales y assets listos para usar desde Blender |
