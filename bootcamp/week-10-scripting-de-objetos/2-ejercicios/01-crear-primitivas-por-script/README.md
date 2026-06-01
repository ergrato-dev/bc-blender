# Ejercicio 01: Crear Primitivas por Script — Dos Métodos

**Duración estimada:** 45 minutos
**Entregable:** captura del viewport con los objetos creados por ambos métodos, etiquetados en el Outliner

---

## Qué vas a practicar

- Crear objetos con `bpy.ops.mesh.primitive_*_add()` (Método A)
- Crear objetos con `bpy.data.objects.new()` + `mesh.from_pydata()` (Método B)
- Comparar los dos enfoques en velocidad, control y comportamiento
- Eliminar objetos y mallas correctamente sin dejar huérfanos

---

## Escena de Prueba

Empieza con una escena vacía (elimina todos los objetos con `A → X → Delete`).

---

## Paso 1 — Método A: bpy.ops (10 min)

Descomenta el bloque del Método A. Después de ejecutar, observa:
- ¿Cuántos objetos creó?
- ¿Qué nombre tienen?
- ¿Están en el Outliner en `Scene Collection`?

---

## Paso 2 — Método B: API directa con from_pydata (20 min)

Descomenta el bloque del Método B. Después de ejecutar, observa:
- Los objetos aparecen en `Scene Collection`
- La geometría es una caja sólida (6 caras quad)
- Los nombres son descriptivos tanto en el objeto como en la malla

Prueba a cambiar los parámetros `w`, `d`, `h` y vuelve a ejecutar.

---

## Paso 3 — Eliminar sin dejar huérfanos (8 min)

Descomenta el bloque de limpieza y observa que tras ejecutarlo:
- Los objetos desaparecen del viewport
- En `bpy.data.meshes` tampoco quedan mallas residuales

---

## Paso 4 — Comparación de rendimiento (7 min)

Descomenta el bloque de benchmark que crea 100 objetos con cada método y mide el tiempo.

---

## Output Esperado

```
=== MÉTODO A: bpy.ops ===
  Creados: Cube, Cube.001, Cube.002

=== MÉTODO B: API directa ===
  Creado: Box_00 | malla: Box_00_mesh | verts: 8 | faces: 6
  Creado: Box_01 | malla: Box_01_mesh | verts: 8 | faces: 6
  Creado: Box_02 | malla: Box_02_mesh | verts: 8 | faces: 6

=== LIMPIEZA ===
  Eliminado: Box_00 | malla también eliminada
  Eliminado: Box_01 | malla también eliminada
  Eliminado: Box_02 | malla también eliminada
  Objetos en bpy.data.objects: 3  (solo los del Método A)
```

---

## Entregables

```
ejercicio-01-viewport.png    ← viewport mostrando objetos de ambos métodos
```
