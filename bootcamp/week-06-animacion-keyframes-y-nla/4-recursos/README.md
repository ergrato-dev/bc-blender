# Recursos — Semana 06

## Documentación Oficial de Blender

- **Keyframes** — Insertar y gestionar keyframes
  `https://docs.blender.org/manual/en/latest/animation/keyframes/index.html`

- **Graph Editor** — FCurves e interpolación
  `https://docs.blender.org/manual/en/latest/editors/graph_editor/index.html`

- **NLA Editor** — Non-Linear Animation
  `https://docs.blender.org/manual/en/latest/editors/nla/index.html`

- **Drivers** — Animación procedural con expresiones
  `https://docs.blender.org/manual/en/latest/animation/drivers/index.html`

## Atajos de Animación

| Acción | Atajo |
|--------|-------|
| Insertar keyframe | `I` (menú) o `Ctrl+I` (automático) |
| Eliminar keyframe | `Alt+I` |
| Insertar keyframe LocRotScale | `I > LocRotScale` |
| Play/Pause | `Space` |
| Ir al frame siguiente con keyframe | `↑` / `↓` (en Timeline) |
| Jump to start/end | `Shift+←` / `Shift+→` |
| Cambiar interpolación (Graph Ed.) | `T` |
| Cambiar handle type (Graph Ed.) | `V` |
| Auto smooth handles | `Shift+H` |
| Escalar keyframes (Dope Sheet) | `S` |

## bpy — Animación API

```python
import bpy

obj = bpy.context.active_object
scene = bpy.context.scene

# Insertar keyframe
scene.frame_set(1)
obj.location = (0, 0, 0)
obj.keyframe_insert(data_path="location", frame=1)

scene.frame_set(24)
obj.location = (5, 0, 0)
obj.keyframe_insert(data_path="location", frame=24)

# Acceder a la action
action = obj.animation_data.action
print(f"Action: {action.name}")

# Listar FCurves
for fc in action.fcurves:
    print(f"  {fc.data_path}[{fc.array_index}]: {len(fc.keyframe_points)} keyframes")

# Cambiar interpolación de todos los keyframes
for fc in action.fcurves:
    for kp in fc.keyframe_points:
        kp.interpolation = 'BEZIER'  # 'LINEAR', 'CONSTANT'

# Añadir driver
obj.driver_add("rotation_euler", 2)  # eje Z
driver = obj.animation_data.drivers[-1].driver
driver.type = 'SCRIPTED'
driver.expression = "var * 0.017453"  # grados a radianes

var = driver.variables.new()
var.name = "var"
var.targets[0].id = obj
var.targets[0].data_path = '["amplitude"]'
```

## Recursos Complementarios

- **12 Principios de la Animación** (The Animator's Survival Kit) — Richard Williams
- **Animation Fundamentals** — Blender Studio Open Movies
- **Graph Editor Masterclass** — Blender Guru (YouTube)
