# Ejercicio 03: Colecciones — Crear, Anidar y Vincular

**Duración estimada:** 50 minutos
**Entregable:** captura del Outliner mostrando la estructura de colecciones anidadas

---

## Qué vas a practicar

- Crear colecciones con `bpy.data.collections.new()`
- Enlazar colecciones a la escena con `scene.collection.children.link()`
- Anidar colecciones dentro de otras con `parent_col.children.link(child_col)`
- Vincular objetos a colecciones específicas (no solo a `scene.collection`)
- Controlar la visibilidad de colecciones completas

---

## Escena de Prueba

Empieza con una escena vacía. El script construye todo desde cero.

---

## Paso 1 — Crear una colección raíz (8 min)

Descomenta el bloque que crea la colección `"Workshop"` y la enlaza a `scene.collection`.
Verifica en el Outliner que aparece.

---

## Paso 2 — Crear sub-colecciones (10 min)

Descomenta el bloque que crea `"Mesas"` y `"Sillas"` dentro de `"Workshop"`.
Observa la estructura en el Outliner.

---

## Paso 3 — Crear objetos y vincularlos a la colección correcta (15 min)

Descomenta el bloque que crea 3 mesas (cubos bajos y anchos) en `"Mesas"`
y 3 sillas (cubos altos y estrechos) en `"Sillas"`.

**Importante**: los objetos deben vincularse **directamente a su sub-colección**,
no a `scene.collection`.

---

## Paso 4 — Verificar la estructura (10 min)

Descomenta el bloque que itera la jerarquía y la imprime como árbol.
Verifica que coincide con lo que muestra el Outliner.

---

## Paso 5 — Visibilidad de colecciones (7 min)

Descomenta el bloque que oculta la colección `"Sillas"` y verifica en el viewport.

---

## Output Esperado

```
=== ESTRUCTURA DE COLECCIONES ===
  Workshop/
    Mesas/
      Mesa_01  (loc: 0.0, 0.0, 0.0)
      Mesa_02  (loc: 3.0, 0.0, 0.0)
      Mesa_03  (loc: 6.0, 0.0, 0.0)
    Sillas/
      Silla_01  (loc: 1.5, 1.5, 0.0)
      Silla_02  (loc: 4.5, 1.5, 0.0)
      Silla_03  (loc: 7.5, 1.5, 0.0)

  Total objetos en Workshop: 6
```

---

## Entregables

```
ejercicio-03-outliner.png    ← captura del Outliner con colecciones anidadas
ejercicio-03-viewport.png    ← viewport mostrando mesas y sillas
```
