# Ejercicio 02: Extruir y Biselar con bmesh.ops

**Duración estimada:** 50 minutos
**Entregable:** captura del viewport con la columna extruida y las aristas superiores biseladas

---

## Qué vas a practicar

- Crear un quad base con `bm.verts.new()` y `bm.faces.new()`
- Extruir con `bmesh.ops.extrude_face_region()` + `bmesh.ops.translate()`
- Filtrar el resultado de extrude por tipo (`BMVert`, `BMEdge`, `BMFace`)
- Biselar aristas específicas con `bmesh.ops.bevel()`
- Corregir normales con `bmesh.ops.recalc_face_normals()`

---

## Escena de Prueba

Empieza con una escena vacía. El script construye todo desde cero.

---

## Paso 1 — Crear un quad base (8 min)

Descomenta el bloque que crea un quad de 1×1 centrado en el origen (Z=0).
Verifica en el viewport que aparece una cara plana.

---

## Paso 2 — Extruir hacia arriba (15 min)

Descomenta el bloque que extruye el quad 3 unidades en Z.
Observa cómo `extrude_face_region` devuelve `ret["geom"]` con verts + edges + faces
nuevos, y cómo `translate` mueve solo los verts nuevos.

---

## Paso 3 — Extruir varias veces en bucle (12 min)

Descomenta el bloque que extruye 5 veces con alturas diferentes, creando una columna
escalonada. Cada extrusión parte de la cara superior resultante de la anterior.

---

## Paso 4 — Biselar las aristas superiores (15 min)

Descomenta el bloque que selecciona las aristas del top de la columna y las bisela.
Observa la diferencia entre `segments=1` (chaflán plano) y `segments=3` (redondeo suave).

---

## Output Esperado

```
=== COLUMNA GENERADA ===
  Paso 1 - Base quad: 4 verts, 4 edges, 1 face
  Paso 2 - Tras extrude: 8 verts, 12 edges, 5 faces
  Paso 3 - Columna escalonada: 28 verts, 60 edges, 25 faces
  Paso 4 - Tras bevel (seg=2): 60 verts, 120 edges, 42 faces
```

---

## Entregables

```
ejercicio-02-columna.png       ← columna extruida en Solid
ejercicio-02-bevel.png         ← columna con bisel en el top, modo Wireframe
```
