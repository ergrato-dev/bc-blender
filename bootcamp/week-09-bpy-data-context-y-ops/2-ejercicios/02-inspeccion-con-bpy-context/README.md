# Ejercicio 02: Inspección del Estado con bpy.context

**Duración estimada:** 40 minutos
**Entregable:** captura del output de la consola mostrando el estado del contexto antes y después de cambiar la selección

---

## Qué vas a practicar

- Leer `bpy.context.active_object` y manejar el caso `None`
- Acceder a `bpy.context.selected_objects` y contar/listar la selección
- Cambiar el objeto activo con `bpy.context.view_layer.objects.active`
- Seleccionar y deseleccionar objetos con `.select_set()`
- Leer `bpy.context.mode` y `bpy.context.scene`

---

## Escena de Prueba

Usa la misma escena del ejercicio anterior (Cube, Sphere, Cylinder, Light, Camera).

Antes de ejecutar cada bloque, prueba a seleccionar distintos objetos en el viewport
para ver cómo cambia el output del script.

---

## Paso 1 — Leer el estado actual (10 min)

Ejecuta el bloque que lee `active_object` y `selected_objects`.
Cambia la selección en el viewport y vuelve a ejecutar para ver la diferencia.

---

## Paso 2 — Manejar el caso None (8 min)

`bpy.context.active_object` puede ser `None` si no hay ningún objeto activo
(por ejemplo, si clicas en el vacío del viewport). Descomenta el bloque que
maneja este caso correctamente.

---

## Paso 3 — Cambiar la selección por script (12 min)

Descomenta el bloque que deselecciona todo y luego selecciona solo los objetos
de tipo `'MESH'`. Verifica en el viewport que el resultado es correcto.

---

## Paso 4 — Leer modo y escena (10 min)

Lee el modo actual (`bpy.context.mode`) y las propiedades de la escena activa.
Prueba a entrar en Edit Mode manualmente en el viewport y ejecutar el script
de nuevo para ver el cambio.

---

## Output Esperado

```
=== ESTADO DEL CONTEXTO ===
  Objeto activo:  Cube (MESH)
  Seleccionados:  2 objetos
    - Cube
    - Sphere
  Modo actual:    OBJECT
  Escena:         Scene | fotograma: 1

=== DESPUÉS DE CAMBIAR SELECCIÓN POR SCRIPT ===
  Meshes seleccionados (3): Cube, Sphere, Cylinder
  Objeto activo:  Cube (primer mesh encontrado)
```

---

## Entregables

```
ejercicio-02-output.png    ← captura de la consola con el output antes y después
```
