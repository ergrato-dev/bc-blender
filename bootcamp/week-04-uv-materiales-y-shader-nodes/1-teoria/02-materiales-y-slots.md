# Materiales y Slots de Material

## Objetivos

- Crear y asignar materiales a objetos
- Gestionar múltiples materiales en un mismo objeto con slots
- Asignar materiales a caras específicas del mesh

---

## ¿Qué es un Material en Blender?

Un material define **cómo interactúa la superficie de un objeto con la luz**.
Engloba color, brillo, transparencia, emisión, textura y cualquier otro aspecto
visual de la superficie.

En Blender, un material es un **node tree** (árbol de nodos) por defecto.
Cada nodo es una operación que transforma o combina señales de luz.

---

## Crear un Material

1. Selecciona el objeto
2. En **Material Properties** (icono de esfera) → `+` (New)
3. Blender crea un material con el Principled BSDF por defecto

Desde bpy:
```python
import bpy

obj = bpy.context.active_object

# Crear material
mat = bpy.data.materials.new(name="BC_Material")
mat.use_nodes = True  # activa el node tree

# Asignar al objeto
obj.data.materials.append(mat)

# Acceder al nodo Principled BSDF
bsdf = mat.node_tree.nodes.get("Principled BSDF")
bsdf.inputs['Base Color'].default_value = (0.8, 0.2, 0.1, 1.0)  # rojo
```

---

## Material Slots

Un objeto puede tener **múltiples slots de material**, cada uno con un material
diferente asignado a caras específicas.

### Añadir slots

En Material Properties:
- `+` al lado de la lista → añade un slot vacío
- Selecciona el slot y elige un material existente o crea uno nuevo

### Asignar caras a un slot

1. Edit Mode, Face Select (`3`)
2. Selecciona las caras que quieres asignar
3. En Material Properties → selecciona el slot → **Assign**

Para seleccionar todas las caras de un slot:
Material Properties → selecciona el slot → **Select**

Desde bpy:
```python
# Añadir segundo material
mat2 = bpy.data.materials.new(name="BC_Pips")
mat2.use_nodes = True
obj.data.materials.append(mat2)

# Asignar material_index a polígonos específicos
# (índice 0 = primer slot, 1 = segundo slot, etc.)
for poly in obj.data.polygons:
    if poly.index in [2, 5, 10]:   # caras específicas
        poly.material_index = 1    # segundo slot (BC_Pips)
```

---

## Material Sharing (reutilización)

Un material puede compartirse entre múltiples objetos.
Los cambios al material afectan a todos los objetos que lo usan.

```python
# Ver cuántos objetos usan este material
mat = bpy.data.materials["BC_Material"]
print(f"Usuarios: {mat.users}")

# Asignar el mismo material a otro objeto
otro_obj = bpy.data.objects["OtroObjeto"]
otro_obj.data.materials.append(mat)  # mismo material, mismo bloque de datos
```

### Linked vs Local

Si un material viene de un archivo externo (Linked Library), es de solo lectura.
Para editarlo: `Material > Make Local`.

---

## Material Override (Override para renders)

En el View Layer Properties, puedes asignar un material de override que reemplaza
todos los materiales en el render. Útil para renders de silueta, normal pass, etc.

---

## Checklist de Verificación

- [ ] Sé crear un material y asignarlo a un objeto
- [ ] Puedo gestionar múltiples slots de material en un objeto
- [ ] Sé asignar caras específicas a un material slot en Edit Mode
- [ ] Entiendo la diferencia entre material compartido y copia local
- [ ] Puedo crear y asignar materiales desde bpy con `mat.use_nodes = True`
