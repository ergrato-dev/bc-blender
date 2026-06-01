# Ejercicio 03: Generador de Cilindro Procedural con BMesh

**Duración estimada:** 45 minutos
**Entregable:** captura del viewport con el cilindro y output de consola con sus estadísticas

---

## Qué vas a practicar

- Construir una malla compleja desde cero con BMesh puro (sin `bmesh.ops` ni `from_pydata`)
- Calcular posiciones de vértices con `math.cos()` y `math.sin()` para el círculo base
- Crear caras laterales entre dos anillos de vértices
- Cerrar las tapas con `bm.faces.new()` usando los vértices del borde
- Verificar la geometría resultante: manifold, normales, conteos

---

## Algoritmo del Cilindro

Un cilindro de N lados y H segmentos tiene:
- **N × (H+1)** vértices en los anillos laterales
- **2** vértices centrales (tapas superior e inferior)
- **N × H** caras laterales (quads entre anillos consecutivos)
- **2 × N** caras de tapa (triángulos entre el centro y el borde)

Los vértices de cada anillo están en: `(r·cos(2πi/N), r·sin(2πi/N), h)`

---

## Paso 1 — Crear el anillo base (10 min)

Descomenta el bloque que crea un único anillo de N vértices a Z=0.
Verifica que los vértices forman un círculo en el viewport.

---

## Paso 2 — Crear todos los anillos (12 min)

Descomenta el bloque que crea H+1 anillos a alturas equidistantes.

---

## Paso 3 — Crear caras laterales (12 min)

Descomenta el bloque que crea quads entre cada par de anillos consecutivos.
Asegura el winding order correcto para que las normales apunten hacia afuera.

---

## Paso 4 — Cerrar las tapas (8 min)

Descomenta el bloque que añade los vértices centrales y crea las tapas trianguladas.

---

## Paso 5 — Verificar el resultado (3 min)

Descomenta el bloque de verificación que imprime estadísticas y comprueba manifold.

---

## Output Esperado (N=8, H=3, radius=1.0, height=2.0)

```
=== CILINDRO PROCEDURAL ===
  Parámetros: N=8 lados, H=3 segmentos, r=1.0, h=2.0
  Vértices: 42  (8 × 4 anillos + 2 tapas)
  Aristas:  88
  Caras:    48  (24 laterales + 2×8 tapas)
  Quads laterales: 24  ✅
  Tris de tapa:    16  ✅
  Manifold: True
```

---

## Entregables

```
ejercicio-03-cilindro.png    ← viewport del cilindro en Wireframe y Solid
ejercicio-03-output.png      ← captura de consola con las estadísticas
```
