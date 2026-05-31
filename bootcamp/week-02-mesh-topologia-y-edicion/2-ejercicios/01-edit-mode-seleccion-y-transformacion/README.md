# Ejercicio 01: Edit Mode — Selección y Transformación

**Duración estimada:** 45 minutos
**Entregable:** 3 capturas de pantalla

---

## Qué vas a practicar

- Entrar y salir de Edit Mode
- Cambiar entre Vertex, Edge y Face Select
- Selección de loops y elementos avanzados
- Transformar geometría individualmente

---

## Preparación

Abre `starter/escena-edit-mode.blend`.
Deberías ver una esfera UV con buena topología y un cubo.

---

## Paso 1: Los Tres Modos de Selección (10 min)

Selecciona la esfera (click en Object Mode) y entra en Edit Mode (`Tab`).

**Vertex Select (`1`):**
- `A` — selecciona todos los vértices
- `Alt + A` — deselecciona todo
- Haz click en vértices individuales
- `Shift + Click` — añade a la selección

**Edge Select (`2`):**
- `Alt + A` → `A` para seleccionar todas las aristas
- Haz click en aristas individuales
- `Alt + Click` en una arista horizontal → observa cómo selecciona el **loop** completo
- `Alt + A`, luego `Alt + Click` en otra arista → otro loop

**Face Select (`3`):**
- `A` → todas las caras
- Haz click en caras individuales
- `B` y arrastra → box select de caras

Toma una **captura** con el edge loop ecuatorial de la esfera seleccionado (modo Edge Select).

> **Entregable 1**: edge loop seleccionado en la esfera.

---

## Paso 2: Select Similar y Linked (10 min)

Con la esfera en Edit Mode, Face Select (`3`):

1. `Alt + A` para deseleccionar todo
2. Haz click en la cara superior (polo norte) de la esfera
3. `Shift + G > Sides` → selecciona todas las caras con el mismo número de lados
   - Las caras del polo son triángulos → quedan seleccionados todos los tris
4. Observa que las caras del ecuador (quads) no están seleccionadas

Ahora prueba con un n-gon si existiera (en la esfera no hay, pero en el cubo sí puedes probarlo):
1. Selecciona el cubo y entra en Edit Mode
2. Selecciona cualquier cara (`3`, click en una cara)
3. `Shift + G > Sides` → todas las caras con el mismo número de vértices

---

## Paso 3: Transformar Geometría en Edit Mode (15 min)

Selecciona la **esfera** y entra en Edit Mode, Face Select (`3`):

**Extruir la cara superior:**
1. Deselecciona todo (`Alt + A`)
2. Selecciona la cara superior (polo norte) haciendo click sobre ella
3. `E Z 0.5 Enter` → la cara se extiende 0.5 unidades en Z
4. Resultado: la esfera tiene un "botón" en la cima

**Inset + extrude para crear un hueco:**
1. `Ctrl + Z` para deshacer
2. Selecciona la cara superior de nuevo
3. `I 0.2 Enter` → inset, crea un borde interior
4. `E Z -0.3 Enter` → extrude hacia adentro (negativo)
5. Resultado: un hueco circular en la cima

Toma una **captura** del resultado.

> **Entregable 2**: esfera con hueco en la cima.

---

## Paso 4: Proporcional Editing (10 min)

Con la esfera en Edit Mode, Vertex Select (`1`):

1. `Alt + A` para deseleccionar
2. Selecciona el vértice del polo norte (el punto superior)
3. Activa Proportional Editing: `O`
4. Presiona `G Z` y mueve el mouse hacia arriba
5. Ajusta el radio de influencia con el **scroll wheel** mientras mueves
6. Click para confirmar

Prueba diferentes radios: un radio pequeño crea una punta afilada, uno grande deforma toda la esfera.

Toma una **captura** con la deformación proporcional aplicada.

> **Entregable 3**: esfera con polo deformado mediante Proportional Editing.

---

## Entregables

```
01-edge-loop-seleccionado.png
02-esfera-con-hueco.png
03-esfera-deformacion-proporcional.png
```
