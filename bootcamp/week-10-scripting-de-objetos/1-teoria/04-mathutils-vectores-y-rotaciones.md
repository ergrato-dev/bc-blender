# mathutils — Vectores, Rotaciones y Matrices

## Objetivos

- Usar `mathutils.Vector` para representar posiciones y direcciones
- Aplicar rotaciones con `mathutils.Euler` y `mathutils.Quaternion`
- Operar con vectores (suma, escalar, magnitud, normalización)
- Leer `obj.matrix_world` para obtener la transformación global de un objeto

---

## El Módulo mathutils

`mathutils` es el módulo de matemáticas 3D de Blender. Está disponible dentro
de Blender (no requiere instalación externa). Sus clases principales son:

```python
import mathutils

# Los cuatro tipos principales
mathutils.Vector      # vector 2D, 3D o 4D
mathutils.Euler       # rotación en ángulos de Euler (radianes)
mathutils.Quaternion  # rotación como cuaternión
mathutils.Matrix      # matriz 3×3 o 4×4
```

---

## Vector

```python
import mathutils

# Crear vectores
v1 = mathutils.Vector((1.0, 0.0, 0.0))   # vector unitario en X
v2 = mathutils.Vector((0.0, 1.0, 0.0))   # vector unitario en Y
v3 = mathutils.Vector((2.5, 3.0, 1.5))   # vector arbitrario

# Propiedades
print(v3.x, v3.y, v3.z)    # 2.5  3.0  1.5
print(v3.length)            # magnitud: sqrt(2.5²+3²+1.5²)
print(v3.normalized())      # vector unitario en la misma dirección

# Aritmética
suma   = v1 + v2            # Vector((1.0, 1.0, 0.0))
escala = v1 * 3.0           # Vector((3.0, 0.0, 0.0))
diff   = v3 - v1            # Vector((1.5, 3.0, 1.5))

# Producto escalar (dot product)
dot = v1.dot(v2)            # 0.0 (perpendiculares)

# Producto vectorial (cross product) — vector perpendicular a ambos
cross = v1.cross(v2)        # Vector((0.0, 0.0, 1.0)) = Z

# Lerp (interpolación lineal entre dos vectores)
mid = v1.lerp(v2, 0.5)     # Vector((0.5, 0.5, 0.0)) — punto medio

# Distancia entre dos puntos
dist = (v3 - v1).length     # distancia euclidiana

# Copiar (importante: los vectores son mutables)
v_copia = v3.copy()
```

### Asignar a propiedades de Blender

Las propiedades de tipo vector de Blender aceptan tanto `mathutils.Vector`
como tuplas Python:

```python
import bpy, mathutils

obj = bpy.context.active_object

# Ambas formas son válidas
obj.location = mathutils.Vector((1.0, 2.0, 3.0))
obj.location = (1.0, 2.0, 3.0)   # Blender convierte automáticamente

# Para leer y operar
loc = obj.location.copy()    # copia para no modificar el original
loc.z += 1.0
obj.location = loc
```

---

## Euler — Rotaciones en Grados de Euler

```python
import mathutils, math

# Crear una rotación Euler (siempre en RADIANES)
rot = mathutils.Euler((
    math.radians(30),   # X: 30°
    math.radians(0),    # Y: 0°
    math.radians(45),   # Z: 45°
), 'XYZ')              # orden de aplicación

# Asignar a un objeto
import bpy
obj = bpy.context.active_object
obj.rotation_euler = rot

# Modificar un eje individual
obj.rotation_euler.z = math.radians(90)

# Convertir de Euler a Quaternion
q = rot.to_quaternion()

# Equivalencia con math module
# math.radians(x) == x * math.pi / 180
# math.degrees(x) == x * 180 / math.pi
```

---

## Quaternion — Rotaciones Estables

```python
import mathutils, math

# Quaternion identidad (sin rotación)
q_identity = mathutils.Quaternion((1.0, 0.0, 0.0, 0.0))

# Rotación de 45° alrededor del eje Z
# from_axis_angle(axis, angle_radians)
q_z45 = mathutils.Quaternion((0.0, 0.0, 1.0), math.radians(45))

# Aplicar a un objeto
import bpy
obj = bpy.context.active_object
obj.rotation_mode = 'QUATERNION'
obj.rotation_quaternion = q_z45

# Componer rotaciones (q1 luego q2)
q_combined = q_z45 @ q_z45   # 90° en Z (dos veces 45°)

# Convertir de Quaternion a Euler (para volver a rotation_euler)
euler = q_z45.to_euler('XYZ')
```

---

## matrix_world — La Transformación Global

`obj.matrix_world` es la matriz 4×4 que describe la posición, rotación y escala
del objeto en el espacio del mundo (global), incluyendo la influencia del padre.

```python
import bpy, mathutils

obj = bpy.context.active_object

# Leer la matriz mundo
mw = obj.matrix_world
print(type(mw))                 # <class 'mathutils.Matrix'>

# Extraer componentes
location, rotation, scale = mw.decompose()
print(f"Posición global: {list(location)}")
print(f"Rotación global: {rotation}")  # Quaternion
print(f"Escala global:   {list(scale)}")

# Convertir un punto local a espacio mundial
local_point = mathutils.Vector((1.0, 0.0, 0.0))
world_point = mw @ local_point
print(f"Punto en espacio mundo: {world_point}")

# Convertir un punto mundial a espacio local (inversa)
inverse_mw = mw.inverted()
local_back  = inverse_mw @ world_point
```

---

## Tabla de Referencia Rápida

| Operación | Código |
|-----------|--------|
| Vector en X | `Vector((1, 0, 0))` |
| Distancia entre A y B | `(B - A).length` |
| Normalizar | `v.normalized()` |
| Rotar 45° en Z (Euler) | `Euler((0, 0, math.radians(45)), 'XYZ')` |
| Rotar alrededor de un eje | `Quaternion(axis, angle_rad)` |
| Pos global de un objeto | `obj.matrix_world.translation` |
| Convertir Euler → Quat | `euler.to_quaternion()` |
| Convertir Quat → Euler | `quat.to_euler('XYZ')` |

---

## Checklist de Verificación

- [ ] Puedo crear un `mathutils.Vector` y operar con suma, escalar y normalización
- [ ] Sé crear un `mathutils.Euler` con valores en radianes usando `math.radians()`
- [ ] Entiendo que `obj.location = (x, y, z)` y `obj.location = Vector((x,y,z))` son equivalentes
- [ ] Puedo leer `obj.matrix_world` y extraer posición, rotación y escala globales
- [ ] Conozco la diferencia entre `rotation_euler` y `rotation_quaternion` y cuándo usar cada uno
