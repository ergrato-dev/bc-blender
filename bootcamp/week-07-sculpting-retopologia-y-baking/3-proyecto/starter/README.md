# Starter — Proyecto Semana 07: La Piedra BC

## Punto de Partida

Escena en blanco. El proyecto construye el pipeline completo desde cero.

```
Ctrl+N > General → guarda como piedra-bc.blend
```

---

## Checklist del Pipeline

- [ ] **Fase 1 — Sculpt** (30 min)
  - [ ] UV Sphere + Multiresolution × 4 niveles, nombre `piedra_highpoly`
  - [ ] Grab + Flatten: 3–4 planos facetados y silueta irregular
  - [ ] Crease: 2 grietas principales diagonales
  - [ ] Clay Strips fino + Draw Sharp: micro-detalle en nivel 4
- [ ] **Fase 2 — Retopo** (25 min)
  - [ ] Nuevo objeto `piedra_lowpoly`, snap Face Project activo
  - [ ] 400–600 quads, sin n-gons, adherido al sculpt
- [ ] **Fase 3 — UV** (10 min)
  - [ ] Seams en base + parte trasera
  - [ ] Unwrap + Pack Islands, sin overlaps
- [ ] **Fase 4 — Bake** (10 min)
  - [ ] Image Texture `piedra_normal` (2048×2048, Float, no conectada)
  - [ ] Image Texture `piedra_ao` (1024×1024, Float, no conectada)
  - [ ] Normal Map bakeado y guardado como `piedra_normal.png`
  - [ ] AO bakeado y guardado como `piedra_ao.png`
- [ ] **Fase 5 — Material** (10 min)
  - [ ] Normal Map con Color Space Non-Color + nodo Normal Map → Principled BSDF
  - [ ] AO × Base Color → Base Color del Principled BSDF
  - [ ] Verificado en EEVEE con luz

---

## Verificación Final con bpy

```python
import bpy, bmesh

print("=== VERIFICACIÓN La Piedra BC ===\n")

# 1. Objetos requeridos
for name in ["piedra_highpoly", "piedra_lowpoly"]:
    obj = bpy.data.objects.get(name)
    status = "✅" if obj else "❌"
    print(f"{status} Objeto '{name}'")

# 2. Retopo: conteo y calidad
lowpoly = bpy.data.objects.get("piedra_lowpoly")
if lowpoly:
    bm = bmesh.new()
    bm.from_mesh(lowpoly.data)
    total = len(bm.faces)
    ngons = sum(1 for f in bm.faces if len(f.verts) > 4)
    print(f"\nRetopo: {total} caras | {ngons} n-gons {'✅' if ngons == 0 else '❌'}")
    print(f"Rango esperado: 400–600 {'✅' if 400 <= total <= 700 else '⚠️'}")
    bm.free()

    # 3. UVs
    uv = lowpoly.data.uv_layers.active
    print(f"UV layer: {'✅ ' + uv.name if uv else '❌ falta'}")

    # 4. Material y nodos
    if lowpoly.data.materials:
        mat = lowpoly.data.materials[0]
        nodes = mat.node_tree.nodes
        img_nodes = [n for n in nodes if n.type == 'TEX_IMAGE' and n.image]
        normal_node = any(n.type == 'NORMAL_MAP' for n in nodes)
        print(f"\nMaterial: {mat.name}")
        print(f"  Image textures: {len(img_nodes)}")
        for n in img_nodes:
            cs = n.image.colorspace_settings.name
            ok = cs == 'Non-Color'
            print(f"  {'✅' if ok else '❌'} {n.image.name} — Color Space: {cs}")
        print(f"  Normal Map node: {'✅' if normal_node else '❌ falta'}")
    else:
        print("❌ Sin material")

# 5. Imágenes exportadas
for img_name in ["piedra_normal", "piedra_ao"]:
    img = bpy.data.images.get(img_name)
    if img:
        saved = img.filepath != ""
        print(f"\n{'✅' if saved else '⚠️'} Imagen '{img_name}' | "
              f"{img.size[0]}×{img.size[1]} | "
              f"{'guardada' if saved else 'no guardada aún'}")
    else:
        print(f"❌ Imagen '{img_name}' no encontrada")
```
