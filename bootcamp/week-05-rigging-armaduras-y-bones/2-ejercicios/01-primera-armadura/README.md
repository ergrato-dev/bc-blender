# Ejercicio 01: Primera Armadura

**Duración estimada:** 40 minutos
**Entregable:** captura con bones nombrados en el Outliner

---

## Qué vas a practicar

- Crear una armadura y editar bones en Edit Mode
- Construir una jerarquía de 4 bones (columna simple)
- Nombrar bones y entender la jerarquía en el Outliner

---

## Paso 1: Crear la Armadura (10 min)

1. Escena en blanco, Object Mode
2. `Shift+A > Armature` — aparece un bone por defecto
3. Entra en Edit Mode (`Tab`)
4. El bone por defecto tiene head en (0,0,0) y tail en (0,0,1)

Renombra este bone:
- Doble click sobre "Bone" en el Outliner → escribe "Root"

---

## Paso 2: Construir la Cadena (20 min)

Con "Root" seleccionado (selecciona su tail — el extremo superior):

1. `E Z 0.5 Enter` — extruye "Spine_01" (0.5 unidades arriba)
2. El nuevo bone se nombra automáticamente "Bone". Renómbralo "Spine_01"
3. `E Z 0.5 Enter` — extruye "Spine_02"
4. Renombra a "Spine_02"
5. `E Z 0.3 Enter` — extruye "Head"
6. Renombra a "Head"

**Verificar la jerarquía:**
Activa `Armature Properties > Viewport Display > Names` para ver los nombres.
En el Outliner deberías ver:
```
Armature
  ├── Root
  │   └── Spine_01
  │       └── Spine_02
  │           └── Head
```

---

## Paso 3: Añadir Bones de Brazo (10 min)

Selecciona el tail de Spine_02. Vamos a añadir un brazo lateral:

1. `Shift+D` para duplicar el bone seleccionado
2. `G X 0.5 Enter` — mueve el bone duplicado lateralmente
3. Renombra "Shoulder.L"
4. Desde el tail de "Shoulder.L" → `E X 0.4 Enter` → "UpperArm.L"
5. Desde el tail de "UpperArm.L" → `E X 0.4 Enter` → "Forearm.L"

**Conectar Shoulder.L al Spine_02:**
Selecciona "Shoulder.L" → Bone Properties → Parent: Spine_02

Toma **captura** con los nombres visibles en el viewport y el Outliner.

---

## Paso 4: Inspeccionar desde bpy (10 min extra)

```python
import bpy

arm_obj = bpy.context.active_object
arm = arm_obj.data

print(f"Armadura: {arm_obj.name}")
print(f"Total bones: {len(arm.bones)}")
print()

for bone in arm.bones:
    parent_name = bone.parent.name if bone.parent else "None"
    print(f"{bone.name:15s} → parent: {parent_name}")
    print(f"  head: ({bone.head_local.x:.2f}, {bone.head_local.y:.2f}, {bone.head_local.z:.2f})")
    print(f"  tail: ({bone.tail_local.x:.2f}, {bone.tail_local.y:.2f}, {bone.tail_local.z:.2f})")
```

---

## Entregables

```
01-armadura-bones-nombrados.png
```
