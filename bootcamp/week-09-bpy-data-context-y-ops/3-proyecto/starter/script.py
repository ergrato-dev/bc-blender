import bpy


# ============================================================
# PROYECTO: Scene Inspector
# Genera un reporte completo de la escena Blender activa.
# ============================================================


def get_object_stats(scene: bpy.types.Scene) -> dict:
    """
    Clasifica los objetos de la escena por tipo y retorna sus estadísticas.

    Retorna un dict con claves 'MESH', 'LIGHT', 'CAMERA', 'OTHER'.
    - MESH:   lista de (nombre, n_vertices, n_materiales)
    - LIGHT:  lista de (nombre, tipo_luz, energía)
    - CAMERA: lista de (nombre, focal_length)
    - OTHER:  lista de nombres (strings)
    """
    stats: dict = {"MESH": [], "LIGHT": [], "CAMERA": [], "OTHER": []}

    for obj in scene.objects:
        # TODO: si obj.type == 'MESH':
        #           mesh = obj.data
        #           stats["MESH"].append((obj.name, len(mesh.vertices), len(mesh.materials)))

        # TODO: elif obj.type == 'LIGHT':
        #           light = obj.data
        #           stats["LIGHT"].append((obj.name, light.type, light.energy))

        # TODO: elif obj.type == 'CAMERA':
        #           cam = obj.data
        #           stats["CAMERA"].append((obj.name, cam.lens))

        # TODO: else:
        #           stats["OTHER"].append(obj.name)
        pass

    return stats


def check_missing_materials(scene: bpy.types.Scene) -> list[str]:
    """
    Retorna los nombres de los objetos MESH que no tienen ningún material.
    Un mesh 'sin material' es aquel con len(obj.data.materials) == 0.
    """
    missing: list[str] = []

    # TODO: iterar scene.objects
    # TODO: filtrar obj.type == 'MESH'
    # TODO: si len(obj.data.materials) == 0: missing.append(obj.name)

    return missing


def print_report(stats: dict, missing: list[str]) -> None:
    """Imprime el reporte formateado en la consola de Blender."""

    sep = "=" * 60
    print(f"\n{sep}")
    print("  SCENE INSPECTOR — bpy.data · bpy.context")
    print(sep)

    # Encabezado de escena
    escena = bpy.context.scene
    total = sum(len(v) for v in stats.values())
    # TODO: imprimir f"  Escena:  {escena.name}  |  Total objetos: {total}"

    # --- MESHES ---
    meshes = stats.get("MESH", [])
    # TODO: imprimir "\n  --- MESHES ({len(meshes)}) ---"
    # TODO: imprimir encabezado de columna: Nombre / Vértices / Materiales
    # TODO: para cada (nombre, n_verts, n_mats) en meshes:
    #           imprimir la fila con f-string alineado

    # --- LUCES ---
    luces = stats.get("LIGHT", [])
    # TODO: imprimir "\n  --- LUCES ({len(luces)}) ---"
    # TODO: para cada (nombre, tipo, energia) en luces:
    #           imprimir la fila

    # --- CÁMARAS ---
    camaras = stats.get("CAMERA", [])
    # TODO: imprimir "\n  --- CÁMARAS ({len(camaras)}) ---"
    # TODO: para cada (nombre, focal) en camaras:
    #           imprimir la fila

    # --- OTROS ---
    otros = stats.get("OTHER", [])
    if otros:
        # TODO: imprimir "\n  --- OTROS ({len(otros)}) ---"
        # TODO: para cada nombre en otros: imprimir el nombre
        pass

    # --- ADVERTENCIA MATERIALES ---
    if missing:
        # TODO: imprimir "\n  ⚠ ADVERTENCIA: {len(missing)} mesh(es) sin material:"
        # TODO: para cada nombre en missing: imprimir f"    - {nombre}"
        pass

    print(sep)


# ── Punto de entrada ──────────────────────────────────────────
scene = bpy.context.scene
stats = get_object_stats(scene)
missing = check_missing_materials(scene)
print_report(stats, missing)
