# Ejercicio 02: Edge Loops y Topología

**Duración estimada:** 50 minutos
**Entregable:** 2 capturas + análisis de topología

---

## Qué vas a practicar

- Seleccionar edge loops y edge rings
- Añadir edge loops con Loop Cut
- Identificar poles y n-gons
- Detectar geometría non-manifold

---

## Preparación

Abre `starter/escena-topologia.blend`.
Verás tres meshes: una esfera UV, un cilindro y un mesh con topología problemática.

---

## Paso 1: Navegar Edge Loops en la Esfera (15 min)

Selecciona la esfera y entra en Edit Mode, Edge Select (`2`):

**Edge loops horizontales (latitudes):**
1. `Alt + Click` en cualquier arista horizontal → selecciona el loop completo
2. `Alt + A`, luego `Alt + Click` en otra arista horizontal → otro loop

**Edge loops verticales (meridianos):**
1. `Alt + Click` en una arista vertical → selecciona el meridiano completo

**Edge ring:**
1. `Alt + A`
2. Selecciona una arista horizontal
3. `Ctrl + Alt + Click` en la misma arista → selecciona el ring (aristas paralelas)

Toma una **captura** con un edge ring seleccionado en la esfera.

> **Entregable 1**: edge ring seleccionado.

---

## Paso 2: Añadir Edge Loops con Loop Cut (15 min)

Selecciona el **cilindro** y entra en Edit Mode:

**Loop cut básico:**
1. `Ctrl + R` → el mouse resalta el loop propuesto en amarillo
2. Mueve el mouse hacia el cuerpo del cilindro (no las tapas)
3. Click para confirmar el corte, mueve el mouse para posicionarlo, click de nuevo
4. El cilindro ahora tiene un edge loop horizontal adicional

**Loop cut múltiple:**
1. `Ctrl + R` sobre el cuerpo del cilindro
2. Scroll wheel hacia arriba → añade más cortes (prueba 3)
3. Click para confirmar

**Posicionamiento preciso:**
1. `Ctrl + R` → click para confirmar el loop
2. Escribe `0.5 Enter` → posiciona el loop exactamente a mitad de la cara

---

## Paso 3: Identificar Topología Problemática (10 min)

Selecciona el **mesh problemático** (el tercer objeto) y entra en Edit Mode:

Activa **Face Orientation overlay** para ver los normals:
`Viewport Overlays > Face Orientation`

Observa:
- ¿Hay caras rojas? (normals invertidos)
- ¿Hay n-gons? (Face Select + `Shift+G > Sides` para seleccionarlos)
- ¿Hay geometría non-manifold? (`Select > Select All by Trait > Non Manifold`)

Toma una **captura** con la geometría non-manifold seleccionada.

> **Entregable 2**: geometría non-manifold destacada.

**Corrección:**
1. Con los vértices non-manifold seleccionados, identifica el problema
2. Si son vértices duplicados: `M > By Distance`
3. Si hay normals invertidos: `A` para seleccionar todo, `Shift + N` para recalcular

---

## Paso 4: Análisis Escrito (10 min)

En el archivo `README.md` de tu entrega (o en un documento aparte) responde:

1. ¿Cuántos poles encontraste en la esfera UV? ¿Dónde están?
2. ¿En qué situaciones es aceptable un n-gon?
3. ¿Qué causaría que un mesh non-manifold fuera problemático en una simulación de física?

---

## Entregables

```
02-edge-ring-seleccionado.png
02-geometria-non-manifold.png
02-analisis-topologia.md        ← respuestas al análisis escrito
```
