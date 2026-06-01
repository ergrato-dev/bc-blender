import bpy
import bmesh
import math


# ============================================================
# PROYECTO: Terrain Patch
# Genera un parche de terreno procedural con BMesh.
# ============================================================


def create_terrain_grid(
    bm: bmesh.types.BMesh,
    segments: int,
    size: float,
) -> None:
    """
    Crea un grid de 'segments × segments' quads centrado en el origen.

    Usa bmesh.ops.create_grid() — no from_pydata ni bpy.ops.
    El grid resultante ocupa ±(size/2) en X e Y.
    """
    # TODO: Llamar bmesh.ops.create_grid(
    #           bm,
    #           x_segments=segments,
    #           y_segments=segments,
    #           size=size / 2,   # size en create_grid es el "radio" (mitad del lado)
    #           calc_uvs=False,  # las UVs las asignaremos nosotros en apply_planar_uv
    #       )
    pass


def apply_height_function(
    bm: bmesh.types.BMesh,
    frequency: float,
    amplitude: float,
) -> None:
    """
    Desplaza cada vértice en Z según una función senoidal.

    z = sin(x * frequency) * cos(y * frequency) * amplitude
    Llama bm.normal_update() al finalizar.
    """
    # TODO: Iterar bm.verts
    # TODO: Para cada vert: vert.co.z = math.sin(vert.co.x * frequency)
    #                                   * math.cos(vert.co.y * frequency)
    #                                   * amplitude
    # TODO: Llamar bm.normal_update() al terminar el bucle
    pass


def apply_planar_uv(
    bm: bmesh.types.BMesh,
    size: float,
) -> None:
    """
    Asigna UVs planares (proyección XY) en el rango 0-1.

    u = vert.co.x / size + 0.5
    v = vert.co.y / size + 0.5
    """
    # TODO: uv_layer = bm.loops.layers.uv.verify()
    # TODO: Para cada face en bm.faces:
    #           Para cada loop en face.loops:
    #               u = loop.vert.co.x / size + 0.5
    #               v = loop.vert.co.y / size + 0.5
    #               loop[uv_layer].uv = (u, v)
    pass


def print_terrain_report(
    bm: bmesh.types.BMesh,
    obj_name: str,
    segments: int,
    size: float,
) -> None:
    """Imprime estadísticas de la malla del terreno."""
    n_verts = len(bm.verts)
    n_faces = len(bm.faces)

    # TODO: z_vals = [v.co.z for v in bm.verts]
    # TODO: z_min = min(z_vals); z_max = max(z_vals)
    # TODO: manifold = all(e.is_manifold for e in bm.edges)
    # TODO: has_uv = len(bm.loops.layers.uv) > 0
    # TODO: uv_name = bm.loops.layers.uv[0].name if has_uv else "—"

    # TODO: Imprimir el reporte con f-strings:
    # === TERRAIN PATCH: {obj_name} ===
    #   Segmentos: {segments}×{segments} | Tamaño: {size}m
    #   Vértices:  {n_verts}  ((segments+1)²)
    #   Caras:     {n_faces}  (segments²)
    #   Z mínimo: {z_min:.3f} | Z máximo: {z_max:.3f}
    #   Manifold:  {manifold}
    #   UV layer:  {has_uv} ({uv_name})
    pass


def build_terrain(
    name: str,
    segments: int = 20,
    size: float = 10.0,
    frequency: float = 1.0,
    amplitude: float = 1.5,
) -> bpy.types.Object:
    """
    Construye el terreno completo y lo añade a la escena.

    Ciclo de vida BMesh completo (Flujo C):
      bmesh.new() → crear grid → deformar → UV → to_mesh → free()
    """
    bm = bmesh.new()
    obj = None

    try:
        # TODO: Llamar create_terrain_grid(bm, segments, size)
        # TODO: Llamar apply_height_function(bm, frequency, amplitude)
        # TODO: Llamar apply_planar_uv(bm, size)
        # TODO: Llamar print_terrain_report(bm, name, segments, size)

        # TODO: Crear la malla y el objeto:
        #   mesh = bpy.data.meshes.new(name + "_mesh")
        #   bm.to_mesh(mesh)
        #   mesh.update()
        #   obj = bpy.data.objects.new(name, mesh)
        #   bpy.context.scene.collection.objects.link(obj)

        pass

    finally:
        # bm.free() siempre, incluso si hay excepción
        # TODO: bm.free()
        pass

    return obj


# ── Punto de entrada ──────────────────────────────────────────
terrain = build_terrain(
    name="Terrain_01",
    segments=20,
    size=10.0,
    frequency=1.0,
    amplitude=1.5,
)

if terrain:
    print(f"\nObjeto creado: '{terrain.name}'")
