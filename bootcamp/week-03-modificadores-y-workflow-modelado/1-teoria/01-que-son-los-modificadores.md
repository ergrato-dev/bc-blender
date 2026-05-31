# Qué Son los Modificadores

## Objetivos

- Entender qué es un modificador y qué ventajas aporta sobre editar geometría
- Operar el modifier stack: añadir, reordenar, activar/desactivar, aplicar
- Comprender por qué el orden del stack importa

---

## ¿Qué es un Modificador?

Un modificador es una **operación no-destructiva** aplicada sobre el mesh de un objeto.
En lugar de editar la geometría directamente, el modificador la transforma en tiempo real
y puede ajustarse, desactivarse o eliminarse en cualquier momento.

![Modifier stack: concepto de apilado](../0-assets/01-modifier-stack.svg)

La diferencia fundamental con editar en Edit Mode:

| | Edit Mode | Modificador |
|--|-----------|------------|
| Resultado | Geometría modificada permanentemente | Geometría transformada en tiempo real |
| Reversible | Solo con Undo | Siempre (ajustar o eliminar) |
| Paramétrico | No | Sí — los valores son editables |
| Para bpy | Requiere BMesh | `obj.modifiers.new(...)` |

---

## El Modifier Stack

Blender aplica los modificadores en orden de **arriba a abajo** del stack.
El resultado de cada modificador es la entrada del siguiente.

```
Mesh original
     ↓
[Mirror]         ← duplica la geometría
     ↓
[Subdivision]    ← subdivide la geometría ya duplicada
     ↓
[Solidify]       ← añade grosor al resultado subdividido
     ↓
Mesh final (solo visible, no guardado hasta Apply)
```

**Cambiar el orden cambia el resultado.** En el ejemplo anterior:
- Mirror → SubDiv → Solidify = correcto (dobla, suaviza, da grosor)
- SubDiv → Mirror → Solidify = el mirror actúa sobre la malla ya subdividida
- Solidify → Mirror → SubDiv = el solidify actúa sobre el mesh original sin duplicar

### Regla práctica de orden

Para la mayoría de workflows de producción:
```
1. Mirror         (duplicar primero, para que todo lo siguiente afecte al conjunto)
2. Array          (repetir el resultado del mirror)
3. Subdivision    (suavizar el resultado de las repeticiones)
4. Solidify       (dar grosor al resultado suavizado)
5. Bevel          (biselar bordes del resultado final)
```

---

## Panel de Modificadores

En el panel **Properties** (icono de llave inglesa), cada modificador tiene:

| Control | Función |
|---------|---------|
| ▾ (nombre) | Colapsar / expandir parámetros |
| 👁 | Mostrar/ocultar en viewport |
| 📷 | Activar/desactivar en render |
| ✏️ | Activar en Edit Mode |
| ↑ ↓ | Reordenar en el stack |
| ✕ | Eliminar el modificador |
| **Apply** | Convertir en geometría permanente |

---

## Añadir y Gestionar Modificadores

**Desde la interfaz:**
En Properties → Modifier Properties (icono llave inglesa) → `Add Modifier`.

**Desde bpy:**
```python
import bpy

obj = bpy.context.active_object

# Añadir modificador
mod = obj.modifiers.new(name="Mirror", type='MIRROR')
mod.use_axis[0] = True   # eje X
mod.use_axis[1] = False  # eje Y
mod.use_axis[2] = False  # eje Z
mod.use_mirror_merge = True
mod.merge_threshold = 0.001

# Listar todos los modificadores del objeto
for m in obj.modifiers:
    print(f"  {m.name} ({m.type}) — visible: {m.show_viewport}")

# Eliminar modificador por nombre
obj.modifiers.remove(obj.modifiers["Mirror"])

# Aplicar modificador (solo en Object Mode)
bpy.ops.object.modifier_apply(modifier="Mirror")
```

---

## Apply: cuándo y por qué

**No apliques modificadores a menos que sea estrictamente necesario.** Las razones
para aplicar son:

1. **Exportar** — algunos formatos (FBX, OBJ, glTF) necesitan la malla real
2. **Editar la geometría resultante** — por ejemplo, editar los vértices del resultado
   del SubDiv (aunque raramente es necesario)
3. **Performance** — si el stack es muy pesado y el modelo ya está finalizado

Desde bpy, aplicar un modificador es una operación frecuente en pipelines de exportación:
```python
# Aplicar todos los modificadores de un objeto
for mod in obj.modifiers:
    bpy.ops.object.modifier_apply(modifier=mod.name)
```

---

## Checklist de Verificación

- [ ] Sé añadir un modificador desde el panel Properties
- [ ] Puedo reordenar modificadores con las flechas ↑↓
- [ ] Entiendo que el orden del stack cambia el resultado
- [ ] Sé desactivar un modificador en viewport sin eliminarlo
- [ ] Entiendo cuándo aplicar un modificador y cuándo mantenerlo
