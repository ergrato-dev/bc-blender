import bpy
import bmesh
import math

# ============================================================
# EJERCICIO 01: Leer y deformar vértices con BMesh
# Ejecutar con Alt+P. Escena: Plane subdividido 8 veces.
# ============================================================


# ============================================================
# PASO 1: Analizar la topología de la malla
# ============================================================
#
# Flujo A (Object Mode): from_mesh() → editar → to_mesh() → free()
# Esta es la forma segura de leer/modificar una malla desde un script.
#
# Descomenta las siguientes líneas:
# obj = bpy.context.active_object
# if not obj or obj.type != 'MESH':
#     print("ERROR: Selecciona un objeto MESH")
# else:
#     bm = bmesh.new()
#     bm.from_mesh(obj.data)
#
#     n_verts = len(bm.verts)
#     n_edges = len(bm.edges)
#     n_faces = len(bm.faces)
#
#     tris  = sum(1 for f in bm.faces if len(f.verts) == 3)
#     quads = sum(1 for f in bm.faces if len(f.verts) == 4)
#     ngons = sum(1 for f in bm.faces if len(f.verts) > 4)
#
#     manifold   = sum(1 for e in bm.edges if e.is_manifold)
#     boundary   = sum(1 for e in bm.edges if e.is_boundary)
#
#     print(f"\n=== ANÁLISIS DE MALLA ===")
#     print(f"  Vértices: {n_verts} | Aristas: {n_edges} | Caras: {n_faces}")
#     print(f"  Quads: {quads} | Triángulos: {tris} | N-gons: {ngons}")
#     print(f"  Aristas manifold: {manifold} | Boundary: {boundary}")
#
#     bm.free()


# ============================================================
# PASO 2: Imprimir los primeros 10 vértices
# ============================================================
#
# vert.co es un Vector(x, y, z) modificable.
# vert.normal es el vector normal del vértice (no modificable directamente).
# vert.index es el índice del vértice dentro de la secuencia.
#
# Descomenta las siguientes líneas:
# obj = bpy.context.active_object
# if obj and obj.type == 'MESH':
#     bm = bmesh.new()
#     bm.from_mesh(obj.data)
#
#     print(f"\n=== PRIMEROS 10 VÉRTICES ===")
#     for i, vert in enumerate(bm.verts):
#         if i >= 10:
#             break
#         co  = vert.co
#         nor = vert.normal
#         print(f"  v{i:02d}: co=({co.x:6.2f},{co.y:6.2f},{co.z:6.2f}) | "
#               f"normal=({nor.x:5.2f},{nor.y:5.2f},{nor.z:5.2f})")
#
#     bm.free()


# ============================================================
# PASO 3: Aplicar deformación senoidal
# ============================================================
#
# Para cada vértice: z = sin(x * freq) * cos(y * freq) * amplitude
# Después de modificar posiciones siempre llamar bm.normal_update()
# para que las normales reflejen la nueva geometría.
#
# Descomenta las siguientes líneas:
# FREQ      = math.pi    # frecuencia de la onda (prueba con 1.0, 2.0, math.pi)
# AMPLITUDE = 0.5        # altura máxima de la onda (prueba con 0.2, 0.5, 1.0)
#
# obj = bpy.context.active_object
# if obj and obj.type == 'MESH':
#     bm = bmesh.new()
#     bm.from_mesh(obj.data)
#
#     for vert in bm.verts:
#         x, y = vert.co.x, vert.co.y
#         vert.co.z = math.sin(x * FREQ) * math.cos(y * FREQ) * AMPLITUDE
#
#     # Actualizar normales para reflejar la nueva geometría
#     bm.normal_update()
#
#     # Escribir cambios de vuelta a la malla
#     bm.to_mesh(obj.data)
#     obj.data.update()
#     bm.free()
#
#     print(f"\n=== DEFORMACIÓN SENOIDAL (freq={FREQ:.2f}, amplitude={AMPLITUDE}) ===")


# ============================================================
# PASO 4: Verificar la deformación
# ============================================================
#
# Releer la malla tras la modificación para verificar los valores.
# El Z mínimo y máximo deben estar cerca de ±amplitude.
#
# Descomenta las siguientes líneas:
# obj = bpy.context.active_object
# if obj and obj.type == 'MESH':
#     bm = bmesh.new()
#     bm.from_mesh(obj.data)
#
#     z_vals = [v.co.z for v in bm.verts]
#     z_min  = min(z_vals)
#     z_max  = max(z_vals)
#     print(f"  Z mínimo: {z_min:.3f} | Z máximo: {z_max:.3f}")
#     print(f"  Deformación aplicada: {len(bm.verts)} vértices modificados")
#
#     bm.free()
