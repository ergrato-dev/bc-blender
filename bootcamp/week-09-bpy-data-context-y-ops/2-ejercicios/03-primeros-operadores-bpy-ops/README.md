# Ejercicio 03: Primeros Operadores con bpy.ops

**Duración estimada:** 50 minutos
**Entregable:** captura del viewport mostrando los objetos creados y renombrados por el script

---

## Qué vas a practicar

- Usar el Info Editor para descubrir el código de operaciones manuales
- Ejecutar `bpy.ops.mesh.primitive_cube_add()` y otros operadores de primitivas
- Leer el valor de retorno de un operador (`FINISHED` vs `CANCELLED`)
- Usar `bpy.ops.object.select_all()`, `.delete()` y `.duplicate()`
- Comparar acceso directo a propiedades vs uso de operadores

---

## Preparación: Activar Developer Extras

Antes de empezar:

```
Edit > Preferences > Interface > Display > Developer Extras ✅
```

Ahora hovea sobre cualquier botón de la UI para ver su tooltip con el código Python.

---

## Paso 1 — Descubrir operadores con el Info Editor (10 min)

Realiza estas acciones manualmente y observa el Info Editor:

1. `Shift+A > Mesh > Cube` → observa el operador en el Info Editor
2. `X > Delete` sobre el cubo → observa el operador
3. `Ctrl+Z` para deshacer
4. Copia los operadores que ves al script del ejercicio

El Info Editor está en el workspace **Scripting** o abriendo `Editor Type → Info`.

---

## Paso 2 — Crear objetos con bpy.ops (10 min)

Descomenta el bloque que crea varios objetos primitivos con posiciones distintas.
Ejecuta y verifica en el viewport que los objetos aparecen donde se indica.

---

## Paso 3 — Seleccionar y eliminar por script (10 min)

Descomenta el bloque que usa `bpy.ops.object.select_all()` y `bpy.ops.object.delete()`.

---

## Paso 4 — Acceso directo vs bpy.ops (15 min)

Compara dos formas de mover un objeto. Ejecuta ambas y verifica que el resultado
es idéntico, pero uno es más eficiente que el otro.

---

## Paso 5 — Leer el retorno de un operador (5 min)

Descomenta el bloque que verifica si un operador tuvo éxito o fue cancelado.

---

## Output Esperado

Después de ejecutar el script completo, el viewport debe mostrar 4 cubos
en posiciones distintas. La consola debe mostrar:

```
=== CREANDO OBJETOS ===
  Creado: Cube      → {'FINISHED'}
  Creado: Cube.001  → {'FINISHED'}
  Creado: Cube.002  → {'FINISHED'}
  Creado: Cube.003  → {'FINISHED'}

=== RETORNO DE OPERADOR ===
  select_all DESELECT → {'FINISHED'}
  delete (sin selección) → {'CANCELLED'}
```

---

## Entregables

```
ejercicio-03-viewport.png    ← captura del viewport con los 4 cubos creados por script
ejercicio-03-output.png      ← captura de la consola con los retornos de operadores
```
