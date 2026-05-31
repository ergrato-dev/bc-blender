# Ejercicio 03: Array + Solidify — Rejilla Paramétrica

**Duración estimada:** 60 minutos
**Entregable:** archivo `.blend` + captura

---

## Qué vas a practicar

- Solidify para convertir un plano en una lámina con grosor
- Array para repetir la lámina y crear una rejilla
- Controlar parámetros para ajustar el patrón sin tocar la geometría

---

## El Objetivo

Una **rejilla de ventilación** paramétrica: filas y columnas de barras,
todo controlado desde el modifier stack.

---

## Paso 1: La Barra Base (10 min)

1. Elimina el cubo default
2. `Shift + A > Mesh > Plane`
3. En Edit Mode, escala para crear una barra horizontal:
   - `S X 4 Enter` → la hace más ancha
   - `S Y 0.1 Enter` → la hace muy fina (una barra)
4. Vuelve a Object Mode
5. Añade **Solidify** (Thickness: 0.02, Offset: 0) — da grosor a la barra

---

## Paso 2: Array Vertical (10 min)

Añade **Array** con estos parámetros:

- Count: 8
- Relative Offset: desactiva
- Constant Offset: Y = 0.25 (separación entre barras)
- X = 0, Z = 0

Resultado: 8 barras horizontales igualmente espaciadas.

Prueba cambiar **Count** entre 3 y 12 para ver el patrón cambiar.
Prueba cambiar el **Constant Offset Y** para ajustar la separación.

---

## Paso 3: Array Horizontal (15 min)

Añade un **segundo Array** debajo del primero:

- Count: 6
- Relative Offset: desactiva
- Constant Offset: X = 0.6
- Y = 0, Z = 0

Resultado: la rejilla se extiende en X creando columnas.

**Stack actual:**
```
Plane (base)
[Solidify]       ← grosor a la barra
[Array Y]        ← 8 barras verticales
[Array X]        ← 6 columnas
```

---

## Paso 4: Añadir un Marco (15 min)

Crea el marco exterior de la rejilla:

1. `Shift + A > Mesh > Cube`
2. Escala el cubo para que encierre la rejilla: `S X 2.1`, `S Y 0.1`, `S Z 1.1`
3. Posiciona con `G` para centrar sobre la rejilla

Añade a este cubo el modificador **Wireframe** (opcional, para efecto visual)
o simplemente déjalo como marco sólido.

---

## Paso 5: Control Paramétrico desde bpy (10 min)

Abre la Python Console y ejecuta este script para ajustar la rejilla sin tocar la interfaz:

```python
import bpy

# Selecciona el objeto de la rejilla (el plano con modificadores)
obj = bpy.data.objects["Plane"]

# Ajusta los arrays
array_y = obj.modifiers.get("Array")
array_x = obj.modifiers.get("Array.001")

if array_y:
    array_y.count = 10             # más barras
    array_y.constant_offset_displace[1] = 0.2  # más juntas

if array_x:
    array_x.count = 8              # más columnas

print("Rejilla actualizada desde Python")
```

Este es exactamente el tipo de script que un TD escribe para ajustar assets en batch.

---

## Entregables

```
03-rejilla-parametrica.blend
03-rejilla-resultado.png
```
