import bpy
import time

# ============================================================
# EJERCICIO 01: Crear primitivas por script — dos métodos
# Ejecutar con Alt+P desde el Script Editor de Blender.
# Empieza con una escena vacía.
# ============================================================


# ============================================================
# MÉTODO A: bpy.ops — simple, depende del contexto
# ============================================================
#
# bpy.ops.mesh.primitive_cube_add() crea un cubo con geometría completa,
# lo hace activo en bpy.context.active_object y lo añade a scene.collection.
# Blender auto-renombra si hay conflictos: "Cube", "Cube.001", "Cube.002"...
#
# Descomenta las siguientes líneas:
# print("\n=== MÉTODO A: bpy.ops ===")
#
# posiciones_a = [(0, 0, 0), (3, 0, 0), (6, 0, 0)]
# nombres_a = []
# for x, y, z in posiciones_a:
#     bpy.ops.mesh.primitive_cube_add(size=1.0, location=(x, y, z))
#     nombre = bpy.context.active_object.name
#     nombres_a.append(nombre)
#
# print(f"  Creados: {', '.join(nombres_a)}")
# print(f"  Total en bpy.data.objects: {len(bpy.data.objects)}")


# ============================================================
# MÉTODO B: API directa — control total, sin contexto
# ============================================================
#
# Los pasos son siempre:
#   1. bpy.data.meshes.new(nombre)      → crea el ID block de malla
#   2. bpy.data.objects.new(nombre, m)  → crea el objeto, vinculado a la malla
#   3. scene.collection.objects.link(o) → lo añade al viewport
#   4. mesh.from_pydata(v, e, f)        → construye la geometría
#   5. mesh.update()                    → recalcula normales e índices
#
# Descomenta las siguientes líneas:
# print("\n=== MÉTODO B: API directa ===")
#
# def create_box(name: str, w: float, d: float, h: float,
#                location: tuple = (0, 0, 0)) -> bpy.types.Object:
#     mesh = bpy.data.meshes.new(name + "_mesh")
#     obj  = bpy.data.objects.new(name, mesh)
#     bpy.context.scene.collection.objects.link(obj)
#     obj.location = location
#
#     verts = [
#         (-w/2, -d/2, 0), ( w/2, -d/2, 0), ( w/2,  d/2, 0), (-w/2,  d/2, 0),
#         (-w/2, -d/2, h), ( w/2, -d/2, h), ( w/2,  d/2, h), (-w/2,  d/2, h),
#     ]
#     faces = [
#         (0, 1, 2, 3), (4, 7, 6, 5),
#         (0, 4, 5, 1), (2, 6, 7, 3),
#         (1, 5, 6, 2), (3, 7, 4, 0),
#     ]
#     mesh.from_pydata(verts, [], faces)
#     mesh.update()
#     return obj
#
# posiciones_b = [(0, 4, 0), (3, 4, 0), (6, 4, 0)]
# for i, (x, y, z) in enumerate(posiciones_b):
#     obj = create_box(f"Box_{i:02d}", w=1.5, d=1.5, h=2.0, location=(x, y, z))
#     mesh = obj.data
#     print(f"  Creado: {obj.name:12s} | malla: {mesh.name:17s} | "
#           f"verts: {len(mesh.vertices)} | faces: {len(mesh.polygons)}")


# ============================================================
# LIMPIEZA: eliminar sin dejar huérfanos
# ============================================================
#
# bpy.data.objects.remove(obj, do_unlink=True) elimina el objeto.
# Pero la malla (obj.data) NO se elimina automáticamente.
# Hay que verificar mesh.users == 0 antes de eliminarla.
#
# Descomenta las siguientes líneas:
# print("\n=== LIMPIEZA ===")
#
# # Eliminar solo los objetos del Método B (los que empiezan con "Box_")
# to_delete = [o for o in bpy.data.objects if o.name.startswith("Box_")]
# for obj in to_delete:
#     mesh = obj.data if obj.type == 'MESH' else None
#     nombre = obj.name
#     bpy.data.objects.remove(obj, do_unlink=True)
#     if mesh and mesh.users == 0:
#         bpy.data.meshes.remove(mesh)
#         print(f"  Eliminado: {nombre:12s} | malla también eliminada")
#     else:
#         print(f"  Eliminado: {nombre:12s} | malla tiene otros usuarios")
#
# print(f"  Objetos en bpy.data.objects: {len(bpy.data.objects)}")
# print(f"  Mallas en bpy.data.meshes:   {len(bpy.data.meshes)}")


# ============================================================
# BENCHMARK: comparar velocidad de ambos métodos
# ============================================================
#
# Crea 50 objetos con cada método y mide el tiempo total.
# La diferencia es significativa en scripts de producción.
#
# Descomenta las siguientes líneas:
# N = 50
# print(f"\n=== BENCHMARK: {N} objetos ===")
#
# # Limpiar escena
# bpy.ops.object.select_all(action='SELECT')
# bpy.ops.object.delete()
#
# # Método A
# t0 = time.perf_counter()
# for i in range(N):
#     bpy.ops.mesh.primitive_cube_add(location=(i * 0.1, 0, 0))
# t_ops = time.perf_counter() - t0
#
# bpy.ops.object.select_all(action='SELECT')
# bpy.ops.object.delete()
#
# # Método B
# t0 = time.perf_counter()
# scene = bpy.context.scene
# for i in range(N):
#     m = bpy.data.meshes.new(f"B{i}_mesh")
#     o = bpy.data.objects.new(f"B{i}", m)
#     scene.collection.objects.link(o)
#     verts = [(-0.5,-0.5,0),(0.5,-0.5,0),(0.5,0.5,0),(-0.5,0.5,0)]
#     faces = [(0, 1, 2, 3)]
#     m.from_pydata(verts, [], faces)
#     m.update()
# t_direct = time.perf_counter() - t0
#
# print(f"  bpy.ops:    {t_ops:.3f}s ({t_ops/N*1000:.1f}ms por objeto)")
# print(f"  API directa: {t_direct:.3f}s ({t_direct/N*1000:.1f}ms por objeto)")
# print(f"  Ratio: API directa es {t_ops/t_direct:.1f}x más rápida")
