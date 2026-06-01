import bpy

# ============================================================
# EJERCICIO 01: Exploración de la escena con bpy.data
# Ejecutar con Alt+P desde el Script Editor de Blender.
# ============================================================


# ============================================================
# PASO 1: Listar todos los objetos de la escena
# ============================================================
#
# bpy.data.objects es una colección BlendDataObjects que contiene
# todos los objetos del archivo .blend.
# Cada elemento es un bpy.types.Object con .name, .type y .location.
#
# Descomenta las siguientes líneas:
# print("\n=== OBJETOS EN LA ESCENA ===")
# for obj in bpy.data.objects:
#     loc = obj.location
#     print(f"  {obj.name:20s} | {obj.type:10s} | "
#           f"loc: ({loc.x:.1f}, {loc.y:.1f}, {loc.z:.1f})")


# ============================================================
# PASO 2: Filtrar objetos por tipo
# ============================================================
#
# Podemos filtrar la colección con una list comprehension.
# obj.type devuelve: 'MESH', 'LIGHT', 'CAMERA', 'EMPTY', 'ARMATURE', ...
#
# Descomenta las siguientes líneas:
# meshes = [obj for obj in bpy.data.objects if obj.type == 'MESH']
# cameras = [obj for obj in bpy.data.objects if obj.type == 'CAMERA']
# lights  = [obj for obj in bpy.data.objects if obj.type == 'LIGHT']
#
# print(f"\n  Meshes:  {len(meshes)}")
# print(f"  Cámaras: {len(cameras)}")
# print(f"  Luces:   {len(lights)}")


# ============================================================
# PASO 3: Leer propiedades de malla (obj.data)
# ============================================================
#
# Para objetos tipo MESH, obj.data es un bpy.types.Mesh.
# Contiene .vertices (colección de vértices) y .polygons (caras).
# El número de elementos se obtiene con len().
#
# Descomenta las siguientes líneas:
# print("\n=== ESTADÍSTICAS DE MALLAS ===")
# for obj in bpy.data.objects:
#     if obj.type != 'MESH':
#         continue
#     mesh = obj.data                     # bpy.types.Mesh
#     n_verts = len(mesh.vertices)
#     n_faces = len(mesh.polygons)
#     n_mats  = len(mesh.materials)
#     sin_mat = "  ⚠ sin material" if n_mats == 0 else ""
#     print(f"  {obj.name:12s} | vértices: {n_verts:5d} | "
#           f"caras: {n_faces:5d} | materiales: {n_mats}{sin_mat}")


# ============================================================
# PASO 4: Verificar materiales asignados
# ============================================================
#
# mesh.materials es una colección de bpy.types.Material.
# Un slot puede estar vacío (contener None) aunque el slot exista.
# Un mesh puede tener la lista materials vacía (sin slots en absoluto).
#
# Descomenta las siguientes líneas:
# print("\n=== MATERIALES POR OBJETO ===")
# for obj in bpy.data.objects:
#     if obj.type != 'MESH':
#         continue
#     mats = obj.data.materials
#     if len(mats) == 0:
#         print(f"  {obj.name:20s} → sin slots de material")
#     else:
#         for i, mat in enumerate(mats):
#             nombre = mat.name if mat else "(slot vacío)"
#             print(f"  {obj.name:20s} → slot {i}: {nombre}")


# ============================================================
# PASO 5: Acceso por nombre — seguro vs directo
# ============================================================
#
# Dos formas de acceder por nombre:
#   bpy.data.objects["Nombre"]      → KeyError si no existe
#   bpy.data.objects.get("Nombre")  → None si no existe
#
# Descomenta las siguientes líneas:
# print("\n=== ACCESO SEGURO ===")
#
# # Acceso seguro con .get()
# obj_existe   = bpy.data.objects.get("Cube")
# obj_no_existe = bpy.data.objects.get("NoExiste")
#
# if obj_existe:
#     print(f"  Objeto 'Cube' encontrado: {obj_existe.name}")
# if obj_no_existe is None:
#     print("  Objeto 'NoExiste' → None (no se lanzó KeyError)")
#
# # Acceso directo — solo cuando estás seguro que existe
# try:
#     obj_directo = bpy.data.objects["Cube"]
#     print(f"  Acceso directo OK: {obj_directo.name}")
# except KeyError as e:
#     print(f"  KeyError: {e}")
#
# # Verificar existencia antes de acceder
# nombre = "Sphere"
# if nombre in bpy.data.objects:
#     print(f"  '{nombre}' existe en la escena")
# else:
#     print(f"  '{nombre}' NO existe en la escena")
