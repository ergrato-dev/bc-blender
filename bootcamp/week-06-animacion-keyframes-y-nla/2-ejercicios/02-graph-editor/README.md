# Ejercicio 02: Graph Editor — Interpolación y Timing Avanzado

**Duración estimada:** 55 minutos
**Entregable:** captura del Graph Editor con la FCurve editada

---

## Qué vas a practicar

- Comparar Bézier, Linear y Constant en el Graph Editor
- Ajustar handles para crear ease in/out personalizado
- Añadir un F-Modifier Cycles para loop infinito

---

## Paso 1: Abrir el Graph Editor con la Pelota (10 min)

Abre `pelota-rebote.blend` del ejercicio anterior (o cualquier objeto animado).

En el workspace Animation (tab superior) deberías ver el Graph Editor en la parte inferior.
Selecciona la esfera → en el Graph Editor verás sus FCurves.

Filtra para ver solo **Location Z**:
En el panel izquierdo del Graph Editor, desactiva todas las FCurves excepto "Z Location".

---

## Paso 2: Comparar Interpolaciones (15 min)

**Modo Linear:**
1. En el Graph Editor, selecciona todos los keyframes (`A`)
2. `T > Linear` — observa cómo la curva se vuelve líneas rectas
3. Reproduce la animación — la pelota cae y sube a velocidad constante (mecánico)

**Modo Constant:**
1. `T > Constant`
2. Reproduce — la pelota salta de posición a posición instantáneamente

**Volver a Bézier:**
1. `T > Bézier`
2. Reproduce — movimiento más orgánico

Toma una **captura** del Graph Editor en modo Bézier.

---

## Paso 3: Ajustar Handles para Ease In/Out (20 min)

El problema con Bézier auto: en los picos de rebote, la pelota "flota" demasiado.
Queremos que acelere rápido al caer y desacelere gradualmente al subir.

Para los keyframes de **pico de rebote** (los que están en alto):
1. Selecciona el keyframe del pico (el que está más arriba en Y)
2. `V > Vector` → los handles se vuelven lineales (caída rápida)

Para los keyframes de **impacto** (Z=0):
1. Selecciona el keyframe del impacto
2. `V > Auto Clamped` → Blender calcula handles suaves sin overshoot

**Resultado esperado:** la pelota cae rápido, choca, y el rebote sube con ease out.

---

## Paso 4: F-Modifier Cycles (15 min)

Añade un loop infinito a la animación del primer rebote:

1. En el Graph Editor, selecciona la FCurve Location Z
2. `Ctrl+Shift+M` o en el panel N → Modifiers → Add Modifier → Cycles
3. Mode Before: Repeat
4. Mode After: Repeat

Extiende el rango de frames a 250 y reproduce — la pelota rebota indefinidamente.

```python
import bpy

action = bpy.context.active_object.animation_data.action
fc = next((fc for fc in action.fcurves
           if fc.data_path == "location" and fc.array_index == 2), None)

if fc:
    mod = fc.modifiers.new(type='CYCLES')
    mod.mode_before = 'REPEAT'
    mod.mode_after = 'REPEAT'
    print("Cycles modifier añadido")
```

Toma una **captura** del Graph Editor con el Cycles modifier activo.

---

## Entregables

```
02-graph-editor-fcurve.png
02-graph-editor-cycles.png
```
