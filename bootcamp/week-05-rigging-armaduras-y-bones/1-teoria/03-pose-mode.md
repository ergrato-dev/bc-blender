# Pose Mode

## Objetivos

- Operar Pose Mode para crear y guardar poses
- Entender la rest pose vs la pose actual
- Aplicar transformaciones a bones y limpiarlas
- Guardar poses en la pose library

---

## Edit Mode vs Pose Mode

Esta es la distinción más importante en rigging:

| | Edit Mode | Pose Mode |
|--|-----------|-----------|
| Qué editas | Forma del bone (head/tail position) | Rotación/posición del bone sobre la rest pose |
| Afecta a | La estructura del rig | Las animaciones y poses |
| Reversible | Solo con Undo | Sí, con `Alt+R/G/S` o Apply Pose as Rest |
| En bpy | `arm.edit_bones["nombre"]` | `arm_obj.pose.bones["nombre"]` |

**Regla de oro:**
- Forma del rig → Edit Mode
- Poses y animación → Pose Mode

---

## Transformaciones en Pose Mode

En Pose Mode, las mismas teclas que en Object Mode:

| Atajo | Acción |
|-------|--------|
| `G` | Mover bone (si está libre, no connected) |
| `R` | Rotar bone |
| `S` | Escalar bone (escala visual, no necesariamente deforma) |
| `R X 45 Enter` | Rotar 45° en eje X local |
| `Alt + R` | Limpiar rotación (volver a rest pose) |
| `Alt + G` | Limpiar posición |
| `Alt + S` | Limpiar escala |
| `I` | Insertar keyframe de la pose actual |
| `A` | Seleccionar todos los bones |

**Local vs Global en Pose Mode:**
Presiona `R X X` (doble X) para rotar en el eje X LOCAL del bone.
Esto es especialmente importante cuando el bone ya tiene roll.

---

## Rest Pose

La **rest pose** es la posición base de la armadura, definida en Edit Mode.
En Pose Mode, las transformaciones son **relativas a la rest pose**.

Si en Edit Mode el brazo apunta hacia arriba (0°) y en Pose Mode lo rotas 45°,
el resultado es el brazo a 45° del reposo.

**Cambiar la rest pose:**
Si ya tienes poses creadas y quieres cambiar la rest pose:
Pose Mode → `A` (seleccionar todo) → `Ctrl+A > Apply Pose as Rest Pose`

Esto "resetea" la rest pose a la pose actual. Cuidado: los keyframes existentes
quedarán desajustados.

---

## Selecting Bones en Pose Mode

| Atajo | Acción |
|-------|--------|
| `Click` | Seleccionar bone |
| `Shift+Click` | Añadir a selección |
| `A` | Seleccionar todos |
| `L` sobre bone | Seleccionar cadena conectada (linked) |
| `Ctrl+Click` | Seleccionar cadena hasta el clickeado |

---

## Pose Library

Blender 4+ tiene un sistema de **Pose Library** para guardar y aplicar poses:

En **Asset Browser** → categoría Poses, puedes guardar:
- La pose actual como asset
- Aplicar poses guardadas con un click

Desde bpy:
```python
import bpy

arm_obj = bpy.context.active_object

# Acceder a los pose bones
pose = arm_obj.pose
for pbone in pose.bones:
    print(f"{pbone.name}:")
    print(f"  rotation_euler: {pbone.rotation_euler[:]}")
    print(f"  location: {pbone.location[:]}")

# Rotar un bone desde Python
pbone = pose.bones["UpperArm.L"]
import mathutils
pbone.rotation_euler = mathutils.Euler((0, 0, 1.5708), 'XYZ')  # 90° en Z

# Insertar keyframe de la pose actual
bpy.ops.pose.select_all(action='SELECT')
bpy.ops.anim.keyframe_insert_menu(type='LocRotScale')
```

---

## Checklist de Verificación

- [ ] Sé cambiar entre Edit Mode y Pose Mode en una armadura
- [ ] Puedo rotar bones con `R` y limpiar con `Alt+R`
- [ ] Entiendo la diferencia entre rest pose y pose actual
- [ ] Sé seleccionar una cadena de bones con `Ctrl+Click`
- [ ] Puedo acceder a pose bones y sus rotaciones desde bpy
