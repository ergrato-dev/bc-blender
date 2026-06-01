# Graph Editor y FCurves

## Objetivos

- Leer e interpretar una FCurve en el Graph Editor
- Cambiar el modo de interpolación (Bézier, Linear, Constant)
- Ajustar handles Bézier para controlar aceleración y desaceleración
- Usar F-Modifiers para ciclos y ruido

---

## El Graph Editor

El Graph Editor muestra el valor de cada propiedad animada como una **curva
en función del tiempo** (frame en X, valor en Y).

![FCurves: Bézier, Linear y Constant](../0-assets/02-fcurve-interpolation.svg)

Una FCurve de posición en X que sube de 0 a 5 en 24 frames:
```
Y (posición X)
5 |              ●
  |           ╱
  |        ╱
  |     ╱
  |  ╱
0 |●_______________
  0  6  12  18  24  → X (frame)
```

Cada propiedad tiene **su propia FCurve**:
- Location X → una FCurve
- Location Y → otra FCurve
- Rotation Z → otra FCurve
- etc.

---

## Modos de Interpolación

El modo de interpolación define cómo se calcula el valor entre dos keyframes.

### Bézier (por defecto)

La curva tiene **handles** que controlan la suavidad.
- Suave entrada y salida (ease in/out) por defecto
- Ideal para movimiento orgánico y natural
- Los handles se ajustan manualmente

**Efecto visual:** el objeto empieza despacio, acelera en el medio, desacelera al llegar.

### Linear

El valor cambia a **velocidad constante**. Sin aceleración ni desaceleración.
La curva es una línea recta entre keyframes.

**Uso:** máquinas, robots, movimiento mecánico uniforme.

### Constant

El valor **no cambia** hasta el siguiente keyframe, donde salta instantáneamente.
La curva parece una escalera.

**Uso:** switches on/off, visibilidad, cambios de estado discretos.

---

## Handles Bézier

Cada keyframe Bézier tiene dos handles (manecillas):
- Handle izquierdo → controla la entrada
- Handle derecho → controla la salida

**Tipos de handle:**

| Tipo | Atajo | Comportamiento |
|------|:-----:|---------------|
| **Auto** | `V > Auto` | Blender calcula los handles automáticamente |
| **Auto Clamped** | `V > Auto Clamped` | Auto, pero evita overshoot |
| **Vector** | `V > Vector` | Linear hacia el keyframe anterior/siguiente |
| **Aligned** | `V > Aligned` | Los dos handles van en la misma dirección |
| **Free** | `V > Free` | Cada handle es completamente independiente |

**Consejos prácticos:**
- **Ease in/out natural**: Auto o Auto Clamped
- **Rebote (overshoot)**: Free + handles hacia abajo
- **Entrada rápida, salida lenta**: ajustar handles manualmente

---

## Navegación en el Graph Editor

| Atajo | Acción |
|-------|--------|
| `A` | Seleccionar todas las FCurves/keyframes |
| `G` | Mover keyframe seleccionado |
| `G X` | Mover solo en tiempo (X) |
| `G Y` | Mover solo en valor (Y) |
| `S` | Escalar keyframes |
| `T` | Menú de interpolación |
| `V` | Menú de tipo de handle |
| `H` | Auto handles en seleccionados |
| `Ctrl+H` | Free handles |
| `Home` | Frame todos los keyframes |
| Click derecho en curva | Insertar keyframe |

---

## F-Modifiers: Modificadores de FCurve

Los F-Modifiers afectan a toda la FCurve, no solo a los keyframes.

### Cycles (el más importante)

Repite la animación indefinidamente **sin necesidad de keyframes adicionales**.

```python
fc = action.fcurves[0]
mod = fc.modifiers.new(type='CYCLES')
mod.mode_before = 'REPEAT'  # repite antes del primer keyframe
mod.mode_after = 'REPEAT'   # repite después del último
# Otros modos: 'NONE', 'REPEAT_OFFSET', 'MIRROR'
```

### Noise

Añade variación aleatoria sobre la curva.

```python
mod = fc.modifiers.new(type='NOISE')
mod.scale = 10.0     # frecuencia del ruido
mod.strength = 0.5   # amplitud del ruido
mod.offset = 0.0     # fase del ruido
```

### Stepped

Convierte la interpolación en pasos discretos.

---

## bpy — Graph Editor API

```python
import bpy

action = bpy.context.active_object.animation_data.action

for fc in action.fcurves:
    print(f"\nFCurve: {fc.data_path}[{fc.array_index}]")

    # Cambiar interpolación de todos los keyframes
    for kp in fc.keyframe_points:
        kp.interpolation = 'BEZIER'
        kp.handle_left_type = 'AUTO_CLAMPED'
        kp.handle_right_type = 'AUTO_CLAMPED'

    # Añadir F-Modifier Cycles
    if not fc.modifiers:
        mod = fc.modifiers.new('CYCLES')
        mod.mode_after = 'REPEAT'

    # Evaluar la FCurve en un frame específico
    value_at_frame_12 = fc.evaluate(12)
    print(f"  Valor en frame 12: {value_at_frame_12:.3f}")
```

---

## Checklist de Verificación

- [ ] Sé abrir el Graph Editor y ver las FCurves del objeto activo
- [ ] Puedo cambiar la interpolación con `T` entre Bézier, Linear y Constant
- [ ] Sé ajustar handles con `V` para diferentes tipos de movimiento
- [ ] Puedo añadir un F-Modifier Cycles para loops desde la interfaz
- [ ] Puedo evaluar una FCurve en un frame específico desde bpy
