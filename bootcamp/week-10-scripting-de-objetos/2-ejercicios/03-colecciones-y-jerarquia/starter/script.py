import bpy

# ============================================================
# EJERCICIO 03: Colecciones — crear, anidar y vincular
# Ejecutar con Alt+P desde el Script Editor de Blender.
# Empieza con una escena vacía.
# ============================================================


# ─── Función auxiliar (no comentada, lista para usar) ────────
def create_box_in(name: str, w: float, d: float, h: float,
                  location: tuple, col: bpy.types.Collection) -> bpy.types.Object:
    """Crea una caja y la vincula directamente a la colección dada."""
    mesh = bpy.data.meshes.new(name + "_mesh")
    obj  = bpy.data.objects.new(name, mesh)
    col.objects.link(obj)   # ← vincula a la colección específica, no a scene.collection
    obj.location = location
    verts = [
        (-w/2,-d/2,0),( w/2,-d/2,0),( w/2, d/2,0),(-w/2, d/2,0),
        (-w/2,-d/2,h),( w/2,-d/2,h),( w/2, d/2,h),(-w/2, d/2,h),
    ]
    faces = [(0,1,2,3),(4,7,6,5),(0,4,5,1),(2,6,7,3),(1,5,6,2),(3,7,4,0)]
    mesh.from_pydata(verts, [], faces)
    mesh.update()
    return obj


# ============================================================
# PASO 1: Crear colección raíz "Workshop" y enlazarla a la escena
# ============================================================
#
# bpy.data.collections.new() crea el ID block de la colección.
# Sin enlazarla con scene.collection.children.link(), NO aparece en el Outliner.
#
# Descomenta las siguientes líneas:
# scene = bpy.context.scene
# workshop = bpy.data.collections.new("Workshop")
# scene.collection.children.link(workshop)
# print("Colección 'Workshop' enlazada a scene.collection")


# ============================================================
# PASO 2: Crear sub-colecciones "Mesas" y "Sillas" dentro de Workshop
# ============================================================
#
# Las sub-colecciones se enlazan con parent_col.children.link(child_col),
# NO con scene.collection.children.link().
#
# Descomenta las siguientes líneas:
# mesas_col  = bpy.data.collections.new("Mesas")
# sillas_col = bpy.data.collections.new("Sillas")
# workshop.children.link(mesas_col)    # ← dentro de Workshop
# workshop.children.link(sillas_col)   # ← dentro de Workshop
# print("Sub-colecciones 'Mesas' y 'Sillas' creadas")


# ============================================================
# PASO 3: Crear objetos y vincularlos a sus sub-colecciones
# ============================================================
#
# Usamos create_box_in() que vincula el objeto directamente a la colección dada.
# Los objetos NO se añaden a scene.collection — solo viven en su sub-colección.
#
# Descomenta las siguientes líneas:
# # 3 mesas: cajas bajas y anchas
# for i in range(3):
#     create_box_in(
#         name=f"Mesa_{i+1:02d}",
#         w=2.0, d=1.2, h=0.8,
#         location=(i * 3.0, 0.0, 0.0),
#         col=mesas_col,
#     )
#
# # 3 sillas: cajas altas y estrechas
# for i in range(3):
#     create_box_in(
#         name=f"Silla_{i+1:02d}",
#         w=0.6, d=0.6, h=1.0,
#         location=(i * 3.0 + 1.5, 1.5, 0.0),
#         col=sillas_col,
#     )
#
# print("Mesas y sillas creadas en sus respectivas colecciones")


# ============================================================
# PASO 4: Imprimir la estructura como árbol
# ============================================================
#
# Iteramos workshop.children (sub-colecciones) y luego
# col.objects para ver los objetos de cada una.
#
# Descomenta las siguientes líneas:
# print("\n=== ESTRUCTURA DE COLECCIONES ===")
# print(f"  {workshop.name}/")
# total = 0
# for child_col in workshop.children:
#     print(f"    {child_col.name}/")
#     for obj in child_col.objects:
#         loc = obj.location
#         print(f"      {obj.name:12s}  (loc: {loc.x:.1f}, {loc.y:.1f}, {loc.z:.1f})")
#         total += 1
# print(f"\n  Total objetos en Workshop: {total}")


# ============================================================
# PASO 5: Controlar visibilidad de una colección completa
# ============================================================
#
# hide_viewport oculta la colección en el viewport.
# Para controlar la visibilidad por view layer (la "cajita" del Outliner)
# hay que acceder a view_layer.layer_collection.
#
# Descomenta las siguientes líneas:
# # Ocultar las sillas
# sillas_col.hide_viewport = True
# print("\n  Colección 'Sillas' ocultada en viewport")
# print("  (Verifica en el viewport que solo se ven las mesas)")
#
# # Para volver a mostrarlas:
# # sillas_col.hide_viewport = False
#
# # Verificar pertenencia de un objeto a una colección
# primer_objeto = list(workshop.children[0].objects)[0]
# colecciones = [c.name for c in primer_objeto.users_collection]
# print(f"\n  '{primer_objeto.name}' pertenece a: {colecciones}")
