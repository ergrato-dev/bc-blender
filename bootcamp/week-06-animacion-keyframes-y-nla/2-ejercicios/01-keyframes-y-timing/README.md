# Ejercicio 01: Keyframes y Timing — La Pelota que Rebota

**Duración estimada:** 45 minutos
**Entregable:** captura del Timeline con keyframes + GIF/video del rebote

---

## Qué vas a practicar

- Insertar keyframes de posición y escala
- Usar squash & stretch para dar peso a la pelota
- Entender la relación entre timing y sensación de peso

---

## El Clásico de los 12 Principios

La pelota rebotando es el ejercicio fundamental de la animación. Enseña:
- **Timing**: cuánto tarda cada fase del movimiento
- **Spacing**: cómo distribuir los frames para crear velocidad
- **Squash & Stretch**: deformación en impacto y estiramiento al caer

---

## Paso 1: La Escena (5 min)

1. Esfera UV en el origen, radio ~0.3
2. Plano debajo como suelo en Z=-0.3

Configura la animación:
- FPS: 24
- Frame start: 1, Frame end: 72 (3 segundos)

---

## Paso 2: Keyframes de Posición (20 min)

La pelota cae, rebota, cae más bajo, rebota, descansa. Patrón de 3 rebotes:

| Frame | Z position | Nota |
|:-----:|:----------:|------|
| 1 | 4.0 | Inicio (arriba) |
| 12 | 0.0 | Impacto 1 |
| 20 | 2.5 | Rebote 1 (más bajo que el inicio) |
| 30 | 0.0 | Impacto 2 |
| 36 | 1.2 | Rebote 2 |
| 42 | 0.0 | Impacto 3 |
| 46 | 0.3 | Rebote pequeño |
| 50 | 0.0 | Reposa en suelo |
| 72 | 0.0 | Fin (sigue en suelo) |

Para cada keyframe:
1. Ve al frame con `←/→` o escribe el número en el campo de frame
2. Mueve la esfera a la posición Z indicada (`G Z valor Enter`)
3. `I > Location`

---

## Paso 3: Squash & Stretch (15 min)

En los frames de impacto (12, 30, 42), aplana la pelota (squash):
- Selecciona la esfera en el frame de impacto
- `S Z 0.5 Enter` → aplana verticalmente
- `S X 1.3 Enter` → ensancha horizontalmente
- `I > Scale`

En los frames de vuelo máxima velocidad (6, 16, 26), estira la pelota (stretch):
- `S Z 1.3 Enter`
- `S X 0.85 Enter`
- `I > Scale`

En los frames de reposo en alto (1, 20, 36): escala normal (1, 1, 1) → `I > Scale`

---

## Paso 4: Verificar desde bpy

```python
import bpy

obj = bpy.context.active_object
action = obj.animation_data.action

loc_z = None
for fc in action.fcurves:
    if fc.data_path == "location" and fc.array_index == 2:
        loc_z = fc
        break

if loc_z:
    print(f"Keyframes en Location Z ({len(loc_z.keyframe_points)}):")
    for kp in loc_z.keyframe_points:
        print(f"  Frame {kp.co.x:.0f}: Z={kp.co.y:.2f}")
```

---

## Entregables

```
01-timeline-keyframes.png     ← captura del Timeline con todos los diamantes
01-pelota-rebote.gif          ← grabación de pantalla del rebote (Ctrl+F12 o screen record)
```
