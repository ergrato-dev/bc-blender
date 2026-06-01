# Ejercicio 02: Bone Constraints Básicos

**Duración estimada:** 55 minutos
**Entregable:** 2 capturas de constraints aplicados y funcionando

---

## Qué vas a practicar

- Copy Rotation entre dos bones
- Limit Rotation para restringir un eje
- Track To para que un bone apunte a un objeto

---

## Preparación

Abre `starter/escena-constraints.blend` — una armadura con 3 bones:
`Head`, `Eye.L` y `Eye.R`, más un Empty llamado `EyeTarget`.

O créalos manualmente: armadura con head en (0,0,1.5) con dos bones de ojo
en (-0.15, 0, 1.6) y (0.15, 0, 1.6), más un Empty en (0, -1, 1.6).

---

## Paso 1: Track To — Ojos que Siguen al Target (20 min)

En Pose Mode, selecciona "Eye.L":

1. Bone Properties → Bone Constraints → Add → **Track To**
2. Target: la armadura (si el target es un bone dentro de la armadura)
   O Target: Empty "EyeTarget" (si es un objeto externo)
3. Track Axis: `TRACK_Y` (el eje Y del bone apuntará al target)
4. Up Axis: `UP_Z`

Repite para "Eye.R".

**Prueba:** mueve el Empty en Object Mode. Los ojos deben seguirlo.

Toma **captura 1**: ojos siguiendo al target en distintas posiciones.

---

## Paso 2: Limit Rotation — Restringir el Cuello (20 min)

Selecciona "Head" en Pose Mode:

1. Bone Properties → Bone Constraints → Add → **Limit Rotation**
2. Activa **Use Limit X** → Min: -0.436 rad (-25°), Max: 0.436 rad (25°)
3. Activa **Use Limit Z** → Min: -0.785 rad (-45°), Max: 0.785 rad (45°)
4. Space: Local

Prueba rotar Head con `R` — debe detenerse en los límites definidos.

Activa **Visualize Limits** en el constraint para ver las restricciones en el viewport.

---

## Paso 3: Copy Rotation — Bone que Sigue a Otro (15 min)

Añade dos bones nuevos: "CTRL_Head" y "DEF_Head" (uno de control, uno de deformación).

Configura "DEF_Head" con Copy Rotation de "CTRL_Head":
1. Selecciona "DEF_Head"
2. Add Constraint → **Copy Rotation**
3. Target: Armature | Bone: "CTRL_Head"
4. Space: Local / Local

Rota "CTRL_Head" → "DEF_Head" debe copiarlo.

Toma **captura 2**: los dos bones con Copy Rotation activo.

---

## Verificar desde bpy

```python
import bpy

arm_obj = bpy.context.active_object

for pbone in arm_obj.pose.bones:
    if pbone.constraints:
        print(f"\n{pbone.name}:")
        for c in pbone.constraints:
            print(f"  [{c.type}] {c.name} — influence: {c.influence:.2f} | muted: {c.mute}")
```

---

## Entregables

```
02-track-to-ojos.png
02-copy-rotation-bones.png
```
