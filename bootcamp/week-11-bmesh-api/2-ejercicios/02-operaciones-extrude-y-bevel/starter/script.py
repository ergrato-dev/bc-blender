import bpy
import bmesh
import mathutils

# ============================================================
# EJERCICIO 02: Extruir y biselar con bmesh.ops
# Ejecutar con Alt+P. Empieza con una escena vacía.
# ============================================================


# ─── Función de utilidad (no comentada) ─────────────────────
def bm_to_scene(bm: bmesh.types.BMesh, name: str) -> bpy.types.Object:
    """Vuelca el BMesh a un objeto nuevo en la escena."""
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
    mesh = bpy.data.meshes.new(name + "_mesh")
    bm.to_mesh(mesh)
    mesh.update()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    return obj


# ============================================================
# PASO 1: Crear un quad base 1×1 en Z=0
# ============================================================
#
# bm.verts.new((x,y,z)) crea un nuevo vértice.
# bm.faces.new([v1,v2,v3,v4]) crea una cara con esos vértices.
# El orden de los vértices determina la dirección de la normal.
#
# Descomenta las siguientes líneas:
# bm = bmesh.new()
#
# # 4 vértices del quad, en orden antihorario visto desde arriba (normal → +Z)
# v1 = bm.verts.new((-0.5, -0.5, 0.0))
# v2 = bm.verts.new(( 0.5, -0.5, 0.0))
# v3 = bm.verts.new(( 0.5,  0.5, 0.0))
# v4 = bm.verts.new((-0.5,  0.5, 0.0))
# bm.faces.new([v1, v2, v3, v4])
# bm.normal_update()
#
# print(f"\n=== COLUMNA GENERADA ===")
# print(f"  Paso 1 - Base quad: {len(bm.verts)} verts, "
#       f"{len(bm.edges)} edges, {len(bm.faces)} faces")


# ============================================================
# PASO 2: Extruir el quad una sola vez hacia arriba
# ============================================================
#
# extrude_face_region(bm, geom=[faces, edges, verts]) duplica la geometría.
# ret["geom"] contiene la nueva geometría (mezcla de BMVert, BMEdge, BMFace).
# Hay que filtrar por tipo para obtener solo los verts nuevos.
# Luego translate() mueve esos verts a la posición destino.
#
# Descomenta las siguientes líneas:
# # geom debe incluir faces, las edges de borde y los verts del borde
# ret = bmesh.ops.extrude_face_region(bm, geom=bm.faces[:])
#
# # Filtrar solo los nuevos vértices
# nuevos_verts = [g for g in ret["geom"] if isinstance(g, bmesh.types.BMVert)]
#
# # Mover los nuevos verts 3 unidades en Z
# bmesh.ops.translate(
#     bm,
#     verts=nuevos_verts,
#     vec=mathutils.Vector((0.0, 0.0, 3.0)),
# )
#
# print(f"  Paso 2 - Tras extrude: {len(bm.verts)} verts, "
#       f"{len(bm.edges)} edges, {len(bm.faces)} faces")


# ============================================================
# PASO 3: Extruir en bucle → columna escalonada
# ============================================================
#
# Si queremos una columna con varios segmentos, extruimos la cara SUPERIOR
# en cada iteración. La cara superior es siempre la última cara añadida.
# Una forma fiable: tras cada extrude, buscar la cara con mayor Z promedio.
#
# Descomenta las siguientes líneas:
# alturas = [0.8, 0.6, 0.5, 0.4, 0.3]    # altura de cada segmento
#
# for altura in alturas:
#     # La cara superior actual: la que tiene el mayor Z en su centro
#     cara_top = max(bm.faces, key=lambda f: f.calc_center_median().z)
#
#     ret = bmesh.ops.extrude_face_region(bm, geom=[cara_top])
#     nuevos_verts = [g for g in ret["geom"] if isinstance(g, bmesh.types.BMVert)]
#     bmesh.ops.translate(
#         bm,
#         verts=nuevos_verts,
#         vec=mathutils.Vector((0.0, 0.0, altura)),
#     )
#
# print(f"  Paso 3 - Columna escalonada: {len(bm.verts)} verts, "
#       f"{len(bm.edges)} edges, {len(bm.faces)} faces")


# ============================================================
# PASO 4: Biselar las aristas superiores
# ============================================================
#
# Queremos biselar solo las aristas de la cara top.
# Las identificamos por tener los dos vértices al mayor Z de la malla.
#
# Descomenta las siguientes líneas:
# z_max = max(v.co.z for v in bm.verts)
# TOLERANCE = 0.001
#
# # Aristas donde AMBOS vértices están en el top
# aristas_top = [
#     e for e in bm.edges
#     if abs(e.verts[0].co.z - z_max) < TOLERANCE
#     and abs(e.verts[1].co.z - z_max) < TOLERANCE
# ]
#
# bmesh.ops.bevel(
#     bm,
#     geom=aristas_top,
#     offset=0.05,
#     segments=2,
#     profile=0.5,
#     affect='EDGES',
# )
#
# print(f"  Paso 4 - Tras bevel (seg=2): {len(bm.verts)} verts, "
#       f"{len(bm.edges)} edges, {len(bm.faces)} faces")
#
# # Volcar a la escena
# obj = bm_to_scene(bm, "Columna")
# bm.free()
# print(f"\n  Objeto '{obj.name}' creado en la escena.")
