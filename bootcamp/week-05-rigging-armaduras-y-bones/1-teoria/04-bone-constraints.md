# Bone Constraints

## Objetivos

- Entender qué son los bone constraints y para qué sirven los riggers
- Aplicar los constraints más comunes: Copy Rotation, Limit Rotation, Track To, Copy Location
- Gestionar constraints desde bpy

---

## ¿Qué son los Bone Constraints?

Un **bone constraint** es una regla que limita o dirige el comportamiento de
un bone en Pose Mode. Son la herramienta principal del rigger para:

- Que un bone siga automáticamente a otro
- Que una articulación no supere cierto ángulo
- Que un bone apunte siempre hacia un objeto

Los constraints se añaden en **Bone Properties → Bone Constraints → Add Bone Constraint**.
Solo están disponibles en **Pose Mode**.

---

## Copy Rotation

Copia la rotación de otro bone o de un objeto.

**Uso típico:** un bone de control (CTRL) que se rota manualmente,
y otro bone (DEF) que lo sigue automáticamente.

Parámetros:
| Parámetro | Descripción |
|-----------|-------------|
| **Target** | El objeto o armatura de referencia |
| **Bone** | El bone dentro del target (si es armatura) |
| **Space** | En qué espacio se copian los valores (Local, World, Pose) |
| **Influence** | Cuánto del constraint aplica (0 = off, 1 = full) |

```python
import bpy

arm_obj = bpy.context.active_object
pbone = arm_obj.pose.bones["Hand.L"]

c = pbone.constraints.new(type='COPY_ROTATION')
c.target = arm_obj          # misma armadura
c.subtarget = "CTRL_Hand.L" # bone de control
c.use_x = True
c.use_y = True
c.use_z = True
c.target_space = 'LOCAL'
c.owner_space = 'LOCAL'
c.influence = 1.0
```

---

## Limit Rotation

Restringe la rotación del bone a rangos definidos en cada eje.

**Uso típico:** una articulación de rodilla que solo puede doblarse entre 0° y 160°.

```python
c = pbone.constraints.new(type='LIMIT_ROTATION')
c.use_limit_x = True
c.min_x = 0.0            # 0 grados mínimo
c.max_x = 2.792          # 160 grados máximo (en radianes)
c.use_limit_y = False
c.use_limit_z = False
c.owner_space = 'LOCAL'
```

---

## Track To

El bone apunta su eje seleccionado hacia el objeto target, girando en todo momento.

**Uso típico:** ojos que siguen a un objeto, cabeza que mira hacia un target,
arma que apunta a un enemigo.

```python
c = pbone.constraints.new(type='TRACK_TO')
c.target = bpy.data.objects["EyeTarget"]
c.track_axis = 'TRACK_Y'   # qué eje del bone apunta al target
c.up_axis = 'UP_Z'         # qué eje queda "hacia arriba"
```

---

## Copy Location

El bone se mueve para quedar en la misma posición que el target.

```python
c = pbone.constraints.new(type='COPY_LOCATION')
c.target = bpy.data.objects["LocationMarker"]
c.use_x = True
c.use_y = True
c.use_z = True
c.influence = 1.0
```

---

## Damped Track

Versión simplificada de Track To — apunta el eje Y del bone al target
de la forma más suave posible (menos problemas de gimbal lock).

---

## Child Of

El bone se comporta como hijo del target (hereda su transformación).

**Uso típico:** un objeto que el personaje "sostiene" — se mueve con la mano.

```python
c = pbone.constraints.new(type='CHILD_OF')
c.target = bpy.data.objects["PropObject"]
c.influence = 1.0  # 0 = lo suelta, 1 = lo sostiene
```

---

## Stack de Constraints

Los constraints se aplican en orden de arriba a abajo (igual que el modifier stack).
El **Influence** de cada constraint controla cuánto se aplica.

**Blend entre constraints:**
Usando Influence con drivers o keyframes puedes hacer transiciones suaves
entre dos comportamientos del mismo bone.

---

## Gestionar Constraints desde bpy

```python
import bpy

arm_obj = bpy.context.active_object
pbone = arm_obj.pose.bones["UpperArm.L"]

# Listar constraints
for c in pbone.constraints:
    print(f"{c.name}: {c.type} (influence={c.influence:.2f})")

# Eliminar un constraint
c = pbone.constraints.get("Copy Rotation")
if c:
    pbone.constraints.remove(c)

# Cambiar influence de todos los constraints
for c in pbone.constraints:
    c.influence = 0.5

# Mute (desactivar temporalmente) un constraint
c = pbone.constraints[0]
c.mute = True
```

---

## Checklist de Verificación

- [ ] Sé añadir un Copy Rotation desde Pose Mode → Bone Properties
- [ ] Puedo configurar Limit Rotation con rangos en radianes
- [ ] Sé usar Track To para que un bone mire a un objeto
- [ ] Entiendo que los constraints solo funcionan en Pose Mode
- [ ] Puedo gestionar constraints (añadir, eliminar, mute) desde bpy
