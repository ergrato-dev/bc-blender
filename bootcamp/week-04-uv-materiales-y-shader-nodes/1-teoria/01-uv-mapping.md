# UV Mapping

## Objetivos

- Entender qué son las coordenadas UV y por qué son necesarias
- Marcar seams estratégicamente para un buen unwrap
- Aplicar los métodos de unwrap más usados en producción

---

## ¿Por qué necesitamos UV?

Una textura es una imagen 2D. Un mesh es un objeto 3D. Para aplicar
una textura a un mesh, Blender necesita saber **qué parte de la imagen
corresponde a qué parte del mesh**. Las coordenadas UV resuelven ese problema.

U es el eje horizontal de la textura (equivale a X).
V es el eje vertical (equivale a Y).
Cada vértice del mesh tiene asignadas coordenadas (U, V) que lo ubican
dentro del espacio de la textura.

![UV Mapping: de 3D a 2D](../0-assets/01-uv-mapping.svg)

---

## El UV Editor

En el workspace **UV Editing** (o añadiendo un UV Editor a cualquier área):
- El espacio blanco es el **UV space** (0 a 1 en U y V)
- Las "islas" de polígonos son la **proyección aplanada** del mesh
- La textura se coloca en este espacio y las islas la muestrean

Para ver el UV del objeto activo: entra en **Edit Mode** y abre el UV Editor.
Las islas se actualizan en tiempo real mientras editas la malla.

---

## Seams: Dónde Cortar la Malla

Un seam es una **marca en una arista** que define dónde "cortar" la malla
para poder aplanarla sin distorsión. Como las costuras de ropa: dónde cortar
el tejido para que quede plano.

### Estrategia para marcar seams

1. Imagina que el objeto es de papel y debes cortarlo para aplanarlo
2. Los seams deben ir por zonas poco visibles (costuras ocultas)
3. Seams bien colocados → islas compactas sin distorsión
4. Seams mal colocados → islas estrechas, distorsión, difícil de texturizar

**Cómo marcar seams:**
1. Edit Mode → Edge Select (`2`)
2. Selecciona las aristas donde quieres el corte
3. `Ctrl + E > Mark Seam` (se vuelven rojas)
4. Para limpiar: selecciona y `Ctrl + E > Clear Seam`

---

## Métodos de Unwrap

### Unwrap (Catmull-Clark)

El método más inteligente. Usa los seams marcados para calcular la proyección
mínima de distorsión.

```
Edit Mode → A (seleccionar todo) → U → Unwrap
```

Mejor resultado cuando los seams están bien colocados.

### Smart UV Project

Proyección automática sin necesidad de marcar seams. Blender calcula los cortes
por ángulo entre caras.

```
U → Smart UV Project
```

Parámetros:
- **Angle Limit**: ángulo mínimo entre caras para hacer un corte (45° es un buen inicio)
- **Island Margin**: separación entre islas en el UV space

Ideal para: objetos mecánicos complejos, cuando el tiempo importa más que la precisión.

### Project From View

Proyecta el UV directamente desde el ángulo de cámara actual.

```
U → Project From View
```

Ideal para: fondos, elementos que solo se ven desde un ángulo fijo.

### Cube / Cylinder / Sphere Projection

Proyecciones geométricas simples desde una forma base.

```
U → Cube Projection (para cajas)
U → Cylinder Projection (para cilindros)
U → Sphere Projection (para esferas)
```

---

## Pack Islands

Después del unwrap, las islas pueden ocupar el UV space de forma ineficiente.
**Pack Islands** las reorganiza para maximizar el uso del espacio:

```
UV Editor → U → Pack Islands
```

Parámetros:
- **Margin**: separación entre islas (evita que los bordes de texturas se mezclen)

---

## Overlapping UVs

Las islas **no deben solaparse** salvo cuando es intencional (para reutilizar
la misma textura en múltiples partes del mesh, como objetos simétricos).

El UV Editor muestra las islas solapadas en naranja. Activa:
`Overlay > Stretching` para ver distorsión (azul = sin distorsión, rojo = alta distorsión).

---

## bpy — UV Maps

```python
import bpy

obj = bpy.context.active_object
mesh = obj.data

# Listar UV maps del objeto
for uv_map in mesh.uv_layers:
    print(f"UV Map: {uv_map.name} | activo: {uv_map.active}")

# Crear nuevo UV map
mesh.uv_layers.new(name="UVMap")

# Acceder a coordenadas UV de cada loop
uv_layer = mesh.uv_layers.active
for poly in mesh.polygons:
    for loop_idx in poly.loop_indices:
        uv = uv_layer.data[loop_idx].uv
        print(f"  Loop {loop_idx}: U={uv.x:.3f}, V={uv.y:.3f}")

# Hacer unwrap desde Python
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.uv.unwrap(method='ANGLE_BASED', margin=0.001)
bpy.ops.object.mode_set(mode='OBJECT')
```

---

## Checklist de Verificación

- [ ] Entiendo por qué los meshes 3D necesitan coordenadas UV
- [ ] Sé marcar y limpiar seams con `Ctrl+E`
- [ ] Puedo hacer unwrap con al menos dos métodos distintos
- [ ] Sé usar Pack Islands para optimizar el UV space
- [ ] Entiendo qué son los overlapping UVs y cuándo son problemáticos
