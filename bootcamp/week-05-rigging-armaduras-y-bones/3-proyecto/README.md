# Proyecto Semana 05: El Brazo Robótico BC

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## Descripción

Construye el rig de un brazo robótico con 3 bones (UpperArm, Forearm, Hand),
un IK constraint funcional, un pole target y un Limit Rotation en cada articulación.
Demuestra el rig en 3 poses distintas.

**Tiempo estimado:** 1.5 horas

---

## Especificaciones

| Elemento | Requisito |
|----------|-----------|
| Bones | UpperArm, Forearm, Hand — correctamente nombrados y conectados |
| IK Target | Empty "IK_Hand" como destino de la cadena |
| Pole Target | Empty "IK_Elbow" que orienta el codo |
| Limit Rotation | En UpperArm: limitar eje Z ±90°. En Forearm: limitar eje Z 0°-150° |
| Poses | 3 screenshots distintos (reposo, doblado, extendido) |

---

## Instrucciones

### 1. El Rig

```
Edit Mode:
UpperArm: (0, 0, 1.5) → (0.5, 0, 1.5)  — 0.5 unidades en X
Forearm:  (0.5, 0, 1.5) → (1.0, 0.02, 1.5)  — ligero ángulo para el solver
Hand:     (1.0, 0.02, 1.5) → (1.2, 0.02, 1.5)  — 0.2 unidades
```

Activa `Armature Properties > Viewport Display > Names`.

### 2. Los Targets

```
Shift+A > Empty > Plain Axes → "IK_Hand"   — en (1.0, 0, 1.5)
Shift+A > Empty > Plain Axes → "IK_Elbow"  — en (0.5, 0.5, 1.5)
```

### 3. IK Constraint (en "Hand")

```
Chain Length: 3
Target: IK_Hand
Pole Target: IK_Elbow
Pole Angle: ajustar hasta que el codo quede orientado correctamente
```

### 4. Limit Rotation

En "UpperArm" (Pose Mode → Bone Constraints):
```
Limit Rotation — Use Limit Z: Min=-1.5708 (-90°), Max=1.5708 (90°)
```

En "Forearm":
```
Limit Rotation — Use Limit Z: Min=0°, Max=2.618 (150°)
```

### 5. Verificación

```python
import bpy

arm_obj = bpy.context.active_object
print("=== Verificación del Brazo Robótico BC ===\n")

for bone_name in ["UpperArm", "Forearm", "Hand"]:
    if bone_name not in arm_obj.pose.bones:
        print(f"  ❌ Bone '{bone_name}' no encontrado")
        continue
    pbone = arm_obj.pose.bones[bone_name]
    constraints = [c.type for c in pbone.constraints]
    print(f"  ✓ {bone_name}: {constraints if constraints else ['sin constraints']}")

# Verificar IK
hand = arm_obj.pose.bones.get("Hand")
if hand:
    ik = next((c for c in hand.constraints if c.type == 'IK'), None)
    if ik:
        print(f"\n  ✓ IK: target={ik.target.name if ik.target else 'None'}, chain={ik.chain_count}")
        print(f"     pole={ik.pole_target.name if ik.pole_target else 'None'}")
    else:
        print("\n  ❌ No se encontró constraint IK en Hand")
```

---

## Entregables

```
brazo-robotico-bc.blend
pose-01-reposo.png
pose-02-doblado.png
pose-03-extendido.png
```
