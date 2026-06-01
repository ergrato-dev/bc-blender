import bpy
import bmesh
import math

# ============================================================
# EJERCICIO 03: Generador de cilindro procedural con BMesh
# Ejecutar con Alt+P. Empieza con una escena vacía.
# ============================================================

N      = 8      # número de lados del cilindro
H      = 3      # número de segmentos en altura
RADIUS = 1.0    # radio
HEIGHT = 2.0    # altura total


# ============================================================
# PASO 1: Crear el anillo base (Z = 0)
# ============================================================
#
# Los vértices de un círculo de radio r en Z=z están en:
#   x = r * cos(2π * i / N)
#   y = r * sin(2π * i / N)
#   z = z
# donde i va de 0 a N-1.
#
# Descomenta las siguientes líneas:
# bm = bmesh.new()
# anillo_base = []
# for i in range(N):
#     angulo = 2 * math.pi * i / N
#     x = RADIUS * math.cos(angulo)
#     y = RADIUS * math.sin(angulo)
#     v = bm.verts.new((x, y, 0.0))
#     anillo_base.append(v)
#
# print(f"\n=== CILINDRO PROCEDURAL ===")
# print(f"  Parámetros: N={N} lados, H={H} segmentos, r={RADIUS}, h={HEIGHT}")
# print(f"  Paso 1 - Anillo base: {len(bm.verts)} vértices")
#
# bm.free()   # liberar esta versión de prueba, recrear en el siguiente paso


# ============================================================
# PASO 2: Crear todos los H+1 anillos
# ============================================================
#
# Los anillos se distribuyen uniformemente desde Z=0 hasta Z=HEIGHT.
# Los almacenamos en una lista de listas: rings[ring][vert_index]
#
# Descomenta las siguientes líneas:
# bm = bmesh.new()
# rings: list[list[bmesh.types.BMVert]] = []
#
# for ring_idx in range(H + 1):
#     z = (ring_idx / H) * HEIGHT    # altura proporcional al índice
#     ring_verts = []
#     for i in range(N):
#         angulo = 2 * math.pi * i / N
#         x = RADIUS * math.cos(angulo)
#         y = RADIUS * math.sin(angulo)
#         v = bm.verts.new((x, y, z))
#         ring_verts.append(v)
#     rings.append(ring_verts)
#
# print(f"  Paso 2 - Anillos creados: {len(rings)} × {N} verts = {len(bm.verts)} total")


# ============================================================
# PASO 3: Crear caras laterales (quads entre anillos consecutivos)
# ============================================================
#
# Entre el anillo r y el anillo r+1, la cara del segmento i está formada por:
#   rings[r][i], rings[r][(i+1)%N], rings[r+1][(i+1)%N], rings[r+1][i]
# (el módulo N cierra el cilindro en el último segmento)
#
# El winding order: antihorario visto desde afuera → normal hacia afuera.
# Para un cilindro, las normales deben apuntar hacia fuera del eje central.
#
# Descomenta las siguientes líneas:
# for ring_idx in range(H):           # entre pares de anillos consecutivos
#     r_bot = rings[ring_idx]         # anillo inferior del par
#     r_top = rings[ring_idx + 1]     # anillo superior del par
#     for i in range(N):
#         j = (i + 1) % N            # siguiente vértice en el anillo (wrap)
#         # Winding antihorario visto desde afuera:
#         # bot[i] → bot[j] → top[j] → top[i]
#         bm.faces.new([r_bot[i], r_bot[j], r_top[j], r_top[i]])
#
# print(f"  Paso 3 - Caras laterales: {len(bm.faces)} caras (quads)")


# ============================================================
# PASO 4: Cerrar las tapas con triángulos
# ============================================================
#
# Tapa inferior (Z=0): vértice central en (0,0,0) + triángulos hacia rings[0]
# Tapa superior (Z=HEIGHT): vértice central en (0,0,HEIGHT) + triángulos hacia rings[H]
#
# Winding para la tapa inferior (normal → -Z): bot_center → rings[0][i+1] → rings[0][i]
# Winding para la tapa superior (normal → +Z): top_center → rings[H][i] → rings[H][i+1]
#
# Descomenta las siguientes líneas:
# v_bot_center = bm.verts.new((0.0, 0.0, 0.0))
# v_top_center = bm.verts.new((0.0, 0.0, HEIGHT))
#
# for i in range(N):
#     j = (i + 1) % N
#     # Tapa inferior (normal apunta hacia -Z)
#     bm.faces.new([v_bot_center, rings[0][j], rings[0][i]])
#     # Tapa superior (normal apunta hacia +Z)
#     bm.faces.new([v_top_center, rings[H][i], rings[H][j]])
#
# bm.normal_update()
# print(f"  Paso 4 - Tras tapas: {len(bm.verts)} verts, {len(bm.edges)} edges, {len(bm.faces)} faces")


# ============================================================
# PASO 5: Verificar y volcar a la escena
# ============================================================
#
# Verificamos que la malla es manifold (todas las aristas tienen exactamente 2 caras).
# Contamos por tipo de cara y volcamos el BMesh a un objeto.
#
# Descomenta las siguientes líneas:
# quads_lat  = sum(1 for f in bm.faces if len(f.verts) == 4)
# tris_cap   = sum(1 for f in bm.faces if len(f.verts) == 3)
# manifold   = all(e.is_manifold for e in bm.edges)
#
# print(f"  Quads laterales: {quads_lat:3d}  {'✅' if quads_lat == N*H else '❌'}")
# print(f"  Tris de tapa:    {tris_cap:3d}  {'✅' if tris_cap == 2*N else '❌'}")
# print(f"  Manifold: {'True ✅' if manifold else 'False ❌ — hay aristas con ≠2 caras'}")
#
# # Volcar a la escena
# mesh = bpy.data.meshes.new("Cilindro_mesh")
# bm.to_mesh(mesh)
# mesh.update()
# bm.free()
#
# obj = bpy.data.objects.new("Cilindro", mesh)
# bpy.context.scene.collection.objects.link(obj)
# print(f"\n  Objeto 'Cilindro' creado en la escena.")
