# Ejercicio 03: NLA y Actions — Combinar Animaciones

**Duración estimada:** 50 minutos
**Entregable:** captura del NLA Editor con dos strips activos

---

## Qué vas a practicar

- Crear dos Actions distintas en el mismo objeto
- Convertirlas en NLA Strips
- Ajustar timing, repeat y blend entre strips

---

## El Objetivo

Un cubo que tiene dos animaciones:
- `idle_bob`: movimiento suave de arriba/abajo (respiración)
- `side_move`: desplazamiento lateral

Combinar ambas en el NLA para que sucedan simultáneamente.

---

## Paso 1: Crear la Action "idle_bob" (15 min)

1. Cubo en el origen
2. En el selector de Action (Dope Sheet → modo Action Editor) → crea nueva → "idle_bob"
3. Frame 1: Location Z = 0 → `I > Location`
4. Frame 12: Location Z = 0.2 → `I > Location`
5. Frame 24: Location Z = 0 → `I > Location`

Añade Cycles en el Graph Editor (Location Z) para que se repita.

**Guarda la Action:** activa el botón `F` (Fake User) para protegerla.

---

## Paso 2: Crear la Action "side_move" (10 min)

1. En el selector de Action → New → "side_move"
2. Frame 1: Location X = -3 → `I > Location`
3. Frame 60: Location X = 3 → `I > Location`
4. Frame 120: Location X = -3 → `I > Location`

Activa Fake User en "side_move" también.

---

## Paso 3: Pasar al NLA Editor (15 min)

1. Cambia el editor a **NLA Editor**
2. Verás el objeto con su Action activa arriba

**Push Down "side_move":**
- Asegúrate de que "side_move" es la Action activa
- Click en el botón **Push Down** (▼ junto al nombre)
- "side_move" se convierte en un NLA Strip en un Track

**Push Down "idle_bob":**
- Cambia la Action activa a "idle_bob"
- Push Down de nuevo
- Aparece un segundo Track con "idle_bob" como strip

---

## Paso 4: Ajustar los Strips (10 min)

Selecciona el strip "idle_bob" → panel N:
- **Repeat**: 5 → se repite 5 veces en el rango de frames
- **Blend Type**: Add → suma el movimiento Z al resultado del strip inferior

Selecciona el strip "side_move":
- **Repeat**: 1
- **Blend Type**: Replace

Reproduce la animación → el cubo se mueve lateralmente (side_move) mientras
hace el movimiento de bob (idle_bob sumado).

Toma **captura del NLA Editor** con los dos strips visibles.

---

## Verificar desde bpy

```python
import bpy

obj = bpy.context.active_object
anim = obj.animation_data

print("=== NLA Tracks y Strips ===\n")
for track in anim.nla_tracks:
    print(f"Track: {track.name}")
    for strip in track.strips:
        print(f"  Strip: {strip.name}")
        print(f"    Action: {strip.action.name}")
        print(f"    Frames: {strip.frame_start:.0f} → {strip.frame_end:.0f}")
        print(f"    Repeat: {strip.repeat}")
        print(f"    Blend: {strip.blend_type} (influence={strip.influence:.2f})")
```

---

## Entregables

```
03-nla-dos-strips.png
```
