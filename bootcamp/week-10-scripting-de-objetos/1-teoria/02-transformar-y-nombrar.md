# Transformar y Nombrar Objetos

## Objetivos

- Leer y escribir location, rotation_euler y scale de un objeto
- Aplicar transformaciones con `bpy.ops.object.transform_apply()`
- Establecer relaciones padre-hijo entre objetos
- Nombrar objetos y mallas siguiendo convenciones, y entender el comportamiento de auto-renombrado de Blender

---

## Location, Rotation y Scale

Las tres transformaciones fundamentales de un objeto son propiedades directas
que se pueden leer y escribir sin pasar por `bpy.ops`:

```python
import bpy
import math

obj = bpy.context.active_object

# ── Location ──────────────────────────────────────────────────
obj.location = (1.0, 2.0, 0.5)       # asignar los tres ejes a la vez
obj.location.x = 3.0                  # asignar eje individual
obj.location.z += 1.0                 # operar sobre un eje

# ── Rotation (Euler, en radianes) ─────────────────────────────
obj.rotation_euler = (0.0, 0.0, math.pi / 4)  # 45° en Z
obj.rotation_euler.z = math.radians(90)        # 90° en Z (más legible)

# ── Scale ─────────────────────────────────────────────────────
obj.scale = (1.0, 1.0, 2.0)          # doble de alto
obj.scale.x = 0.5                     # mitad de ancho
```

> Las rotaciones de Blender son siempre en **radianes**. Usa `math.radians(grados)`
> para convertir. `math.radians(180) == math.pi`.

---

## Rotation Order — Euler vs Quaternion

Por defecto, los objetos usan **Euler XYZ** para la rotación:

```python
import bpy, math

obj = bpy.context.active_object

# Euler: orden de aplicación importa (XYZ por defecto)
print(obj.rotation_mode)          # 'XYZ' (default)
obj.rotation_euler = (
    math.radians(30),   # X
    math.radians(0),    # Y
    math.radians(45),   # Z
)

# Para cambiar el orden de Euler
obj.rotation_mode = 'ZYX'

# Quaternion: más estable en animación compleja, evita gimbal lock
obj.rotation_mode = 'QUATERNION'
obj.rotation_quaternion = (1.0, 0.0, 0.0, 0.0)  # identidad (sin rotación)
```

Para scripting de posicionamiento estático, Euler XYZ es suficiente.
Usa Quaternion cuando la interpolación de rotación importa.

---

## Aplicar Transformaciones

`bpy.ops.object.transform_apply()` "hornea" las transformaciones en la geometría,
reseteando location/rotation/scale a los valores neutros (0,0,0 / 0,0,0 / 1,1,1):

```python
import bpy

obj = bpy.context.active_object

# Aplicar solo la escala (muy común antes de sculpt o bake)
with bpy.context.temp_override(active_object=obj, selected_objects=[obj]):
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)

# Aplicar todo
with bpy.context.temp_override(active_object=obj, selected_objects=[obj]):
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
```

**Cuándo aplicar**: antes de exportar, antes de sculpt, antes de baking,
cuando un modificador se comporta de forma inesperada por escala no aplicada.

---

## Naming — Convenciones y Auto-renombrado

Blender impone nombres únicos dentro de cada tipo de ID block.
Si asignas un nombre que ya existe, Blender añade `.001`, `.002`, etc.:

```python
import bpy

obj_a = bpy.data.objects.new("Cube", None)
obj_b = bpy.data.objects.new("Cube", None)  # Blender lo renombra a "Cube.001"

print(obj_a.name)  # "Cube"
print(obj_b.name)  # "Cube.001"

# Para asegurarte de usar el nombre real después de la asignación:
obj_c = bpy.data.objects.new("Cube", None)
print(f"Nombre real: {obj_c.name}")  # puede ser "Cube.002"
```

### Convenciones recomendadas (CLAUDE.md)

```python
# Objetos: PascalCase o snake_case según el tipo
"Building_R01_C03"    # asset con coordenadas
"fragment_lowpoly"    # asset de fase 1
"light_key"           # luz principal

# Mallas: mismo nombre + sufijo _mesh
"Building_R01_C03_mesh"
"fragment_lowpoly_mesh"

# Colecciones: PascalCase o descriptivo
"City"
"Row_01"
"Characters"
```

> Siempre nombra el objeto **y** su malla de forma descriptiva.
> Dejar la malla con el nombre default `"Cube"` mientras el objeto se llama
> `"Building_01"` dificulta la depuración.

---

## Relaciones Padre-Hijo

Los objetos pueden tener relaciones padre-hijo independientemente de las colecciones:

```python
import bpy

parent = bpy.data.objects.get("Parent")
child  = bpy.data.objects.get("Child")

if parent and child:
    child.parent = parent
    child.parent_type = 'OBJECT'   # el tipo más común

    # Para mantener la posición visual al hacer parenting:
    # (equivalente a Ctrl+P > Keep Transform en la UI)
    child.matrix_parent_inverse = parent.matrix_world.inverted()
```

Al mover el padre, el hijo se mueve con él. La propiedad `child.location`
pasa a ser relativa al sistema de coordenadas del padre.

---

## Checklist de Verificación

- [ ] Puedo leer y escribir `obj.location`, `obj.rotation_euler` y `obj.scale` directamente
- [ ] Sé convertir grados a radianes con `math.radians()`
- [ ] Entiendo que Blender auto-renombra los objetos con `.001` si el nombre está tomado
- [ ] Puedo nombrar tanto el objeto como su malla de forma descriptiva y consistente
- [ ] Sé aplicar transformaciones con `bpy.ops.object.transform_apply()` usando `temp_override`
