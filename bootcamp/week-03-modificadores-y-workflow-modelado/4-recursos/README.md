# Recursos — Semana 03

## Documentación Oficial de Blender

- **Modifier Reference** — Lista completa de modificadores con parámetros
  `https://docs.blender.org/manual/en/latest/modeling/modifiers/index.html`

- **Subdivision Surface** — Parámetros y algoritmos
  `https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/subdivision_surface.html`

- **Mirror Modifier**
  `https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/mirror.html`

- **Array Modifier**
  `https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/array.html`

- **Solidify Modifier**
  `https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/solidify.html`

- **Boolean Modifier**
  `https://docs.blender.org/manual/en/latest/modeling/modifiers/generate/booleans.html`

## Modificadores desde bpy

```python
import bpy

obj = bpy.context.active_object

# Añadir modificador
mod = obj.modifiers.new(name="SubSurf", type='SUBSURF')
mod.levels = 2
mod.render_levels = 3

# Listar modificadores
for m in obj.modifiers:
    print(f"{m.name}: {m.type}")

# Aplicar modificador
bpy.ops.object.modifier_apply(modifier="SubSurf")

# Reordenar en el stack
bpy.ops.object.modifier_move_up(modifier="Mirror")
bpy.ops.object.modifier_move_down(modifier="Array")
```

## Tipos de modificadores disponibles en bpy

```python
# Los tipos se pasan como string a modifiers.new(type=...)
# Generate:
'ARRAY', 'BEVEL', 'BOOLEAN', 'BUILD', 'DECIMATE',
'EDGE_SPLIT', 'MASK', 'MIRROR', 'MULTIRES',
'REMESH', 'SCREW', 'SKIN', 'SOLIDIFY',
'SUBSURF', 'TRIANGULATE', 'WELD', 'WIREFRAME'

# Deform:
'ARMATURE', 'CAST', 'CURVE', 'DISPLACE',
'HOOK', 'LATTICE', 'MESH_DEFORM', 'SHRINKWRAP',
'SIMPLE_DEFORM', 'SMOOTH', 'WAVE'
```

## Recursos Complementarios

- **Blender Guru — Modifiers Explained** (YouTube) — overview de los principales modificadores
- **Grant Abbitt — Non-Destructive Modeling** — workflow completo con modificadores
- **Modifier Keys** (plugin gratuito) — visualiza el stack y sus dependencias
