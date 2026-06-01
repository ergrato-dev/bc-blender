import bpy
import random


# ============================================================
# PROYECTO: City Generator
# Genera una cuadrícula de edificios procedurales.
# Usa API directa (from_pydata), sin bpy.ops.
# ============================================================


def create_building(
    name: str,
    location: tuple[float, float, float],
    width: float,
    depth: float,
    height: float,
    collection: bpy.types.Collection,
) -> bpy.types.Object:
    """
    Crea un edificio (caja) con la API directa y lo vincula a collection.

    Parámetros:
        name:       nombre del objeto (y base del nombre de la malla)
        location:   posición (x, y, z) del centro de la base del edificio
        width:      dimensión en X
        depth:      dimensión en Y
        height:     dimensión en Z (el edificio crece hacia +Z)
        collection: colección donde se vinculará el objeto
    """
    # TODO: Crear bpy.data.meshes.new(name + "_mesh")
    # TODO: Crear bpy.data.objects.new(name, mesh_data)
    # TODO: Vincular el objeto a collection con collection.objects.link(obj)
    # TODO: Establecer obj.location

    # TODO: Definir los 8 vértices de la caja usando width, depth, height
    #       Los vértices 0-3 forman la base (z=0), 4-7 la tapa (z=height)
    #       El centro de la base está en el origin (0,0,0 local)
    verts = []

    # TODO: Definir las 6 caras quad (winding order: normales hacia afuera)
    #       Base inferior, tapa superior, frente, atrás, derecha, izquierda
    faces = []

    # TODO: Llamar mesh.from_pydata(verts, [], faces)
    # TODO: Llamar mesh.update()

    # TODO: Retornar el objeto creado
    pass


def reset_collection(
    name: str,
    parent: bpy.types.Collection,
) -> bpy.types.Collection:
    """
    Elimina la colección 'name' y todo su contenido si existe,
    luego crea una nueva y la enlaza a parent.
    """
    old = bpy.data.collections.get(name)
    if old is not None:
        # TODO: Para cada sub-colección hija de old:
        #           Para cada objeto en child_col.objects:
        #               Guardar la malla si obj.type == 'MESH'
        #               bpy.data.objects.remove(obj, do_unlink=True)
        #               Si mesh.users == 0: bpy.data.meshes.remove(mesh)
        #           bpy.data.collections.remove(child_col)
        # TODO: Hacer lo mismo para los objetos directos de old (old.objects)
        # TODO: bpy.data.collections.remove(old)
        pass

    # TODO: Crear nueva colección: bpy.data.collections.new(name)
    # TODO: Enlazarla a parent: parent.children.link(new_col)
    # TODO: Retornar new_col
    pass


def create_city(
    rows: int = 4,
    cols: int = 4,
    spacing: float = 3.0,
    min_height: float = 1.0,
    max_height: float = 6.0,
    seed: int = 42,
) -> bpy.types.Collection:
    """
    Genera la cuadrícula de edificios y los organiza en colecciones.

    Estructura resultante:
        City/
          Row_01/
            Building_R01_C01
            Building_R01_C02
            ...
          Row_02/
            ...
    """
    random.seed(seed)
    scene = bpy.context.scene

    # TODO: Crear (o limpiar) la colección raíz "City" con reset_collection()
    # TODO: Enlazar city_col a scene.collection: scene.collection.children.link(city_col)

    # TODO: Bucle externo: for row in range(rows):
    #           TODO: Crear sub-colección "Row_{row+1:02d}" con bpy.data.collections.new()
    #           TODO: Enlazarla a city_col: city_col.children.link(row_col)
    #
    #           TODO: Bucle interno: for col in range(cols):
    #               TODO: x = col * spacing
    #               TODO: y = row * spacing
    #               TODO: height = random.uniform(min_height, max_height)
    #               TODO: name = f"Building_R{row+1:02d}_C{col+1:02d}"
    #               TODO: Llamar create_building(name, (x, y, 0), 2.0, 2.0, height, row_col)

    # TODO: Retornar city_col
    pass


# ── Punto de entrada ──────────────────────────────────────────
city = create_city(rows=4, cols=4, spacing=3.0, seed=42)

if city:
    print(f"\nCiudad regenerada: {city.name}")
    total = 0
    for row_col in city.children:
        nombres_alturas = []
        for obj in row_col.objects:
            # La altura del edificio es la dimensión Z de su bounding box
            h = obj.dimensions.z
            nombres_alturas.append(f"{obj.name}(h={h:.1f})")
            total += 1
        print(f"  {row_col.name}: {', '.join(nombres_alturas)}")
    print(f"\nTotal edificios: {total}")
