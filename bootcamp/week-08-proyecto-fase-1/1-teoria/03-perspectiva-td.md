# Perspectiva de TD: El Pipeline Visto desde Python

> Esta semana terminas la Fase 1 haciendo todo **a mano** en la UI de Blender.
> A partir de la semana 09, harás lo mismo **desde código Python**.
> Esta hoja te muestra la correspondencia entre lo que haces hoy y lo que programarás mañana.

---

## El Pipeline Manual → El Pipeline Automatizado

Cada acción de Blender tiene un equivalente en `bpy`. La tabla siguiente mapea
las fases del proyecto de esta semana con el código que aprenderás en Fase 2.

| Paso manual (semana 08) | Equivalente bpy (Fase 2) | Semana |
|------------------------|--------------------------|:------:|
| `Shift+A > Mesh > Plane` para el ground | `bpy.ops.mesh.primitive_plane_add()` | 10 |
| Añadir Subdivision Surface modifier | `obj.modifiers.new("Subdiv", 'SUBSURF')` | 10 |
| Añadir material con Principled BSDF | `mat.node_tree.nodes.new("ShaderNodeBsdfPrincipled")` | 12 |
| UV Unwrap (`U > Unwrap`) | `bpy.ops.uv.unwrap()` con context override | 11 |
| Configurar bake settings | `bpy.context.scene.render.bake.use_selected_to_active = True` | 22 |
| `Render > Bake` | `bpy.ops.object.bake(type='NORMAL')` | 22 |
| Export FBX / glTF | `bpy.ops.export_scene.gltf(filepath=...)` | 24 |

---

## Lo Que Cambia Como TD

Un Technical Director no repite manualmente el mismo pipeline para 50 assets.
Escribe un script que lo hace por lotes:

```python
# Vista previa de lo que harás en Semana 22
# Este script bakea todos los pares highpoly/lowpoly de la escena

import bpy

pairs = [
    ("fragment_highpoly", "fragment_lowpoly"),
    ("rock_highpoly",     "rock_lowpoly"),
]

bpy.context.scene.render.engine = 'CYCLES'
bake = bpy.context.scene.render.bake
bake.use_selected_to_active = True
bake.cage_extrusion = 0.05

for high_name, low_name in pairs:
    high = bpy.data.objects[high_name]
    low  = bpy.data.objects[low_name]

    # Selección: low primero, high activo
    bpy.ops.object.select_all(action='DESELECT')
    low.select_set(True)
    high.select_set(True)
    bpy.context.view_layer.objects.active = high

    # Encontrar la Image Texture node del material del lowpoly
    mat = low.data.materials[0]
    img_node = next(n for n in mat.node_tree.nodes if n.type == 'TEX_IMAGE')
    img_node.select = True
    mat.node_tree.nodes.active = img_node

    bpy.ops.object.bake(type='NORMAL')
    bpy.data.images[img_node.image.name].save()
    print(f"Bake completado: {low_name}")
```

---

## Por Qué Hacer el Pipeline Manual Primero

Sin haber hecho el pipeline a mano, el script anterior sería una caja negra.
Con la experiencia de las semanas 01–07 sabes exactamente **qué** debe ocurrir
en cada paso y puedes depurar cuando algo falla.

Esta es la diferencia entre un TD y alguien que copia scripts de internet:
el TD entiende el proceso lo suficientemente bien como para **diseñar** la automatización,
no solo ejecutarla.

---

## Lo Que Aprenderás en la Fase 2 (preview)

```
Semana 09  → bpy.data, bpy.context, bpy.ops — navegando la API
Semana 10  → Crear y transformar objetos con Python
Semana 11  → BMesh: editar geometría desde código
Semana 12  → Construir materiales y node trees por script
...
Semana 22  → Automatizar baking (exactamente lo de arriba)
Semana 24  → Exportadores: FBX, glTF, USD
```

La Fase 1 es el mapa. La Fase 2 es el motor.
