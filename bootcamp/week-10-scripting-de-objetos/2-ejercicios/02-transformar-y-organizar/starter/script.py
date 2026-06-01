import bpy
import math

# ============================================================
# EJERCICIO 02: Transformar y organizar objetos
# Ejecutar con Alt+P desde el Script Editor de Blender.
# ============================================================

N = 5       # número de objetos a crear
SEP = 3.0   # separación entre objetos en X


# ============================================================
# PASO 1: Crear una serie de objetos en posiciones calculadas
# ============================================================
#
# Creamos N cubos con posición X calculada como i * SEP.
# Todos empiezan con la misma geometría pero distintas posiciones.
#
# Descomenta las siguientes líneas:
# print("\n=== OBJETOS CREADOS ===")
#
# scene = bpy.context.scene
# objetos: list[bpy.types.Object] = []
#
# for i in range(N):
#     # Crear malla y objeto
#     mesh = bpy.data.meshes.new(f"Transform_{i:02d}_mesh")
#     obj  = bpy.data.objects.new(f"Transform_{i:02d}", mesh)
#     scene.collection.objects.link(obj)
#
#     # Geometría: cubo unitario (centro en el origen local)
#     verts = [
#         (-0.5,-0.5,-0.5),(0.5,-0.5,-0.5),(0.5,0.5,-0.5),(-0.5,0.5,-0.5),
#         (-0.5,-0.5, 0.5),(0.5,-0.5, 0.5),(0.5,0.5, 0.5),(-0.5,0.5, 0.5),
#     ]
#     faces = [
#         (0,1,2,3),(4,7,6,5),(0,4,5,1),(2,6,7,3),(1,5,6,2),(3,7,4,0),
#     ]
#     mesh.from_pydata(verts, [], faces)
#     mesh.update()
#
#     # Posición inicial en X
#     obj.location.x = i * SEP
#     objetos.append(obj)
#     print(f"  {obj.name} en ({obj.location.x:.1f}, {obj.location.y:.1f}, {obj.location.z:.1f})")


# ============================================================
# PASO 2: Aplicar rotaciones progresivas en Z
# ============================================================
#
# Cada objeto rota 15° más que el anterior en el eje Z.
# math.radians() convierte grados a radianes (Blender usa radianes).
# 0°, 15°, 30°, 45°, 60° para los 5 objetos.
#
# Descomenta las siguientes líneas:
# for i, obj in enumerate(objetos):
#     angulo_grados = i * 15.0
#     obj.rotation_euler.z = math.radians(angulo_grados)


# ============================================================
# PASO 3: Escalar objetos progresivamente
# ============================================================
#
# Cada objeto es 20% más grande que el anterior.
# obj.scale acepta una tupla (x, y, z) o valores individuales.
#
# Descomenta las siguientes líneas:
# for i, obj in enumerate(objetos):
#     factor = 1.0 + i * 0.2     # 1.0, 1.2, 1.4, 1.6, 1.8
#     obj.scale = (factor, factor, factor)


# ============================================================
# PASO 4: Establecer relación padre-hijo
# ============================================================
#
# El primer objeto se convierte en padre del resto.
# matrix_parent_inverse preserva la posición visual de los hijos
# (equivalente a "Keep Transform" en la UI).
#
# Descomenta las siguientes líneas:
# if len(objetos) >= 2:
#     padre = objetos[0]
#     for hijo in objetos[1:]:
#         hijo.parent = padre
#         hijo.parent_type = 'OBJECT'
#         # Preservar la posición mundial al hacer parenting
#         hijo.matrix_parent_inverse = padre.matrix_world.inverted()
#     print(f"\n  Padre: {padre.name}")
#     print(f"  Hijos: {[o.name for o in objetos[1:]]}")


# ============================================================
# PASO 5: Verificar todas las transformaciones por script
# ============================================================
#
# Leemos location, rotation_euler y scale de cada objeto
# y los imprimimos de forma alineada.
# math.degrees() convierte radianes de vuelta a grados para leer mejor.
#
# Descomenta las siguientes líneas:
# print("\n=== VERIFICACIÓN FINAL ===")
# for obj in objetos:
#     loc   = obj.location
#     rot_z = math.degrees(obj.rotation_euler.z)
#     sc    = obj.scale.x   # asumimos escala uniforme
#     print(f"  {obj.name} | "
#           f"loc:({loc.x:.1f},{loc.y:.1f},{loc.z:.1f}) | "
#           f"rot_z:{rot_z:5.1f}° | "
#           f"scale:({sc:.1f},{sc:.1f},{sc:.1f})")
