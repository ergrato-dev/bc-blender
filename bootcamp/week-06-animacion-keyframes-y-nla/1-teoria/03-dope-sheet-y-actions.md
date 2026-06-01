# Dope Sheet y Actions

## Objetivos

- Usar el Dope Sheet para gestionar keyframes de toda la escena
- Entender qué es una Action y cómo separarla del objeto
- Crear, renombrar y cambiar entre Actions
- Gestionar Actions desde bpy

---

## El Dope Sheet

El Dope Sheet es un editor que muestra **todos los keyframes** de los objetos
seleccionados como diamantes en una línea de tiempo, agrupados por canal.

Es más completo que el Timeline para:
- Ver keyframes de múltiples objetos a la vez
- Mover bloques de keyframes en el tiempo
- Seleccionar y manipular keyframes en masa
- Ver en qué frame está cada keyframe exactamente

**Acceder:** `Shift+F12` o cambiar el editor a "Dope Sheet".

### Operaciones en el Dope Sheet

| Atajo | Acción |
|-------|--------|
| `A` | Seleccionar todos los keyframes |
| `G X 10 Enter` | Mover keyframes 10 frames adelante |
| `S 2 Enter` | Escalar keyframes x2 (más lentos) |
| `S 0.5 Enter` | Escalar keyframes x0.5 (más rápidos) |
| `X` | Eliminar keyframes seleccionados |
| `Ctrl+D` | Duplicar keyframes |

---

## ¿Qué es una Action?

Una **Action** es un bloque de datos de Blender que almacena todas las FCurves
(y por tanto todos los keyframes) de un objeto o armadura.

Un objeto puede tener múltiples Actions — por ejemplo, un personaje podría tener:
- `idle_action` — animación de respiración en reposo
- `walk_cycle` — ciclo de caminar
- `jump_action` — animación de salto
- `attack_01` — primera variante de ataque

Solo **una Action es activa** a la vez, pero el NLA Editor permite combinarlas.

---

## Gestionar Actions

### Selector de Action

En el Dope Sheet (modo Action Editor) o en Animation Properties:
El selector de Action muestra la Action activa.
Click en el nombre → menú desplegable con todas las Actions existentes.

### Crear una Action nueva

Click en el `+` junto al selector → crea una Action vacía.
O: duplica la actual con el botón de copiar (📋).

### Separar del objeto (fake user)

Por defecto, si una Action no está asignada a ningún objeto, Blender la elimina
al cerrar el archivo. Para protegerla:

En el selector de Action → activa el botón `F` (Fake User).
Esto incrementa el user count, protegiendo la Action de ser eliminada.

```python
action = bpy.data.actions["idle_action"]
action.use_fake_user = True
```

---

## Actions en bpy

```python
import bpy

obj = bpy.context.active_object

# Acceder a la action activa
action = obj.animation_data.action
print(f"Action activa: {action.name if action else 'ninguna'}")

# Crear animation_data si no existe
if not obj.animation_data:
    obj.animation_data_create()

# Crear nueva action
new_action = bpy.data.actions.new(name="idle_action")
obj.animation_data.action = new_action

# Listar todas las actions en el archivo
print("\nTodas las Actions:")
for a in bpy.data.actions:
    print(f"  {a.name} — usuarios: {a.users} — fake user: {a.use_fake_user}")

# Cambiar a otra action
if "walk_cycle" in bpy.data.actions:
    obj.animation_data.action = bpy.data.actions["walk_cycle"]

# Copiar keyframes de una action a otra
source = bpy.data.actions["idle_action"]
target = bpy.data.actions.new("idle_action_copy")
for fc in source.fcurves:
    new_fc = target.fcurves.new(
        data_path=fc.data_path,
        index=fc.array_index
    )
    for kp in fc.keyframe_points:
        new_kp = new_fc.keyframe_points.insert(kp.co.x, kp.co.y)
        new_kp.interpolation = kp.interpolation
```

---

## Checklist de Verificación

- [ ] Sé abrir el Dope Sheet y ver los keyframes agrupados por canal
- [ ] Puedo mover y escalar bloques de keyframes en el Dope Sheet
- [ ] Entiendo qué es una Action y para qué sirve el Fake User
- [ ] Sé crear, renombrar y cambiar entre Actions desde la interfaz
- [ ] Puedo gestionar Actions desde bpy con `animation_data.action`
