# Proyecto — Semana 07: La Piedra BC

> **Fase 1** — Pipeline completo high-to-low
> Tiempo estimado: **1.5 horas**

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## Descripción

Pipeline completo de un asset de roca estilizada para game engine. A diferencia
de los ejercicios (que abordan cada fase por separado), aquí las integras todas
en una sola sesión de trabajo: sculpt con intención artística, retopo dirigida,
UV preparada para bake, y material final en EEVEE.

El resultado es un asset game-ready que cualquier motor puede importar:
low-poly + normal map + AO aplicados.

---

## La Piedra BC

Una roca estilizada de estilo **fantasy/cartoon** — no fotorrealista. Características:

- 3–4 planos grandes separados por aristas definidas (como cristales facetados)
- 2 grietas profundas que cruzan la superficie
- Base plana para que descanse sobre el suelo
- Proporciones aproximadas: 1.0m × 0.8m × 0.7m

El estilo estilizado es intencionado: las aristas duras son más fáciles de
capturar en el bake que las superficies completamente orgánicas.

---

## Fase 1: Sculpt High-poly (30 min)

### Setup

1. Nuevo archivo → borra el cubo default
2. `Shift+A > Mesh > UV Sphere` → Segments: 12, Rings: 8
3. Escala a (1.0, 0.8, 0.7): `S X 1.0`, `S Y 0.8`, `S Z 0.7`
4. `Ctrl+A > All Transforms` — aplica transformaciones
5. `Properties > Modifier > Add > Multiresolution`
6. **Subdivide × 4** (nivel 4 = ~128K polígonos)
7. Nombre del objeto: `piedra_highpoly`
8. Entra en **Sculpt Mode**, nivel Sculpt: **3** para formas grandes

### Esculpir

**Nivel 3 — Formas principales (10 min):**
- **Grab** (radio grande): aplasta la base, empuja 3–4 protuberancias principales
- **Flatten** (radio mediano): crea los planos facetados del estilo fantasy

**Nivel 3 — Grietas y aristas (8 min):**
- **Crease** (radio pequeño, Strength 0.8): 2 grietas principales diagonales
- **Ctrl+Crease**: aristas en los bordes entre planos (crestas)
- Las grietas deben cruzar de un extremo al otro, no quedarse a medias

**Nivel 4 — Micro-detalle (5 min):**
- **Clay Strips** (radio muy pequeño, Strength 0.15): rugosidad superficial
- **Draw Sharp** (radio mínimo): grietas secundarias finas
- **Smooth** global suave al final: `Shift` pasadas largas para limpiar sin borrar el detalle

**Criterio de salida de la Fase 1**: la roca tiene silueta inequívoca,
los planos facetados son visibles, y las grietas tienen profundidad suficiente
para que el bake las capture.

---

## Fase 2: Retopo Low-poly (25 min)

### Nuevo objeto

1. `Shift+A > Mesh > Plane` → nombre: `piedra_lowpoly`
2. Edit Mode → `A` → `X > Faces` (objeto vacío)
3. Snap: **Face Project** + **Project Individual Elements** ✅

### Estrategia de loops

Para una roca estilizada con planos facetados, la retopo no necesita seguir
curvas orgánicas — sigue los **bordes de los planos**:

1. **Loop perimetral base**: 8–10 vértices alrededor del borde inferior
2. **Loop ecuatorial**: sigue el borde visible más prominente de la roca
3. **Loop superior**: 6–8 vértices alrededor de la protuberancia más alta
4. **Cierre superior y base**: rellenar con `F` y `Grid Fill`

Objetivo: **400–600 quads**. Menos no capturará bien la silueta; más es
innecesario para una roca estática.

### Verificar antes de continuar

Sin n-gons, sin vértices sueltos, malla adherida al sculpt en toda la superficie.

```python
import bpy, bmesh

obj = bpy.data.objects.get("piedra_lowpoly")
bm = bmesh.new()
bm.from_mesh(obj.data)
ngons = sum(1 for f in bm.faces if len(f.verts) > 4)
tris  = sum(1 for f in bm.faces if len(f.verts) == 3)
print(f"Quads: {len(bm.faces)-ngons-tris} | Tris: {tris} | N-gons: {ngons}")
bm.free()
```

---

## Fase 3: UV Unwrap (10 min)

Selecciona `piedra_lowpoly` → Edit Mode.

### Seams

Coloca seams en:
- El borde inferior de la roca (invisible en uso normal)
- Uno o dos cortes en la parte trasera para reducir estiramiento

`Ctrl+E > Mark Seam` en las aristas seleccionadas.

### Unwrap y Pack

1. `A` (seleccionar todo) → `U > Unwrap`
2. En el UV Editor: `UV > Pack Islands` (Margin: 0.01)
3. Verifica: todas las islas dentro del cuadrado 0–1, sin overlaps, distribución uniforme

> Las islas grandes (planos principales) deben ocupar más espacio UV que las pequeñas.
> Si hay islas muy pequeñas y aisladas, considera fusionar seams y re-unwrap.

---

## Fase 4: Bake (10 min)

### Preparar imagen destino

En el **Shader Editor** de `piedra_lowpoly`:
- `Shift+A > Texture > Image Texture` → New:
  - `piedra_normal` — 2048×2048, Float ✅, negro
- Segundo nodo: `piedra_ao` — 1024×1024, Float ✅, negro
- **No conectar** ninguno al shader

### Normal Map

1. Selecciona `piedra_lowpoly` → `Shift+Click` `piedra_highpoly` (activo)
2. Nodo `piedra_normal` seleccionado
3. Render Properties:
   ```
   Engine: Cycles
   Bake Type: Normal | Space: Tangent
   ✅ Selected to Active
   Extrusion: 0.06 | Max Ray Distance: 0.12
   Margin: 32 px
   ```
4. **Bake** → guarda como `piedra_normal.png`

### AO

1. Nodo `piedra_ao` seleccionado
2. Bake Type: **Ambient Occlusion** | Samples: 128
3. **Bake** → guarda como `piedra_ao.png`

---

## Fase 5: Material Final en EEVEE (10 min)

Construye el material de `piedra_lowpoly`:

### Nodos necesarios

```
[Image Texture: piedra_normal, Non-Color]
          ↓
     [Normal Map]                          [Image Texture: piedra_ao, Non-Color]
          ↓                                          ↓
[Principled BSDF: Normal]      [MixRGB Multiply: Factor 0.6]
                                          ↓  (Color1: gris roca #7A7060)
                               [Principled BSDF: Base Color]

Principled BSDF adicional:
  Roughness: 0.85
  Metallic: 0.0
```

### Ajuste final

1. Cambia a EEVEE → Viewport en Material Preview
2. Oculta `piedra_highpoly` (`H`)
3. Rota la roca bajo luz — el Normal Map debe reaccionar correctamente
4. Si las sombras del Normal Map parecen invertidas:
   - Verifica que la Image Texture esté en **Non-Color**
   - Verifica que el nodo Normal Map tenga **Space: Tangent**

---

## Entregables

```
piedra-bc.blend                  ← escena con highpoly + lowpoly + UV + material
piedra_normal.png                ← Normal Map 2048×2048
piedra_ao.png                    ← AO map 1024×1024
piedra-final-eevee.png           ← viewport EEVEE mostrando el resultado final
piedra-highpoly-compare.png      ← captura comparando highpoly vs lowpoly+normal
```

---

## Criterios de Éxito

| Criterio | Descripción |
|----------|-------------|
| ✅ Sculpt con carácter | La roca es reconociblemente estilizada (planos, grietas, aristas) |
| ✅ Retopo limpia | Solo quads, 400–600 polígonos, sin flotación sobre el sculpt |
| ✅ UV sin overlaps | Todas las islas dentro del 0–1, sin solapamiento |
| ✅ Normal Map funcional | El bake muestra detalle del sculpt, sin manchas negras |
| ✅ Color Space correcto | Normal Map y AO en Non-Color en el Shader Editor |
| ✅ Material reacciona a la luz | El Normal Map genera sombras dinámicas al rotar la roca |

---

## Desafío Extra (opcional)

Exporta el asset como glTF para verificar que funciona en un motor externo:

```python
import bpy

# Ocultar highpoly antes de exportar
high = bpy.data.objects.get("piedra_highpoly")
if high:
    high.hide_set(True)

bpy.ops.export_scene.gltf(
    filepath="//piedra-bc.glb",
    export_format='GLB',
    export_apply=True,
    export_texcoords=True,
    export_normals=True,
    export_materials='EXPORT'
)
print("Export completado: piedra-bc.glb")
```

---

## Navegación

| [← Ver ejercicios](../2-ejercicios/) | [README de la semana](../README.md) |
|--------------------------------------|-------------------------------------|
