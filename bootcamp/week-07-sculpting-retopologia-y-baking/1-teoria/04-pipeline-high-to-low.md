# Pipeline High-to-Low

## Objetivos

- Visualizar el flujo completo de producción de un asset game-ready
- Entender las dependencias entre cada fase (qué debe existir antes de qué)
- Identificar los errores más comunes que rompen el pipeline
- Relacionar este flujo con el trabajo de un TD que automatiza cada paso

---

## El Pipeline Completo

```
┌─────────────────────────────────────────────────────────────────┐
│  HIGH-POLY                                                       │
│  ──────────────────────────────────────────                      │
│  1. Base mesh (blockout)                                         │
│  2. Multiresolution subdivide (3–5 niveles)                      │
│  3. Sculpt: formas grandes → medianas → detalle fino             │
│  4. Resultado: 50K–2M polígonos                                  │
└──────────────────────┬──────────────────────────────────────────┘
                       │ referencia visual
                       ▼
┌─────────────────────────────────────────────────────────────────┐
│  LOW-POLY                                                        │
│  ──────────────────────────────────────────                      │
│  5. Nuevo objeto → retopología manual sobre el high-poly         │
│  6. Verificar: solo quads, edge loops correctos, 300–5K polys   │
│  7. UV Unwrap: seams, pack UVs sin overlaps                      │
└──────────────────────┬──────────────────────────────────────────┘
                       │ proyección de detalle
                       ▼
┌─────────────────────────────────────────────────────────────────┐
│  BAKE                                                            │
│  ──────────────────────────────────────────                      │
│  8. Material low-poly: Image Texture node (sin conectar)         │
│  9. Selección: low-poly → Shift+Click high-poly (activo)         │
│  10. Cycles: Bake Normal (Tangent) + Bake AO                     │
│  11. Guardar imágenes: normal.png + ao.png                       │
└──────────────────────┬──────────────────────────────────────────┘
                       │ resultado
                       ▼
┌─────────────────────────────────────────────────────────────────┐
│  ASSET FINAL                                                     │
│  ──────────────────────────────────────────                      │
│  12. Material EEVEE: Normal Map node + Base Color + AO           │
│  13. Ocultar/eliminar high-poly del archivo final                │
│  14. Export: File > Export > FBX o OBJ o glTF 2.0               │
└─────────────────────────────────────────────────────────────────┘
```

---

## Fase 1 — Sculpt High-poly

### Lo que se produce

Un mesh de alta resolución que captura todo el detalle visual del asset.
No importa la topología, no importan los polígonos — solo importa el aspecto.

### Herramienta recomendada

**Multiresolution** sobre una base mesh limpia. Permite volver a niveles
inferiores para ajustar la forma sin perder el trabajo en niveles superiores.

### Criterio de calidad

El sculpt está listo cuando la silueta y los detalles de superficie son
exactamente los que quieres ver en el resultado final.

---

## Fase 2 — Low-poly y Retopología

### Lo que se produce

Una malla de quads con la misma silueta que el high-poly pero con una
fracción de los polígonos. La topología debe seguir las formas del modelo.

### Criterio de calidad para game assets

| Tipo de asset | Rango de polígonos |
|--------------|:-----------------:|
| Prop pequeño (piedra, barril) | 100–500 |
| Prop mediano (silla, árbol) | 500–2,000 |
| Personaje secundario | 2,000–8,000 |
| Personaje principal | 8,000–20,000 |
| Entorno/edificio | 1,000–50,000 |

Estos rangos son orientativos. Los límites reales los define el motor de destino.

---

## Fase 3 — UV Unwrap

El UV Unwrap debe hacerse **en la malla low-poly** y **antes del bake**.
El bake usa las UVs del low-poly como el mapa de píxeles donde escribe.

### Reglas críticas del UV para baking

1. **Sin overlaps**: dos islas que ocupan el mismo espacio UV generarán
   bakes incorrectos — los rayos de un área sobreescriben los de otra.
2. **Suficiente espacio**: islas pequeñas en el UV = poca resolución en
   el bake. Distribución proporcional al detalle visible.
3. **Seams en lugares no visibles**: dobladillos, parte trasera, zonas ocultas.

```python
# Verificar overlaps desde bpy
import bpy
import bmesh

obj = bpy.context.active_object
bm = bmesh.from_edit_mesh(obj.data)
uv_layer = bm.loops.layers.uv.active

# Colectar todos los UVs
uvs = []
for face in bm.faces:
    for loop in face.loops:
        uvs.append(loop[uv_layer].uv.copy())

print(f"Total UV coords: {len(uvs)}")
# Un análisis real de overlaps requiere intersección de polígonos 2D
bm.free()
```

---

## Fase 4 — Bake

### Dependencias

El bake necesita que existan:
- High-poly con el sculpt completo
- Low-poly con UV Unwrap sin overlaps
- Image Texture node creada en el material del low-poly

### El problema del Extrusion

El parámetro **Extrusion** define la distancia máxima que los rayos de bake
viajan desde el low-poly. Si es demasiado pequeño, los rayos no alcanzan
el high-poly → manchas negras. Si es demasiado grande, captura geometría
incorrecta → artefactos.

```
Regla práctica:
  Extrusion = distancia máxima que el sculpt sobresale del low-poly × 1.5
```

Para una roca donde el sculpt sobresale ~3cm del low-poly: Extrusion = 0.045m.

---

## Fase 5 — Asset Final

### Material en EEVEE

Una vez bakeado el normal map, el asset puede renderizarse en EEVEE
(tiempo real) con el aspecto visual del Cycles:

```
Base Color ─────────────────────────────────────────┐
                                                     ▼
Normal Map ← Image Texture (normal.png, Non-Color) → Principled BSDF → Material Output
                                                     ▲
AO × Base Color ────────────────────────────────────┘
```

### Export

| Formato | Cuándo usarlo |
|---------|--------------|
| **FBX** | Unity, Unreal Engine (soporta armatures) |
| **OBJ** | Herramientas legacy, simplicidad |
| **glTF 2.0** | Web (Three.js, Babylon.js), motores modernos |
| **USD** | Pipelines de estudio (Maya, Houdini, Unreal) |

Para game assets sin rig: **glTF 2.0** es el estándar moderno.

---

## Errores Comunes del Pipeline

| Error | Fase | Consecuencia | Prevención |
|-------|:----:|-------------|------------|
| Retopo con n-gons | Low-poly | Artefactos en deformación y subdivisión | Verificar con Select by Trait |
| UVs con overlaps | UV | Bake incorrecto en zonas solapadas | Pack Islands + visual check |
| Color Space en sRGB | Material | Normal map distorsionado | Siempre Non-Color para datos |
| Extrusion incorrecta | Bake | Manchas negras o artefactos de distancia | Ajustar según separación real |
| High-poly sin aplicar Multires | Bake | Bake del nivel más bajo, no del sculpt | Verificar nivel Render en Multires |
| Sin Image Texture seleccionada | Bake | Error "No active image found" | Seleccionar el nodo antes de bakear |

---

## Este Pipeline Como TD

Desde la Fase 2 del bootcamp automatizarás cada paso de este pipeline con bpy:

```python
# Vista previa de lo que aprenderás en Fases 2–3:
import bpy

# Fase 2, Semana 22: Render automation
bpy.context.scene.render.engine = 'CYCLES'
bpy.ops.object.bake(type='NORMAL')

# Fase 3, Semana 24: Export automation
bpy.ops.export_scene.gltf(
    filepath='/output/asset.glb',
    export_format='GLB',
    export_apply=True
)

# Fase 3, Semana 20: Procedural assets
# (generar el sculpt base desde Python)
```

El objetivo de esta semana es entender manualmente lo que luego scriptearás.
**No hay automatización sin comprensión del proceso manual.**

---

## Checklist de Verificación

- [ ] Puedo listar los 5 pasos del pipeline en orden correcto sin consultar
- [ ] Entiendo por qué las UVs deben estar hechas antes del bake
- [ ] Sé qué es el parámetro Extrusion y cómo ajustarlo
- [ ] Conozco al menos 3 errores comunes y cómo prevenirlos
- [ ] Entiendo cómo este workflow manual se automatizará con bpy en Fases 2–3
