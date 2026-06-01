import bpy

# ============================================================
# EJERCICIO 02: Inspección del estado con bpy.context
# Ejecutar con Alt+P desde el Script Editor de Blender.
# ============================================================


# ============================================================
# PASO 1: Leer el objeto activo y los seleccionados
# ============================================================
#
# bpy.context.active_object → el objeto con contorno naranja (puede ser None)
# bpy.context.selected_objects → lista de todos los objetos seleccionados
#
# Cambia la selección en el viewport y ejecuta de nuevo para ver la diferencia.
#
# Descomenta las siguientes líneas:
# print("\n=== ESTADO DEL CONTEXTO ===")
#
# activo = bpy.context.active_object
# if activo is not None:
#     print(f"  Objeto activo:  {activo.name} ({activo.type})")
# else:
#     print("  Objeto activo:  None (nada activo)")
#
# seleccionados = bpy.context.selected_objects
# print(f"  Seleccionados:  {len(seleccionados)} objetos")
# for s in seleccionados:
#     print(f"    - {s.name}")


# ============================================================
# PASO 2: Leer modo y escena activa
# ============================================================
#
# bpy.context.mode devuelve el modo actual como string:
#   'OBJECT', 'EDIT_MESH', 'SCULPT', 'POSE', etc.
#
# bpy.context.scene es la escena activa (bpy.types.Scene).
#
# Descomenta las siguientes líneas:
# modo = bpy.context.mode
# escena = bpy.context.scene
# print(f"  Modo actual:    {modo}")
# print(f"  Escena:         {escena.name} | fotograma: {escena.frame_current}")
# print(f"  FPS:            {escena.render.fps}")
# print(f"  Objetos en escena: {len(escena.objects)}")


# ============================================================
# PASO 3: Cambiar la selección desde script
# ============================================================
#
# Para cambiar la selección no se usa bpy.context directamente
# (es mayormente read-only). Se usa .select_set() en cada objeto
# y view_layer.objects.active para cambiar el activo.
#
# Descomenta las siguientes líneas:
# print("\n=== DESPUÉS DE CAMBIAR SELECCIÓN POR SCRIPT ===")
#
# # 1. Deseleccionar todo
# for obj in bpy.context.scene.objects:
#     obj.select_set(False)
#
# # 2. Seleccionar solo los meshes
# meshes = [obj for obj in bpy.context.scene.objects if obj.type == 'MESH']
# for obj in meshes:
#     obj.select_set(True)
#
# # 3. Hacer activo el primer mesh encontrado
# if meshes:
#     bpy.context.view_layer.objects.active = meshes[0]
#
# # 4. Verificar el nuevo estado
# activo_nuevo = bpy.context.active_object
# selec_nuevo  = bpy.context.selected_objects
# nombres = ", ".join(s.name for s in selec_nuevo)
# print(f"  Meshes seleccionados ({len(selec_nuevo)}): {nombres}")
# if activo_nuevo:
#     print(f"  Objeto activo:  {activo_nuevo.name} (primer mesh encontrado)")


# ============================================================
# PASO 4: Comparar bpy.context vs obj.select_get()
# ============================================================
#
# bpy.context.selected_objects es la lista global de seleccionados.
# obj.select_get() es el estado de selección individual de un objeto.
# Ambos deben ser consistentes.
#
# Descomenta las siguientes líneas:
# print("\n=== COMPARACIÓN: context vs select_get() ===")
# ctx_seleccionados = {obj.name for obj in bpy.context.selected_objects}
#
# for obj in bpy.context.scene.objects:
#     en_context = obj.name in ctx_seleccionados
#     select_get  = obj.select_get()
#     consistente = "✅" if en_context == select_get else "❌ INCONSISTENTE"
#     print(f"  {obj.name:20s} | context: {str(en_context):5s} | "
#           f"select_get: {str(select_get):5s} | {consistente}")
