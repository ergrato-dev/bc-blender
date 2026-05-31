# Operaciones Básicas de Mesh

## Objetivos

- Dominar las 5 operaciones fundamentales de modelado: Extrude, Inset, Loop Cut, Bevel, Merge
- Entender qué geometría genera cada operación
- Conocer los equivalentes en bpy para usarlos desde Python

---

## Extrude — `E`

Extrude **crea nueva geometría** extendiendo la selección actual.

| Selección | Resultado |
|-----------|-----------|
| Cara seleccionada | Nueva cara conectada por paredes laterales |
| Arista seleccionada | Nueva arista conectada por una cara |
| Vértice seleccionado | Nueva arista |

**Uso típico:** modelar formas complejas a partir de un primitivo simple.
Un cubo extruído repetidamente puede convertirse en un brazo, una pierna, un edificio.

Atajos útiles:
- `E` → Extrude libre (mueve en cualquier dirección)
- `E Z` → Extrude solo en Z
- `Alt + E` → menú de extrude (Extrude Faces Along Normals, Individual Faces, etc.)

Desde bpy:
```python
bpy.ops.mesh.extrude_region_move(
    TRANSFORM_OT_translate={"value": (0, 0, 1)}
)
```

---

## Inset — `I`

Inset **inserta una cara más pequeña dentro de otra**, creando un borde interior.
Es el paso previo a extrude cuando necesitas profundidad en una cara concreta.

- `I` → Inset interactivo (mueve el mouse para ajustar el grosor)
- `I I` → Inset Individual (aplica inset a cada cara seleccionada por separado)
- `B` durante el inset → activa Boundary (respeta los bordes del mesh)

**Uso típico:** crear botones, ventanas, paneles, cualquier detalle que se hunde o sobresale.

Desde bpy:
```python
bpy.ops.mesh.inset(thickness=0.1, depth=0.0)
```

---

## Loop Cut — `Ctrl + R`

Loop Cut **añade un corte cerrado (edge loop) a lo largo de la malla**.

1. `Ctrl + R` → el mouse resalta el loop propuesto (línea amarilla)
2. `Click izquierdo` → confirma el corte y entra en modo de slide
3. `Click izquierdo` de nuevo → confirma la posición / `Escape` → centrado

**Ajustar el número de cortes:**
Con `Ctrl + R` activo, usa el `scroll wheel` antes de hacer click para añadir múltiples cortes.

**Uso típico:** añadir resolución en zonas específicas del mesh sin afectar el resto.

Desde bpy:
```python
bpy.ops.mesh.loopcut_slide(
    MESH_OT_loopcut={"number_cuts": 1, "factor": 0.0}
)
```

---

## Bevel — `Ctrl + B`

Bevel **redondea bordes o vértices** creando geometría intermedia.

- `Ctrl + B` → Bevel de arista
- `Ctrl + Shift + B` → Bevel de vértice
- Mueve el mouse para ajustar el ancho
- `Scroll wheel` → aumenta/reduce el número de segmentos

**Segmentos:** más segmentos = borde más suave pero más geometría.

**Uso típico:** todo objeto real tiene bordes ligeramente redondeados.
Un bevel pequeño (2-3 segmentos, muy estrecho) hace que los objetos parezcan reales
en lugar de artificialmente afilados.

Desde bpy:
```python
bpy.ops.mesh.bevel(offset=0.05, segments=2)
```

---

## Merge — `M`

Merge **fusiona dos o más vértices en uno solo**.

| Opción | Descripción |
|--------|-------------|
| At First | Fusiona en el primer vértice seleccionado |
| At Last | Fusiona en el último seleccionado |
| At Center | Fusiona en el punto medio |
| At Cursor | Fusiona en la posición del cursor 3D |
| By Distance | Fusiona vértices que estén más cerca que un umbral |

`Alt + M` también abre el menú de merge en versiones antiguas. En Blender 4+ es `M`.

**Merge by Distance** (`M > By Distance` o el botón en el header de Edit Mode):
Fusiona todos los vértices duplicados que estén dentro de un radio.
Fundamental para limpiar geometría importada de CAD o assets externos.

Desde bpy:
```python
bpy.ops.mesh.merge(type='CENTER')
bpy.ops.mesh.remove_doubles(threshold=0.001)  # merge by distance
```

---

## Fill — `F`

Fill **rellena con una cara** la selección actual:

- Selecciona un borde abierto (edge loop sin cara) → `F` → crea una cara
- Selecciona dos vértices → `F` → crea una arista entre ellos
- Selecciona vértices formando un borde cerrado → `F` → crea una cara

**Grid Fill:**
Selecciona un borde cerrado con número par de vértices → `F2` o `Face > Grid Fill`
→ rellena con una cuadrícula de quads.

---

## Subdividir — `Click derecho > Subdivide`

Subdivide divide cada cara en 4 (o más) subcara, aumentando la resolución.

- `Número de cuts` — cuántas subdivisiones (1 cut = cada quad → 4 quads)
- `Smoothness` — si se suavizan las posiciones al subdividir

Diferente al **Subdivision Surface modifier** (que subdivide de forma no destructiva y en tiempo real).

---

## Tabla Resumen

| Operación | Atajo | Crea | Desde bpy |
|-----------|:-----:|------|-----------|
| Extrude | `E` | Nueva geometría extendida | `bpy.ops.mesh.extrude_region_move` |
| Inset | `I` | Cara interior con borde | `bpy.ops.mesh.inset` |
| Loop Cut | `Ctrl+R` | Edge loop transversal | `bpy.ops.mesh.loopcut_slide` |
| Bevel | `Ctrl+B` | Bordes redondeados | `bpy.ops.mesh.bevel` |
| Merge | `M` | Fusiona vértices | `bpy.ops.mesh.merge` |
| Fill | `F` | Cara desde borde abierto | `bpy.ops.mesh.fill` |

---

## Checklist de Verificación

- [ ] Puedo extrudir una cara en una dirección específica sin el gizmo
- [ ] Sé usar Inset para crear caras interiores
- [ ] Puedo añadir un edge loop con `Ctrl+R` y posicionarlo con slide
- [ ] Sé aplicar bevel con 2+ segmentos para bordes suavizados
- [ ] Entiendo cuándo usar Merge by Distance para limpiar geometría
