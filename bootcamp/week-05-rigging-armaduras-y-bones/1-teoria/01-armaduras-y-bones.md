# Armaduras y Bones

## Objetivos

- Entender qué es una armadura y para qué sirve
- Conocer la anatomía de un bone (head, tail, roll)
- Saber cambiar entre Edit Mode y Pose Mode en una armadura
- Leer y escribir bones desde bpy

---

## ¿Qué es una Armadura?

Una **armadura** (armature) es un objeto especial de Blender que contiene
un conjunto de **bones** (huesos) organizados en jerarquía.

Su propósito es deformar un mesh siguiendo las transformaciones de los bones.
Un personaje 3D tiene dos objetos separados:
- El **mesh** (la malla visible del personaje)
- La **armadura** (el esqueleto invisible que lo controla)

![Anatomía de un bone: head, tail, roll, envelope](../0-assets/01-anatomia-bone.svg)

La armadura en bpy:
```python
arm_obj = bpy.context.active_object   # objeto armadura
arm = arm_obj.data                     # bpy.data.armatures["nombre"]
```

---

## Anatomía de un Bone

Un bone tiene:

| Elemento | Descripción |
|----------|-------------|
| **Head** | Punto de inicio del bone (extremo más delgado). Es el punto de rotación si el bone es root. |
| **Tail** | Punto de fin del bone (extremo más ancho). Cuando hay un bone hijo conectado, el tail es el head del hijo. |
| **Roll** | Rotación alrededor del eje longitudinal (eje Y del bone). Afecta la orientación de los ejes X y Z. |
| **Length** | Distancia entre Head y Tail. Se calcula automáticamente. |
| **Envelope** | Esfera de influencia sobre los vértices del mesh. Alternativa al weight painting. |

En la representación visual por defecto (octaédrica), el bone se muestra como
un diamante/pirámide apuntando de Head a Tail.

---

## Los Tres Modos de una Armadura

| Modo | Atajo | Qué puedes hacer |
|------|:-----:|-----------------|
| **Object Mode** | `Tab` desde Pose | Mover/escalar toda la armadura como objeto |
| **Edit Mode** | `Tab` desde Object | Editar la forma y jerarquía de los bones (posición del head/tail) |
| **Pose Mode** | `Ctrl+Tab` | Rotar/mover bones para crear poses |

**Regla fundamental:**
- La **forma del rig** (estructura) se edita en **Edit Mode**
- Las **poses** se crean en **Pose Mode**
- Nunca edites la forma en Pose Mode ni poses en Edit Mode

---

## Crear una Armadura

```
Object Mode → Shift+A → Armature
```

O desde bpy:
```python
bpy.ops.object.armature_add(location=(0, 0, 0))
arm_obj = bpy.context.active_object
```

Blender crea una armadura con un bone por defecto llamado "Bone".

---

## Editar Bones en Edit Mode

Una vez en Edit Mode de la armadura:

| Acción | Atajo |
|--------|-------|
| Seleccionar todo | `A` |
| Mover bone | `G` (igual que objetos) |
| Rotar bone | `R` |
| Extrudir un bone nuevo | `E` desde la punta (tail) del bone seleccionado |
| Subdividir bone | Click derecho → Subdivide |
| Duplicar bone | `Shift+D` |
| Eliminar bone | `X` |
| Mostrar nombre del bone | Armature Properties → Viewport Display → Names |

**Extrudir desde el Tail:**
La forma más natural de añadir un bone hijo es seleccionar el tail del bone parent
y hacer `E`. Blender crea automáticamente el nuevo bone conectado al parent.

---

## Propiedades del Bone

En Bone Properties (icono de hueso en Properties):

- **Name** — nombre del bone (crucial para bpy)
- **Connected** — el head está unido al tail del parent
- **Deform** — si este bone deforma el mesh
- **Use Inherit Rotation** — si hereda la rotación del parent
- **Layers** — en qué capa de bones aparece (para organización)

---

## Nombrar Bones

La convención estándar en producción:

```
UpperArm.L  — extremidad izquierda (Left)
UpperArm.R  — extremidad derecha (Right)
Spine_01    — huesos de columna numerados
DEF_Head    — prefijo DEF para deform bones
CTRL_Hand   — prefijo CTRL para control bones
MCH_IK_Arm  — prefijo MCH para mechanism bones (internos)
```

En bpy, acceder bones por nombre:
```python
arm = bpy.data.armatures["BC_Rig"]
bone = arm.bones["UpperArm.L"]
print(f"Head: {bone.head_local}")
print(f"Tail: {bone.tail_local}")
print(f"Length: {bone.length}")
```

---

## Checklist de Verificación

- [ ] Sé crear una armadura y entrar en Edit Mode
- [ ] Puedo añadir bones con `E` desde el tail
- [ ] Entiendo la diferencia entre Edit Mode y Pose Mode
- [ ] Sé nombrar bones con la convención .L / .R
- [ ] Puedo acceder a bones desde bpy por nombre
