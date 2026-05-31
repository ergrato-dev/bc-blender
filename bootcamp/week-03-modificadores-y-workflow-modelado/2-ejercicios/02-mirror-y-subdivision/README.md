# Ejercicio 02: Mirror + Subdivision Surface — Modelado Simétrico

**Duración estimada:** 50 minutos
**Entregable:** archivo `.blend` + captura

---

## Qué vas a practicar

- Modelar solo la mitad de un objeto usando Mirror
- Añadir supporting loops para controlar SubSurf
- Combinar Mirror + SubSurf en el orden correcto

---

## El Objetivo

Modelar una **paleta de ping-pong** simplificada (o cualquier objeto ovalado simétrico):
- Mango rectangular
- Cabeza ovalada

---

## Paso 1: Preparar el Origen y Mirror (10 min)

1. Elimina el cubo default
2. `Shift + A > Mesh > Plane` — añade un plano
3. El plano tiene 4 vértices: elimina los 2 del lado DERECHO

   En Edit Mode, Vertex Select → selecciona los 2 vértices de la derecha → `X > Vertices`

4. Mueve los 2 vértices restantes a X=0 exactamente:
   - Selecciónalos → `S X 0 Enter`

5. Añade el modificador **Mirror** (eje X, Clipping ON, Merge ON)

Ahora tienes media paleta: solo trabajarás el lado izquierdo. El Mirror construye el derecho.

---

## Paso 2: Construir la Forma (20 min)

Con los 2 vértices seleccionados y Mirror activo:

**Construir el mango:**
1. `E Z -1 Enter` → extrude hacia abajo (mango)
2. `S X 0.3 Enter` → estrecha la anchura del mango
3. `E Z -0.4 Enter` → continúa el mango
4. `S X 0.2 Enter` → más estrecho al final

**Construir la cabeza (parte superior):**
1. Selecciona los 2 vértices superiores
2. `E Z 0.3 Enter`
3. `S X 1.4 Enter` → más ancha que el mango
4. `E Z 0.4 Enter`
5. `S X 0.9 Enter`
6. `E Z 0.3 Enter`
7. `S X 0.4 Enter`
8. `E Z 0.2 Enter`
9. `S X 0 Enter` → cierra la punta superior

Tienes una silueta 2D. Con Mirror ves la paleta completa.

---

## Paso 3: Subdivision Surface + Supporting Loops (15 min)

Añade **Subdivision Surface** (Viewport Level 2) después de Mirror.

Observa: los bordes se redondean demasiado. Vas a añadir supporting loops:

1. En Edit Mode (`Tab`)
2. `Ctrl + R` en el borde entre el mango y la cabeza → añade un loop
3. Con el slide, posiciónalo cerca del borde (10-15% de separación)
4. `Ctrl + R` → añade otro loop al otro lado del mismo borde

Repite en los bordes que deben mantenerse definidos.

Toma una **captura** del resultado con Mirror + SubSurf activos.

---

## Paso 4: Verificar con bpy (5 min)

```python
import bpy

obj = bpy.context.active_object
mods = {m.type: m for m in obj.modifiers}

print("Mirror activo:", mods.get('MIRROR') is not None)
print("SubSurf activo:", mods.get('SUBSURF') is not None)

if 'SUBSURF' in mods:
    print(f"  Nivel viewport: {mods['SUBSURF'].levels}")
    print(f"  Nivel render:   {mods['SUBSURF'].render_levels}")

print(f"Vértices del mesh base: {len(obj.data.vertices)}")
```

---

## Entregables

```
02-paleta-mirror-subsurf.blend
02-paleta-resultado.png
```
