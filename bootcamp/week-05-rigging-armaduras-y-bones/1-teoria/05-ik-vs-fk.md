# IK vs FK: Cinemática Inversa y Directa

## Objetivos

- Entender la diferencia conceptual entre FK e IK
- Configurar una cadena IK con IK target y pole target
- Saber cuándo un rigger usa FK y cuándo IK
- Controlar cadenas IK desde bpy

---

## Forward Kinematics (FK)

En **FK**, cada bone se rota individualmente empezando por la raíz.
Para levantar la mano, el animador rota: hombro → codo → muñeca.

**Ventajas de FK:**
- Control preciso de cada articulación
- Ideal para poses de arco y flujo natural (brazos al caminar, cola de animal)
- Sin efectos secundarios inesperados

**Desventajas de FK:**
- Lento para posicionar el extremo en un punto exacto del espacio
- Requiere mucho ajuste para que la mano toque un objeto específico

![IK vs FK: comparación visual](../0-assets/03-ik-vs-fk.svg)

---

## Inverse Kinematics (IK)

En **IK**, el animador mueve el **extremo de la cadena** (la mano) y Blender
calcula automáticamente los ángulos del codo y el hombro para alcanzarla.

**Ventajas de IK:**
- Posicionar la mano/pie en un punto exacto es inmediato
- Ideal para pies plantados en el suelo, manos agarrando objetos
- Los personajes "anclan" sus extremidades naturalmente

**Desventajas de IK:**
- Menos control artístico sobre la forma del arco
- Puede producir poses poco naturales sin pole target configurado
- Más complejo de configurar

---

## Configurar una Cadena IK

### 1. El IK Target (Empty)

Crea un Empty que será el punto de destino de la cadena:
```
Object Mode → Shift+A → Empty → Plain Axes
Posiciona donde quieres que llegue la mano
Nombra: "IK_Hand.L"
```

### 2. El Bone IK Constraint

En Pose Mode, selecciona el **último bone de la cadena** (Hand o Forearm):
```
Bone Properties → Bone Constraints → Add → Inverse Kinematics
Target: Armature o Empty
Chain Length: número de bones que participan (2 = Forearm + UpperArm)
```

Desde bpy:
```python
import bpy

arm_obj = bpy.context.active_object
pbone = arm_obj.pose.bones["Forearm.L"]

ik = pbone.constraints.new(type='IK')
ik.target = bpy.data.objects["IK_Hand.L"]   # Empty externo
ik.chain_count = 2   # Forearm + UpperArm
ik.use_rotation = False
```

### 3. El Pole Target

Sin pole target, el solver IK no sabe en qué dirección debe doblar el codo.
El pole target es un objeto o bone que indica la dirección del codo.

```python
ik.pole_target = bpy.data.objects["IK_ElbowPole.L"]
ik.pole_angle = 0  # ángulo de compensación (puede requerir ajuste)
```

**Posición del pole target:**
El pole target debe estar en el plano en el que quieres que se doble la articulación:
- Codo: delante del brazo (hacia la cámara)
- Rodilla: detrás de la rodilla (hacia atrás)

---

## Chain Count

El `chain_count` define cuántos bones participan en la resolución IK,
contando hacia arriba desde el bone que tiene el constraint:

```
Chain Count = 0 → toda la cadena hasta la raíz
Chain Count = 1 → solo el bone actual
Chain Count = 2 → el bone + su parent
Chain Count = 3 → el bone + 2 padres
```

---

## FK/IK Blend

Los rigs de producción suelen tener **ambos sistemas** (FK e IK) y un control
que permite mezclar entre ellos (IK/FK Blend).

Implementación típica:
- IK bones: resuelven la cadena mediante constraint IK
- FK bones: rotan manualmente, en capas separadas
- Un driver o Custom Property controla qué sistema está activo

```python
# Añadir custom property al bone para controlar el blend
pbone = arm_obj.pose.bones["CTRL_Hand.L"]
pbone["IK_FK_Blend"] = 1.0  # 0 = FK, 1 = IK

# Los constraints pueden usar este valor en su Influence
ik_constraint.influence = pbone["IK_FK_Blend"]
```

---

## Cuándo Usa Cada Sistema el Animador

| Situación | FK | IK |
|-----------|:--:|:--:|
| Brazo al caminar (swing) | ✓ | |
| Mano agarrando un pomo de puerta | | ✓ |
| Pie plantado en el suelo | | ✓ |
| Gesto expresivo del brazo | ✓ | |
| Personaje apoyado en una pared | | ✓ |
| Cola de un animal | ✓ | |
| Mano sosteniendo una espada | | ✓ |

---

## Checklist de Verificación

- [ ] Entiendo la diferencia conceptual entre FK e IK
- [ ] Puedo añadir un IK constraint a un bone desde Pose Mode
- [ ] Sé configurar el chain count correcto
- [ ] Entiendo para qué sirve el pole target
- [ ] Sé cuándo un animador usaría FK vs IK
- [ ] Puedo crear un IK constraint desde bpy
