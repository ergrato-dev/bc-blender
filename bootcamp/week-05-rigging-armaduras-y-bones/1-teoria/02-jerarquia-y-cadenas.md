# Jerarquía y Cadenas de Bones

## Objetivos

- Entender la relación parent-child entre bones
- Construir cadenas de bones para extremidades
- Configurar el bone roll correctamente
- Leer jerarquías desde bpy

---

## Jerarquía Parent-Child

Un bone puede ser **parent** (padre) de otro bone (child/hijo).
Cuando un parent se rota, todos sus children rotan con él.

![Jerarquía del rig: root → spine → arm → forearm → hand](../0-assets/02-jerarquia-rig.svg)

La jerarquía típica de un personaje humano:

```
ROOT
└── Hips
    ├── Spine_01
    │   ├── Spine_02
    │   │   ├── Chest
    │   │   │   ├── Shoulder.L → UpperArm.L → Forearm.L → Hand.L
    │   │   │   └── Shoulder.R → UpperArm.R → Forearm.R → Hand.R
    │   │   └── Neck → Head
    ├── UpperLeg.L → LowerLeg.L → Foot.L → Toe.L
    └── UpperLeg.R → LowerLeg.R → Foot.R → Toe.R
```

---

## Connected vs Parented

| Tipo | Comportamiento |
|------|---------------|
| **Connected** | El head del hijo está unido al tail del parent. Mover el parent mueve el hijo. El hijo no puede tener posición propia. |
| **Parented (no connected)** | El hijo hereda la rotación del parent pero puede tener su propia posición. |

**Conectar en Edit Mode:**
Selecciona el hijo → Bone Properties → **Connected** ✓

O al extrudir con `E`: el bone nuevo siempre es connected por defecto.

**Desconectar:**
En Edit Mode, selecciona el bone hijo → desactiva Connected.
El bone mantiene la jerarquía pero puede separarse del parent.

---

## Bone Roll

El **roll** es la rotación del bone alrededor de su propio eje largo (eje Y del bone).
Afecta a la orientación de los ejes X y Z locales del bone, lo que determina:
- El eje de rotación "natural" de la articulación
- La dirección en que funciona el IK
- La dirección del peso al hacer weight painting

**Recalcular roll automáticamente:**
Edit Mode → selecciona bones → `Ctrl+N` → elige la orientación de referencia:
- **Global +Z axis** — el eje X del bone apunta hacia arriba del mundo
- **Active Bone** — usa el roll del bone activo como referencia
- **View axis** — usa el eje de la vista actual

**Roll incorrecto:** las articulaciones giran en ejes inesperados en Pose Mode.
**Solución:** recalcular el roll antes de hacer weight painting o IK.

---

## Cadenas para Extremidades

Para un brazo típico:

```
Edit Mode:
1. Posiciona el UpperArm con head en el hombro, tail en el codo
2. E desde el tail → Forearm (head en codo, tail en muñeca)
3. E desde el tail → Hand (head en muñeca, tail en las yemas)
4. Parent los tres bones al Spine si aplica

Comprobación:
- UpperArm.head = posición del hombro
- UpperArm.tail = Forearm.head = posición del codo (connected)
- Forearm.tail = Hand.head = posición de la muñeca (connected)
```

---

## Bone Layers (Blender 3.x) y Bone Collections (Blender 4+)

Blender 4.0 introdujo **Bone Collections** para organizar bones en grupos:

```python
# Blender 4.0+
arm = bpy.data.armatures["BC_Rig"]

# Crear colección
col = arm.collections.new("Deform Bones")
col2 = arm.collections.new("Control Bones")

# Asignar bone a colección
bone = arm.bones["UpperArm.L"]
col.assign(bone)
```

---

## bpy — Leer la Jerarquía

```python
import bpy

arm_obj = bpy.data.objects["BC_Rig"]
arm = arm_obj.data

def print_hierarchy(bone, indent=0):
    prefix = "  " * indent + ("└── " if indent > 0 else "")
    print(f"{prefix}{bone.name}")
    for child in bone.children:
        print_hierarchy(child, indent + 1)

# Imprimir jerarquía desde los root bones (sin parent)
print("=== Jerarquía del rig ===")
for bone in arm.bones:
    if bone.parent is None:
        print_hierarchy(bone)
```

Output esperado:
```
=== Jerarquía del rig ===
ROOT
  └── Hips
      └── UpperArm.L
          └── Forearm.L
              └── Hand.L
```

---

## Checklist de Verificación

- [ ] Entiendo la diferencia entre Connected y Parented
- [ ] Puedo construir una cadena de 3 bones (upper → forearm → hand)
- [ ] Sé recalcular el bone roll con `Ctrl+N`
- [ ] Puedo leer la jerarquía de bones desde bpy con `.parent` y `.children`
- [ ] Entiendo por qué el roll importa para IK y weight painting
