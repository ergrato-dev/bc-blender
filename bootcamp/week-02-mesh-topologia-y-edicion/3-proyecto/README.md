# Proyecto Semana 02: El Dado BC

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## Descripción

Modela un dado de 6 caras con topología limpia y los pips (puntos) correctamente
posicionados. Es el proyecto clásico de introducción al mesh modeling: geométricamente
simple, pero exige precisión en topología y operaciones de mesh.

**Tiempo estimado:** 1.5 horas

---

## Reglas del Dado

Un dado estándar tiene esta distribución de pips:

| Cara | Pips | Cara opuesta | Pips opuesta | Suma |
|:----:|:----:|:------------:|:------------:|:----:|
| Superior | 1 | Inferior | 6 | 7 |
| Frontal | 2 | Trasera | 5 | 7 |
| Derecha | 3 | Izquierda | 4 | 7 |

Las caras opuestas siempre suman 7.

---

## Instrucciones

### 1. El cuerpo del dado

1. Abre Blender, elimina el cubo default
2. `Shift + A > Mesh > Cube`
3. Aplica **Bevel** a todos los bordes para redondearlos:
   - Edit Mode (`Tab`), Edge Select (`2`), `A`
   - `Ctrl + B` → ancho ~0.08 → 2 segmentos
4. Aplica **Smooth Shading**: Object Mode → `Click derecho > Shade Smooth`
5. Opcionalmente añade el modificador **Smooth by Angle** para bordes definidos

### 2. Los pips (puntos)

Para cada pip en cada cara:
1. Face Select (`3`), selecciona la cara donde va el pip
2. `I 0.15` → Inset (tamaño del pip)
3. `E Z -0.05` → extrude hacia adentro (hundido)

Distribución de pips por cara:

| Cara | N° de pips | Posiciones |
|:----:|:----------:|-----------|
| Superior | 1 | Centro |
| Inferior | 6 | 2×3 cuadrícula |
| Frontal | 2 | Diagonal |
| Trasera | 5 | 4 esquinas + centro |
| Derecha | 3 | Diagonal principal |
| Izquierda | 4 | 4 esquinas |

> Para múltiples pips en una cara, usa **Loop Cuts** para dividir la cara en secciones
> y luego **Inset Individual** (`I I`) en las caras correspondientes.

### 3. Verificación de topología

Antes de entregar:
1. `Select > All by Trait > Non Manifold` → debe seleccionar 0 elementos
2. `Alt + A`, `Shift + N` → recalcular normals
3. Activar Face Orientation overlay → todo azul

### 4. Entrega

1. Guarda como `dado-bc.blend`
2. Screenshot en **Material Preview** con **Smooth Shading**
3. Screenshot en **Wireframe** mostrando la topología

---

## Snippet de Verificación (Python Console)

```python
import bpy

obj = bpy.context.active_object
mesh = obj.data

verts = len(mesh.vertices)
edges = len(mesh.edges)
faces = len(mesh.polygons)
ngons = sum(1 for p in mesh.polygons if len(p.vertices) > 4)

print(f"Vértices: {verts}")
print(f"Aristas:  {edges}")
print(f"Caras:    {faces}")
print(f"N-gons:   {ngons}  ← debe ser 0")

# Verificar que la cara opuesta de la 1 es la 6
# (esto requiere orientar el dado correctamente antes de ejecutar)
```

---

## Entregables

```
dado-bc.blend
dado-material-preview.png      ← smooth shading
dado-wireframe.png             ← topología visible
```
