# Ejercicio 03: Operaciones Fundamentales — Extrude, Inset, Bevel

**Duración estimada:** 55 minutos
**Entregable:** archivo `.blend` + 1 captura final

---

## Qué vas a practicar

- Extrude con restricción de ejes
- Inset en caras individuales y múltiples
- Loop Cut para añadir resolución
- Bevel para suavizar bordes
- Merge by Distance para limpiar

---

## Preparación

Abre `starter/escena-operaciones.blend` (cubo simple) o parte del cubo default.

---

## Paso 1: Construir una Cruz Extruída (15 min)

Partiendo de un cubo, vas a construir una cruz 3D usando solo extrude:

1. Selecciona el cubo, entra en Edit Mode (`Tab`), Face Select (`3`)
2. Selecciona la cara derecha (vista Right → `Numpad 3`)
3. `E X 1 Enter` → extrude 1 unidad en X
4. `Alt + A`, selecciona la cara izquierda (la original del cubo)
5. `E X -1 Enter`
6. `Alt + A`, selecciona la cara frontal (`Numpad 1` para vista frontal)
7. `E Y -1 Enter`
8. `Alt + A`, selecciona la cara trasera
9. `E Y 1 Enter`

Resultado: una cruz plana con profundidad.

---

## Paso 2: Inset para Crear Paneles (10 min)

Con la cruz en Edit Mode, Face Select:

1. `Alt + A` para deseleccionar
2. Selecciona la cara superior del brazo derecho
3. `I 0.1 Enter` → inset pequeño
4. `E Z 0.15 Enter` → extrude hacia arriba
5. Resultado: un pequeño saliente en el brazo

Ahora prueba **Inset Individual** (`I I`):
1. Selecciona todas las caras superiores a la vez (`A`)
2. `I I 0.08 Enter` → cada cara recibe su propio inset individual

---

## Paso 3: Loop Cuts para Control de Bordes (10 min)

Para que los bordes de la cruz se vean definidos al subdividir:

1. `Ctrl + R` en cada brazo de la cruz → añade un loop cut cerca de cada borde
2. Posiciona el loop a ~10-15% del borde (para sharpening)
3. Repite para los 4 brazos y las aristas verticales

Esto se llama **supporting loops** — el método artesanal para controlar subdivisión.
En la Semana 03 aprenderás el modificador Bevel que hace esto automáticamente.

---

## Paso 4: Bevel en los Bordes (10 min)

En lugar de (o además de) los supporting loops manuales, aplica bevel:

1. Edge Select (`2`)
2. Selecciona todas las aristas del borde exterior de la cruz:
   - `Alt + Click` en cada loop exterior
   - O: `Select > Select All by Trait > Non Manifold` para seleccionar bordes abiertos
3. `Ctrl + B` → bevel interactivo → ajusta el ancho con el mouse
4. Scroll wheel → aumenta a 2 segmentos
5. Click para confirmar

Resultado: bordes redondeados en toda la cruz.

---

## Paso 5: Smooth Shading + Merge by Distance (10 min)

1. Vuelve a Object Mode (`Tab`)
2. `Click derecho > Shade Smooth`
3. Observa si hay artefactos de shading (áreas oscuras anómalas)
4. Vuelve a Edit Mode, `A`, `M > By Distance` con threshold 0.001
   → elimina vértices duplicados si los hay
5. `Shift + N` para recalcular normals
6. Vuelve a Object Mode — el shading debería verse limpio

Toma una **captura** de la cruz finalizada en Material Preview.

> **Entregable**: `03-cruz-operaciones.blend` + `03-cruz-final.png`

---

## Reflexión TD

Antes de cerrar, abre la Python Console (workspace Scripting) y ejecuta:

```python
import bpy

obj = bpy.context.active_object
mesh = obj.data

print(f"Vértices: {len(mesh.vertices)}")
print(f"Aristas:  {len(mesh.edges)}")
print(f"Caras:    {len(mesh.polygons)}")

# ¿Hay n-gons?
ngons = [p for p in mesh.polygons if len(p.vertices) > 4]
print(f"N-gons:   {len(ngons)}")
```

Ese snippet te dice exactamente qué hay en el mesh. Lo usarás para validar
assets desde Python en fases futuras.

---

## Entregables

```
03-cruz-operaciones.blend
03-cruz-final.png
```
