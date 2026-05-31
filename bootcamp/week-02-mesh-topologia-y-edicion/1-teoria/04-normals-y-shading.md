# Normals y Shading

## Objetivos

- Entender qué es un normal de cara y de vértice
- Aplicar Smooth Shading y Flat Shading correctamente
- Diagnosticar y corregir normals invertidos

---

## ¿Qué es un Normal?

Un **normal** es un vector perpendicular a una superficie que indica su "dirección de frente".
En 3D hay dos tipos:

### Normal de Cara (Face Normal)

Cada cara tiene un normal que apunta perpendicularmente a ella.
Determina de qué lado de la cara entra la luz.

**Normal apuntando hacia afuera** → cara visible, iluminada correctamente.
**Normal apuntando hacia adentro** → cara renderiza al revés (aparece oscura o invisible).

![Normals y shading: smooth vs flat](../0-assets/03-normals-shading.svg)

### Normal de Vértice (Vertex Normal)

Cada vértice tiene un normal interpolado entre los normals de las caras que lo rodean.
Los normals de vértice son los que usa el motor de render para calcular el shading suave.

---

## Flat Shading vs Smooth Shading

### Flat Shading

Cada cara usa su propio normal de cara para el shading.
Resultado: **ángulos duros entre caras** — el objeto parece facetado.

Cuándo usarlo:
- Objetos con bordes duros por diseño (edificios, muebles, mecánica)
- Game assets donde los tris son visibles

### Smooth Shading

Blender interpola los normals entre caras adyacentes.
Resultado: **superficie visualmente suave** aunque la geometría sea facetada.

Cuándo usarlo:
- Orgánicos (personas, animales, plantas)
- Objetos con curvas (coches, aviones, botellas)

**Cómo aplicar:**
En Object Mode, `Click derecho > Shade Smooth` o `Shade Flat`.

Desde bpy:
```python
bpy.ops.object.shade_smooth()
bpy.ops.object.shade_flat()
```

---

## Auto Smooth

El problema de Smooth Shading aplicado a toda la malla: los bordes duros que
deberían verse definidos se ven redondeados.

La solución es **Auto Smooth** (o el modificador **Smooth by Angle** en Blender 4+):
Define un ángulo límite. Aristas con ángulo menor = smooth. Aristas con ángulo mayor = flat.

**En Blender 4.1+ / Blender 5:**
El modificador **Smooth by Angle** (en el modifier stack) reemplaza al antiguo Auto Smooth.
Agrega el modificador al objeto y ajusta el ángulo.

```python
# Añadir Smooth by Angle desde Python
mod = obj.modifiers.new(name="Smooth by Angle", type='SMOOTH_BY_ANGLE')
mod.angle = 0.523599  # 30 grados en radianes
```

---

## Normals Invertidos: Diagnóstico y Corrección

### Cómo detectarlos

**Face Orientation overlay:**
`Viewport Overlays > Face Orientation` (o el botón en el panel de overlays).
- Azul = normal hacia afuera ✓
- Rojo = normal hacia adentro ✗

### Cómo corregirlos

**Desde Edit Mode:**
1. Selecciona las caras problemáticas (o `A` para todas)
2. `Mesh > Normals > Recalculate Outside` → `Shift + N`
   → Blender recalcula todos los normals para que apunten hacia afuera.
3. Si solo quieres invertir la selección: `Alt + N > Flip`

Desde bpy:
```python
# Recalcular normals desde Python (requiere estar en Edit Mode)
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.mesh.normals_make_consistent(inside=False)
bpy.ops.object.mode_set(mode='OBJECT')
```

---

## Custom Split Normals

Blender permite definir normals personalizados por vértice para obtener efectos
de shading que no serían posibles con la geometría real.

Esto lo usarás en game assets — un mesh plano que simula tener volumen.
No es necesario para esta semana, pero es útil conocerlo.

---

## Checklist de Verificación

- [ ] Sé aplicar Smooth y Flat Shading desde el menú contextual
- [ ] Puedo activar Face Orientation overlay para detectar normals invertidos
- [ ] Sé recalcular normals con `Shift + N` en Edit Mode
- [ ] Entiendo la diferencia entre normal de cara y normal de vértice
- [ ] Sé cuándo usar Flat vs Smooth shading
