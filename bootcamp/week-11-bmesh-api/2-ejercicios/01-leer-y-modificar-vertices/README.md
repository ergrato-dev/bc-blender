# Ejercicio 01: Leer y Deformar Vértices con BMesh

**Duración estimada:** 45 minutos
**Entregable:** captura del viewport mostrando la malla deformada con una onda senoidal

---

## Qué vas a practicar

- Usar el Flujo A (Object Mode): `bm.from_mesh()` → edit → `bm.to_mesh()` → `bm.free()`
- Iterar `bm.verts` e imprimir propiedades de cada vértice
- Modificar `vert.co.z` basándose en la posición XY del vértice
- Llamar `bm.normal_update()` después de modificar posiciones
- Analizar la malla: contar tris, quads y n-gons

---

## Escena de Prueba

Crea un **Plane** subdividido:
```
Shift+A > Mesh > Plane
Tab (Edit Mode) → W > Subdivide → Number of Cuts: 8 → Tab (Object Mode)
```
Esto crea un grid de 9×9 = 81 vértices con 64 quads.

---

## Paso 1 — Analizar la malla (8 min)

Descomenta el bloque de análisis. Observa el output de vértices, aristas, caras y topología.

---

## Paso 2 — Imprimir los primeros 10 vértices (7 min)

Descomenta el bloque que imprime índice, posición y normal de los primeros 10 vértices.

---

## Paso 3 — Aplicar deformación senoidal (20 min)

Descomenta el bloque que aplica `z = sin(x * freq) * cos(y * freq) * amplitude`.
Cambia `freq` y `amplitude` y ejecuta varias veces para ver el efecto.

---

## Paso 4 — Verificar la deformación (10 min)

Descomenta el bloque de verificación que imprime el Z mínimo y máximo
después de la deformación. Confirma que coincide con la amplitud esperada.

---

## Output Esperado

```
=== ANÁLISIS DE MALLA ===
  Vértices: 81 | Aristas: 160 | Caras: 64
  Quads: 64 | Triángulos: 0 | N-gons: 0
  Aristas manifold: 160 | Boundary: 32

=== PRIMEROS 10 VÉRTICES ===
  v00: co=(-1.00,-1.00, 0.00) | normal=(0.00,0.00,1.00)
  v01: co=(-0.78,-1.00, 0.00) | normal=(0.00,0.00,1.00)
  ...

=== DEFORMACIÓN SENOIDAL (freq=3.14, amplitude=0.5) ===
  Z mínimo: -0.500 | Z máximo: 0.500
  Deformación aplicada: 81 vértices modificados
```

---

## Entregables

```
ejercicio-01-viewport.png    ← viewport Wireframe mostrando la malla ondulada
ejercicio-01-output.png      ← captura de consola con el análisis
```
