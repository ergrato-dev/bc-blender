import bpy

# ============================================================
# EJERCICIO 03: Primeros operadores con bpy.ops
# Ejecutar con Alt+P desde el Script Editor de Blender.
# ============================================================


# ============================================================
# PASO 1: Limpiar la escena antes de empezar
# ============================================================
#
# Deseleccionamos y eliminamos todos los objetos existentes para
# partir de una escena limpia. Esto usa dos operadores:
#   bpy.ops.object.select_all(action='SELECT') → selecciona todo
#   bpy.ops.object.delete()                    → elimina la selección
#
# Descomenta las siguientes líneas:
# bpy.ops.object.select_all(action='SELECT')
# bpy.ops.object.delete()
# print("Escena limpia.")


# ============================================================
# PASO 2: Crear objetos primitivos con bpy.ops
# ============================================================
#
# bpy.ops.mesh.primitive_cube_add() crea un cubo en la ubicación indicada.
# El operador devuelve {'FINISHED'} si tuvo éxito.
# Blender automáticamente nombra los objetos "Cube", "Cube.001", etc.
#
# Descomenta las siguientes líneas:
# print("\n=== CREANDO OBJETOS ===")
#
# posiciones = [(0, 0, 0), (3, 0, 0), (0, 3, 0), (3, 3, 0)]
# for x, y, z in posiciones:
#     resultado = bpy.ops.mesh.primitive_cube_add(size=1.5, location=(x, y, z))
#     # Después de crear el objeto, es el objeto activo
#     nombre = bpy.context.active_object.name
#     print(f"  Creado: {nombre:12s} → {resultado}")


# ============================================================
# PASO 3: Acceso directo vs bpy.ops para mover un objeto
# ============================================================
#
# Mover un objeto se puede hacer de dos formas:
#   A) Con bpy.ops.transform.translate() — pasa por el historial de undo
#   B) Modificando .location directamente — más rápido, no registra undo
#
# Descomenta las siguientes líneas para comparar:
# cubo = bpy.data.objects.get("Cube")
# if cubo:
#     print(f"\nPosición inicial: {list(cubo.location)}")
#
#     # Opción A: con operador (requiere que el objeto esté activo y seleccionado)
#     cubo.select_set(True)
#     bpy.context.view_layer.objects.active = cubo
#     resultado_a = bpy.ops.transform.translate(value=(0, 0, 1))
#     print(f"  Opción A (bpy.ops): nueva posición Z = {cubo.location.z:.1f} → {resultado_a}")
#
#     # Opción B: acceso directo (más eficiente en scripts)
#     cubo.location.z = 0.0   # resetear
#     cubo.location.z += 1.0  # mover
#     print(f"  Opción B (directo): nueva posición Z = {cubo.location.z:.1f}")
#
# # Conclusión: en scripts, prefiere el acceso directo cuando es posible.
# # bpy.ops es para operaciones complejas que no tienen acceso directo simple.


# ============================================================
# PASO 4: Leer el retorno de un operador
# ============================================================
#
# Algunos operadores devuelven 'CANCELLED' cuando las condiciones no son
# las correctas (sin objeto seleccionado, modo incorrecto, etc.).
#
# Descomenta las siguientes líneas:
# print("\n=== RETORNO DE OPERADOR ===")
#
# # Deseleccionar todo
# r1 = bpy.ops.object.select_all(action='DESELECT')
# print(f"  select_all DESELECT → {r1}")
#
# # Intentar borrar sin selección (devuelve CANCELLED)
# r2 = bpy.ops.object.delete()
# print(f"  delete (sin selección) → {r2}")
#
# # Verificar resultado antes de continuar
# if 'FINISHED' in r1:
#     print("  La deselección tuvo éxito")
# if 'CANCELLED' in r2:
#     print("  El borrado fue cancelado (correcto: nada seleccionado)")


# ============================================================
# PASO 5: Operadores que requieren contexto específico
# ============================================================
#
# bpy.ops.object.shade_smooth() requiere un objeto activo en Object Mode.
# La forma correcta en Blender 4.0+ es usar context.temp_override().
#
# Descomenta las siguientes líneas:
# cubo = bpy.data.objects.get("Cube")
# if cubo:
#     # ✅ CORRECTO — Blender 4.0+ con temp_override
#     with bpy.context.temp_override(active_object=cubo):
#         resultado = bpy.ops.object.shade_smooth()
#     print(f"\n  shade_smooth en '{cubo.name}' → {resultado}")
#
#     # Verificar: la malla debería tener normals suaves ahora
#     mesh = cubo.data
#     todas_suaves = all(not poly.use_smooth for poly in mesh.polygons)
#     # Nota: use_smooth=False en cada polígono significa "shade flat"
#     # use_smooth=True significa "shade smooth"
#     suaves = sum(1 for p in mesh.polygons if p.use_smooth)
#     print(f"  Polígonos con shade smooth: {suaves}/{len(mesh.polygons)}")
