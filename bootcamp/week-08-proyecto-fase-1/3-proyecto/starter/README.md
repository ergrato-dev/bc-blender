# Starter — Proyecto Semana 08: El Relicario

## Punto de Partida

Escena en blanco. Guarda inmediatamente como `relicario.blend`.

```
Ctrl+N > General
Properties > Output > Resolution: 1920×1080
Properties > Render > Engine: EEVEE
Properties > Render > Ambient Occlusion ✅
Properties > Render > Screen Space Reflections ✅
```

---

## Checklist del Pipeline

- [ ] **Fase 1 — Configuración** (10 min)
  - [ ] Archivo guardado como `relicario.blend`
  - [ ] Resolución 1920×1080 en Output Properties
  - [ ] EEVEE con AO + SSR activados
- [ ] **Fase 2 — Ground + Entorno** (20 min)
  - [ ] `ground`: Plane 4×4m con Subdivision 2 + material procedural
  - [ ] World: Sky Texture configurado, Strength 0.8
- [ ] **Fase 3 — Plinth** (30 min)
  - [ ] `relicario_plinth`: Cube 0.5×0.5×0.6m con Bevel + Subdivision
  - [ ] Material `mat_stone` aplicado
- [ ] **Fase 4 — Fragment** (120 min)
  - [ ] `fragment_highpoly`: sculpt con Multiresolution ×4, grietas y detalle visible
  - [ ] `fragment_lowpoly`: retopo 300–450 quads, sin n-gons
  - [ ] UV Unwrap sin overlaps
  - [ ] Bake Normal Map (`fragment_normal.png`, 2048×2048)
  - [ ] Bake AO (`fragment_ao.png`, 1024×1024)
  - [ ] Material `mat_fragment` con Normal Map conectado (Non-Color) y AO multiplicado
- [ ] **Fase 5 — Rocas secundarias** (15 min)
  - [ ] `rock_side_L` y `rock_side_R` posicionadas asimétricamente
  - [ ] Material stone aplicado
- [ ] **Fase 6 — Lighting rig** (20 min)
  - [ ] `light_key` (Sun, -35°/0°/45°, Energy 3.5)
  - [ ] `light_fill` (Area, posición opuesta, Energy 25)
- [ ] **Fase 7 — Cámara y render** (15 min)
  - [ ] Cámara a 50mm, composición con fragmento centrado
  - [ ] Render F12 → guardado como `relicario-render-final.png`

---

## Verificación Final con bpy

```python
import bpy, bmesh

print("=== VERIFICACIÓN El Relicario ===\n")

# Objetos requeridos
required = [
    "ground", "relicario_plinth",
    "fragment_highpoly", "fragment_lowpoly",
    "rock_side_L", "rock_side_R",
]
for name in required:
    obj = bpy.data.objects.get(name)
    print(f"{'✅' if obj else '❌'} Objeto '{name}'")

# Retopo: calidad
print()
lowpoly = bpy.data.objects.get("fragment_lowpoly")
if lowpoly:
    bm = bmesh.new()
    bm.from_mesh(lowpoly.data)
    total = len(bm.faces)
    ngons = sum(1 for f in bm.faces if len(f.verts) > 4)
    uv_ok = bool(lowpoly.data.uv_layers.active)
    print(f"Retopo: {total} caras | N-gons: {ngons} {'✅' if ngons==0 else '❌'}")
    print(f"Rango 300–450: {'✅' if 300 <= total <= 500 else '⚠️'}")
    print(f"UV layer activo: {'✅' if uv_ok else '❌'}")

    if lowpoly.data.materials:
        mat = lowpoly.data.materials[0]
        nodes = mat.node_tree.nodes
        has_normal_map = any(n.type == 'NORMAL_MAP' for n in nodes)
        img_nodes = [n for n in nodes if n.type == 'TEX_IMAGE' and n.image]
        non_color_ok = all(
            n.image.colorspace_settings.name == 'Non-Color'
            for n in img_nodes
        )
        print(f"Normal Map node: {'✅' if has_normal_map else '❌'}")
        print(f"Image textures: {len(img_nodes)} | Non-Color: {'✅' if non_color_ok else '❌'}")
    bm.free()

# Modificadores del plinth
print()
plinth = bpy.data.objects.get("relicario_plinth")
if plinth:
    mod_types = [m.type for m in plinth.modifiers]
    has_bevel = 'BEVEL' in mod_types
    has_subdiv = 'SUBSURF' in mod_types
    print(f"Plinth modifiers — Bevel: {'✅' if has_bevel else '❌'} | Subdivision: {'✅' if has_subdiv else '❌'}")

# Luces
print()
lights = [o for o in bpy.data.objects if o.type == 'LIGHT']
print(f"Luces en la escena: {len(lights)} {'✅' if len(lights) >= 2 else '⚠️ mínimo 2'}")
for light_obj in lights:
    print(f"  {light_obj.name:20s} | {light_obj.data.type:8s} | Energy: {light_obj.data.energy:.1f}")

# Imágenes bakeadas
print()
for img_name in ["fragment_normal", "fragment_ao"]:
    img = bpy.data.images.get(img_name)
    if img:
        saved = img.filepath != ""
        print(f"{'✅' if saved else '⚠️'} '{img_name}' {img.size[0]}×{img.size[1]} "
              f"| {'guardada' if saved else 'no guardada'}")
    else:
        print(f"❌ Imagen '{img_name}' no encontrada")
```
