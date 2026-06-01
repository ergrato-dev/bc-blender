# Ejercicio 03: IK Chain — Brazo con Cinemática Inversa

**Duración estimada:** 55 minutos
**Entregable:** captura del brazo en pose IK con pole target

---

## Qué vas a practicar

- Configurar una cadena IK de 3 bones
- Posicionar el IK target y el pole target
- Comparar FK vs IK en el mismo rig

---

## Paso 1: Crear el Rig del Brazo (15 min)

1. Escena en blanco → `Shift+A > Armature`
2. Edit Mode, construye 3 bones en línea:
   - "UpperArm": head (0, 0, 1.5), tail (0.5, 0, 1.5)
   - "Forearm": head (0.5, 0, 1.5), tail (1.0, 0, 1.5) — connected al anterior
   - "Hand": head (1.0, 0, 1.5), tail (1.2, 0, 1.5) — connected al anterior

3. Dobla ligeramente el codo (para que el solver IK sepa en qué dirección doblar):
   Mueve el tail de UpperArm ligeramente: (0.5, 0.05, 1.5)
   Esto crea un ángulo inicial que guía al solver.

---

## Paso 2: Crear los Targets (10 min)

Object Mode:
1. `Shift+A > Empty > Plain Axes` — nombra "IK_Hand"
   Posiciona en (1.0, 0, 1.5) (donde está la mano)
2. `Shift+A > Empty > Plain Axes` — nombra "IK_Elbow"
   Posiciona en (0.5, 0.5, 1.5) (delante del codo, será el pole target)

---

## Paso 3: Configurar el IK Constraint (15 min)

Object Mode → selecciona la armadura → Pose Mode:

Selecciona "Hand":
1. Bone Properties → Bone Constraints → Add → **Inverse Kinematics**
2. Target: Empty "IK_Hand"
3. Chain Length: 3 (Hand + Forearm + UpperArm)
4. Pole Target: Empty "IK_Elbow"
5. Pole Angle: 0° (ajusta hasta que el codo apunte hacia adelante)

**Prueba FK vs IK:**
- Mueve "IK_Hand" → los 3 bones siguen automáticamente (IK)
- Desactiva el constraint (mute) → vuelves a FK manual

---

## Paso 4: Poses de Prueba (15 min)

Con el IK activo, crea y captura 3 poses:

1. **Pose reposo**: brazo extendido horizontalmente
2. **Pose doblado**: IK_Hand bajado, codo hacia adelante
3. **Pose arriba**: IK_Hand sobre la cabeza del rig

Para cada pose: mueve IK_Hand → ajusta IK_Elbow si hace falta.

Toma **captura** de la pose doblada con el pole target visible.

---

## Verificar desde bpy

```python
import bpy

arm_obj = bpy.data.objects["Armature"]
pbone = arm_obj.pose.bones["Hand"]

for c in pbone.constraints:
    if c.type == 'IK':
        print(f"IK Constraint: {c.name}")
        print(f"  Target: {c.target.name if c.target else 'None'}")
        print(f"  Chain Length: {c.chain_count}")
        print(f"  Pole Target: {c.pole_target.name if c.pole_target else 'None'}")
        print(f"  Pole Angle: {c.pole_angle:.2f} rad")
        print(f"  Iterations: {c.iterations}")
```

---

## Entregables

```
03-brazo-ik-pose.png
03-brazo-ik.blend
```
