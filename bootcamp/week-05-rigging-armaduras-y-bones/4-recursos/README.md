# Recursos — Semana 05

## Documentación Oficial de Blender

- **Armatures** — Referencia completa del sistema de armaduras
  `https://docs.blender.org/manual/en/latest/animation/armatures/index.html`

- **Bone Constraints** — Todos los bone constraints disponibles
  `https://docs.blender.org/manual/en/latest/animation/constraints/index.html`

- **Inverse Kinematics** — Configuración de cadenas IK
  `https://docs.blender.org/manual/en/latest/animation/armatures/posing/bone_constraints/inverse_kinematics/index.html`

## Atajos de Rigging

| Acción | Atajo |
|--------|-------|
| Añadir armadura | `Shift+A > Armature` |
| Entrar Edit Mode (armadura) | `Tab` |
| Extrudir bone | `E` (desde la punta del bone) |
| Subdividir bone | Click derecho → Subdivide |
| Duplicar bone | `Shift+D` |
| Entrar Pose Mode | `Ctrl+Tab` o selector de modo |
| Seleccionar cadena | `L` sobre un bone |
| Clear pose (rot/loc/scale) | `Alt+R`, `Alt+G`, `Alt+S` |
| Añadir constraint | Pose Mode → Bone Properties → Constraints → Add |
| IK desde menú | Pose Mode → `Shift+I` |

## bpy — Rigging API

```python
import bpy

# Crear armadura
bpy.ops.object.armature_add()
arm_obj = bpy.context.active_object
arm_obj.name = "BC_Arm"
arm = arm_obj.data

# Acceder a bones en Edit Mode
bpy.ops.object.mode_set(mode='EDIT')
bones = arm.edit_bones

# Añadir bone
bone = bones.new("UpperArm")
bone.head = (0, 0, 0)
bone.tail = (0, 0, 1)
bone.roll = 0

# Añadir bone hijo conectado
forearm = bones.new("Forearm")
forearm.head = bone.tail
forearm.tail = (0, 0, 2)
forearm.parent = bone
forearm.use_connect = True

bpy.ops.object.mode_set(mode='OBJECT')

# Acceder a pose bones y añadir constraint IK
bpy.ops.object.mode_set(mode='POSE')
pose_bone = arm_obj.pose.bones["Forearm"]
ik = pose_bone.constraints.new(type='IK')
ik.chain_count = 2
ik.target = bpy.data.objects["IK_Target"]

# Listar constraints de un bone
for c in pose_bone.constraints:
    print(f"{c.name}: {c.type}")
```

## Recursos Complementarios

- **Rigify** — Add-on oficial de Blender para rigs de personaje completos en un clic
  `Edit > Preferences > Add-ons > Rigify`
- **Blenrig** — Rig avanzado de producción (open source)
- **Blender Studio — Rigging** — tutoriales oficiales de producción
  `https://studio.blender.org`
