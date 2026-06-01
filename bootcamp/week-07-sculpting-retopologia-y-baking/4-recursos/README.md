# Recursos — Semana 07

## Documentación Oficial de Blender

- **Sculpt Mode** — Brushes, máscaras y opciones del Sculpt Mode
  `https://docs.blender.org/manual/en/latest/sculpt_paint/sculpting/index.html`

- **Multiresolution Modifier**
  `https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/multiresolution.html`

- **Retopología** — Flujo y herramientas recomendadas
  `https://docs.blender.org/manual/en/latest/modeling/meshes/retopology.html`

- **Baking** — Configuración completa de bake en Cycles
  `https://docs.blender.org/manual/en/latest/render/cycles/baking.html`

- **Shrinkwrap Modifier**
  `https://docs.blender.org/manual/en/latest/modeling/modifiers/deform/shrinkwrap.html`

---

## Atajos Clave por Fase

### Sculpt Mode

| Acción | Atajo |
|--------|-------|
| Entrar/salir Sculpt Mode | `Tab` |
| Ajustar radio del brush | `F` + arrastrar |
| Ajustar fuerza del brush | `Shift+F` + arrastrar |
| Suavizar temporalmente | `Shift` + arrastrar |
| Invertir efecto del brush | `Ctrl` + arrastrar |
| Máscara box | `B` |
| Borrar máscara | `Alt+M` |
| Invertir máscara | `Ctrl+I` |
| Activar/desactivar simetría X | Header → icono X |

### Retopología (Edit Mode)

| Acción | Atajo |
|--------|-------|
| Activar/desactivar snap | `Shift+Tab` |
| Crear vértice (con snap) | `Ctrl+Click` |
| Crear arista o cara | `F` |
| Seleccionar edge loop | `Alt+Click` arista |
| Bridge Edge Loops | `W > Bridge Edge Loops` |
| Edge Slide | `G G` |
| Loop Cut | `Ctrl+R` |
| Detectar n-gons | `Select > All by Trait > Faces by Sides > Greater than 4` |
| Ver orientación de normales | `Overlay > Face Orientation` |

### Baking (Render Properties)

| Paso | Dónde |
|------|-------|
| Cambiar a Cycles | Render Properties → Engine |
| Activar Selected to Active | Render Properties → Bake → Selected to Active |
| Ajustar Extrusion | Render Properties → Bake → Extrusion |
| Cambiar Color Space | Shader Editor → Image Texture → Color Space: Non-Color |
| Guardar imagen bakeada | Image Editor → Image → Save As |

---

## bpy — Snippets de la Semana

```python
import bpy
import bmesh

# --- Verificar Multiresolution ---
obj = bpy.context.active_object
mr = next((m for m in obj.modifiers if m.type == 'MULTIRES'), None)
if mr:
    print(f"Multires: nivel render={mr.render_levels}, sculpt={mr.sculpt_levels}")

# --- Contar polígonos por tipo ---
def check_topology(obj_name):
    obj = bpy.data.objects.get(obj_name)
    if not obj:
        return
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    faces = bm.faces
    tris  = sum(1 for f in faces if len(f.verts) == 3)
    quads = sum(1 for f in faces if len(f.verts) == 4)
    ngons = sum(1 for f in faces if len(f.verts) > 4)
    print(f"{obj_name}: {len(faces)} caras — quads:{quads} tris:{tris} ngons:{ngons}")
    bm.free()

check_topology("piedra_lowpoly")

# --- Configurar bake por script ---
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
bake = scene.render.bake
bake.use_selected_to_active = True
bake.cage_extrusion = 0.06
bake.max_ray_distance = 0.12
bake.margin = 32

# Bakear Normal Map (selección ya configurada en viewport)
bpy.context.scene.cycles.bake_type = 'NORMAL'
bpy.ops.object.bake(type='NORMAL')

# --- Crear imagen para bake por script ---
img = bpy.data.images.new(
    name="piedra_normal",
    width=2048,
    height=2048,
    alpha=False,
    float_buffer=True
)
img.colorspace_settings.name = 'Non-Color'
print(f"Imagen creada: {img.name} {img.size[0]}×{img.size[1]}")

# --- Verificar UV del low-poly ---
obj = bpy.data.objects.get("piedra_lowpoly")
if obj and obj.data.uv_layers:
    uv = obj.data.uv_layers.active
    all_uvs = [loop.uv for poly in obj.data.polygons
               for loop in [obj.data.uv_layers.active.data[li]
                            for li in poly.loop_indices]]
    in_range = all(0 <= u.x <= 1 and 0 <= u.y <= 1 for u in all_uvs)
    print(f"UVs en rango 0-1: {'✅' if in_range else '⚠️ hay UVs fuera de rango'}")
```

---

## Recursos Complementarios

- **Sculpting in Blender** — Blender Studio, Pablo Dobarro (YouTube)
- **Introduction to Retopology** — Blender Official YouTube channel
- **Normal Map Baking Guide** — Blender Guru (YouTube)
- **The Gnomon Workshop** — Sculpting fundamentals (avanzado, pago)
- **ZBrush to Blender Workflow** — para entender el pipeline de industria

### Add-ons Recomendados

| Add-on | Función | Precio |
|--------|---------|:------:|
| **RetopoFlow** | Retopología manual asistida | Gratis/Pro |
| **Quad Remesher** | Retopo automática de alta calidad | Pago |
| **Blender Kit** | Assets de referencia (rocas, etc.) | Gratis/Pro |
