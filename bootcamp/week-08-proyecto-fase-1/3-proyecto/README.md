# Proyecto — Semana 08: El Relicario

> **Fase 1** — Proyecto Integrador · Pipeline completo de artista
> Tiempo estimado: **4.5 horas**

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## Descripción

Un santuario de piedra en ruinas. El asset principal es un fragmento de lápida
esculpido, montado sobre un pedestal de piedra, flanqueado por dos rocas menores.
La escena integra todo el pipeline de Fase 1: modelado, modificadores, sculpt,
retopología, baking, materiales PBR y render final.

A diferencia de los ejercicios anteriores, aquí no hay instrucciones paso a paso
para cada objeto — solo las especificaciones del resultado final. El orden es
orientativo; el criterio de avanzar es que cada fase esté bien ejecutada.

---

## Escena: El Relicario

```
Vista frontal:

    [  fragmento  ]   ← hero asset: sculpt + retopo + bake
    [   plinth   ]    ← modelado con modifiers
  ●             ●     ← rocas secundarias
══════════════════    ← ground plane
```

Proporciones:
- Ground: 4m × 4m
- Plinth: 0.5m × 0.5m × 0.6m alto
- Fragment: ~0.4m × 0.05m × 0.3m (lápida pequeña inclinada sobre el plinth)
- Rocas secundarias: ~0.2m de diámetro, separadas ~0.8m a cada lado

---

## Fase 1: Configuración de Escena (10 min)

1. Nuevo archivo → `Ctrl+N > General`
2. Guarda inmediatamente como `relicario.blend`
3. Configura las unidades: `Properties > Scene > Units > Metric, Unit Scale: 1.0`
4. Configura el output: `Properties > Output > Resolution: 1920×1080, FPS: 24`
5. Render engine: `Properties > Render > EEVEE`
6. Activa en EEVEE:
   - `Ambient Occlusion` ✅
   - `Screen Space Reflections` ✅

---

## Fase 2: Ground y Entorno (20 min)

### Ground plane

1. Elimina el cubo default
2. `Shift+A > Mesh > Plane` → escala `S 2` → aplica `Ctrl+A > Scale`
   Nombre: `ground`
3. Añade **Subdivision Surface** modifier: Level 2 (para que el material tenga detalle)
4. Material `mat_ground`:
   - Principled BSDF: Base Color `#3A3530`, Roughness `0.90`, Metallic `0.0`
   - Añade variación: `Noise Texture` (Scale: 4.0, Detail: 8.0) → `ColorRamp`
     (Pos 0 → `#2A2520`, Pos 1 → `#4A4540`) → `Principled BSDF: Base Color`

### Sky Texture (entorno)

1. `Properties > World > Surface > Background`
2. Cambia el nodo a **Sky Texture**:
   - Sun Size: `0.05`
   - Turbidity: `4.0`
   - Ground Albedo: `0.3`
3. En el nodo Background: `Strength: 0.8`

---

## Fase 3: Plinth — Pedestal (30 min)

### Modelado

1. `Shift+A > Mesh > Cube` → Nombre: `relicario_plinth`
2. Escala: `S X 0.5` · `S Y 0.5` · `S Z 0.6` → `Ctrl+A > All Transforms`
3. Posición: `G Z 0.3` (base en el suelo)
4. En **Edit Mode**: añade chamfer en las aristas superiores:
   - `Ctrl+B` en las 4 aristas superiores → offset `0.02` → 2 segments
5. Añade **Bevel modifier**: Amount `0.015m`, Segments `2`, Limit Method: Angle
6. Añade **Subdivision Surface modifier**: Viewport `1`, Render `2`

### Material

Material `mat_stone`:
- Principled BSDF: Base Color `#5A5040`, Roughness `0.85`, Metallic `0.0`
- `Noise Texture` (Scale: 6.0) → `ColorRamp` (Pos 0 → `#454038`, Pos 1 → `#6A6050`) → Base Color

---

## Fase 4: Hero Asset — El Fragmento (120 min)

Esta es la fase central. Ejecuta el pipeline completo de la semana 07.

### 4a. Sculpt del fragmento highpoly (35 min)

1. `Shift+A > Mesh > UV Sphere` → Segments: 8, Rings: 6
2. En **Edit Mode**: selecciona todos → `S X 0.2` · `S Z 0.15` (aplana hacia lápida)
   - Aplica escala: `Ctrl+A > All Transforms`
3. Nombre: `fragment_highpoly`
4. Añade **Multiresolution modifier** → **Subdivide** × 4
5. Entra en **Sculpt Mode**, nivel 3

Sculpt strategy:
- **Flatten** (radio grande): aplana las dos caras principales para crear la forma de lápida
- **Grab** (radio mediano): crea irregularidades en los bordes — ningún borde debe ser recto
- **Crease** (radio pequeño, Strength 0.8): 2–3 grietas diagonales
- **Draw Sharp** (radio mínimo): fracturaciones finas en los bordes
- Sube a nivel 4: **Clay Strips** (radio muy pequeño, Strength 0.15) para rugosidad superficial
- **Smooth** final: solo en zonas planas, no en las grietas

Criterio de salida: la lápida tiene silueta fragmentada, grietas profundas visibles, y textura superficial rugosa.

### 4b. Retopo del fragmento (30 min)

1. Objeto vacío: `Shift+A > Mesh > Plane` → Edit Mode → `A X Faces`
2. Nombre: `fragment_lowpoly`
3. Activa snap: `Face Project` + `Project Individual Elements`
4. Construye la retopo: objetivo **300–450 quads**
   - Sigue la silueta fragmentada, no intentes capturar las grietas finas
   - Las grietas y detalle las aporta el Normal Map
5. Verifica: sin n-gons, normales hacia afuera, adherida al sculpt

```python
import bpy, bmesh
obj = bpy.data.objects.get("fragment_lowpoly")
bm = bmesh.new(); bm.from_mesh(obj.data)
ngons = sum(1 for f in bm.faces if len(f.verts) > 4)
print(f"Caras: {len(bm.faces)} | N-gons: {ngons} {'✅' if ngons==0 else '❌'}")
bm.free()
```

### 4c. UV Unwrap (10 min)

1. Selecciona `fragment_lowpoly` → Edit Mode
2. Marca seams en los bordes menos visibles (lateral y base)
3. `A` → `U > Unwrap`
4. UV Editor: `UV > Pack Islands (Margin: 0.01)`
5. Verifica: sin overlaps, islas en el cuadrado 0–1

### 4d. Bake Normal Map + AO (15 min)

En el **Shader Editor** de `fragment_lowpoly`:
1. Crea Image Texture node → New → `fragment_normal` → 2048×2048, Float, negro, **sin conectar**
2. Crea Image Texture node → New → `fragment_ao` → 1024×1024, Float, negro, **sin conectar**

Configuración de bake:
```
Properties > Render > Engine: Cycles
Properties > Render > Bake:
  Bake Type: Normal | Space: Tangent
  ✅ Selected to Active
  Extrusion: 0.06 | Max Ray Distance: 0.12
  Margin: 32 px
```

Ejecutar:
1. Selecciona `fragment_lowpoly` → `Shift+Click` `fragment_highpoly` (activo)
2. Nodo `fragment_normal` seleccionado → **Bake** → guarda como `fragment_normal.png`
3. Cambia a `Bake Type: Ambient Occlusion` → nodo `fragment_ao` seleccionado → **Bake** → guarda

### 4e. Material del fragmento (15 min)

Vuelve a EEVEE. Material `mat_fragment`:

```
[Image Texture: fragment_normal.png, Non-Color]
        ↓
  [Normal Map, Tangent, Strength: 1.2]
        ↓
[Principled BSDF: Normal]

[Image Texture: fragment_ao.png, Non-Color]
        ↓  (Multiply con Base Color)
  [MixRGB, Multiply, Factor: 0.8]
        ← Color1: #706050  (color base de la piedra)
        ↓
[Principled BSDF: Base Color]

Principled BSDF:
  Roughness: 0.87
  Metallic: 0.0
```

---

## Fase 5: Rocas Secundarias (15 min)

Dos rocas simples — no necesitan sculpt completo, solo forma básica:

1. `Shift+A > Mesh > UV Sphere` → Segments: 8, Rings: 6
2. Nombre: `rock_side_L`
3. Edit Mode: selecciona todo → `S X 0.9` · `S Z 0.6` → `Ctrl+A`
4. Selecciona vértices aleatorios → `G` pequeño movimiento (irregularidad manual)
5. Aplica mismo material que el plinth (`mat_stone`) o duplica con ligera variación de color
6. Duplica: `Shift+D` → Nombre: `rock_side_R` → posiciona al otro lado
7. Posiciones finales:
   - `rock_side_L`: `(-0.9, 0.1, 0.1)` (ligeramente fuera del centro)
   - `rock_side_R`: `(0.9, -0.1, 0.12)` (no perfectamente simétrica)

---

## Fase 6: Posicionamiento Final y Proporciones (10 min)

Coloca todos los objetos en la escena:

1. `relicario_plinth`: `(0, 0, 0.3)` — base en el suelo
2. `fragment_lowpoly`: `(0, -0.05, 0.85)` — sobre el plinth, ligera inclinación
   - `R Y -10` — inclina ligeramente el fragmento (no perfectamente vertical)
3. `rock_side_L` y `rock_side_R`: como se indicó arriba
4. `fragment_highpoly`: oculta con `H` (no se usa para el render, solo para el bake)

Verifica desde la vista frontal (`Numpad 1`) que las proporciones son correctas.

---

## Fase 7: Lighting Rig (20 min)

Configura las luces siguiendo la misma lógica del ejercicio 01:

```
light_key (Sun):
  Rotation: (-35°, 0°, 45°)
  Color: #FFF8E0 | Energy: 3.5 | Angle: 1.5°

light_fill (Area):
  Position: (3, 2.5, 4)
  Color: #D0E0FF | Energy: 25 | Size: 3m

World: Sky Texture ya configurado en Fase 2
```

> No añadas rim light en esta escena — la Sky Texture proporciona suficiente
> iluminación ambiental para separar los objetos del fondo.

---

## Fase 8: Cámara, Composición y Render (15 min)

### Cámara

1. `Shift+A > Camera` — Nombre: `camera`
2. Coloca la cámara a `(-2.5, -2.5, 1.8)` mirando hacia el origen
3. Focal length: `50mm` (más natural que el 35mm default)
4. Para navegar con la cámara: `Numpad 0` → activa viewport de cámara

Una composición válida: el fragmento y el plinth centrados, las rocas secundarias
visibles pero no cortadas por el encuadre.

### Render

1. `Properties > Render > Engine: EEVEE`
2. Verifica que Ambient Occlusion y Screen Space Reflections están activos
3. `F12` → render
4. Image Editor → `Image > Save As > relicario-render-final.png`

---

## Desafío Extra (opcional)

Añade profundidad de campo para dar aspecto cinematográfico:

```python
import bpy

cam = bpy.data.cameras["Camera"]
cam.dof.use_dof = True
cam.dof.focus_object = bpy.data.objects.get("relicario_plinth")
cam.dof.aperture_fstop = 4.0
```

---

## Entregables

```
relicario.blend             ← escena completa
fragment_normal.png         ← Normal Map (mínimo 1024×1024)
fragment_ao.png             ← AO Map
relicario-render-final.png  ← render EEVEE 1920×1080
proceso-sculpt.png          ← captura durante el sculpt
proceso-retopo.png          ← captura de la retopología con wireframe
proceso-material.png        ← captura del Shader Editor del fragmento
```

---

## Criterios de Éxito

| Criterio | Descripción |
|----------|-------------|
| Plinth con modifiers | Bevel + Subdivision visibles en el panel de modificadores |
| Fragment pipeline completo | Sculpt ≥3 niveles, retopo sin n-gons, UV sin overlaps, Normal Map sin artefactos |
| Materiales diferenciados | Ground, plinth y fragment son visualmente distintos en el render |
| Iluminación con dirección | Sombras visibles, no lighting flat |
| Render entregado | 1920×1080 EEVEE, sin objetos flotando, escena limpia |

---

## Navegación

| [← Ejercicios](../2-ejercicios/) | [README de la semana](../README.md) |
|----------------------------------|-------------------------------------|
