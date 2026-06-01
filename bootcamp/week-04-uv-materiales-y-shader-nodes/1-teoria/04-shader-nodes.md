# Shader Nodes: El Editor de Nodos

## Objetivos

- Navegar el Shader Editor y entender la lógica del node tree
- Usar los nodos más comunes: Image Texture, Mix, Bump, ColorRamp
- Construir un material procedural básico sin texturas externas
- Conectar nodos desde bpy

---

## El Shader Editor

El Shader Editor (workspace **Shading**) muestra el **node tree** del material activo.
Cada nodo es una caja con entradas (sockets izquierda) y salidas (sockets derecha).
Las conexiones entre nodos son el flujo de datos del shader.

![Shader Nodes: node tree de material](../0-assets/03-shader-nodes.svg)

**El nodo siempre termina en:** `Material Output` → socket `Surface`.

---

## Navegación del Node Editor

| Acción | Atajo |
|--------|-------|
| Añadir nodo | `Shift + A` |
| Eliminar nodo | `X` |
| Conectar sockets | arrastra desde socket de salida al de entrada |
| Desconectar | `Ctrl + Click` en la conexión |
| Mover nodo | `G` |
| Frame (agrupar visual) | selecciona nodos → `Ctrl + J` |
| Buscar nodo | `Ctrl + F` |
| Zoom fit | `Home` / `Numpad .` |

---

## Nodos Esenciales

### Image Texture
Carga una imagen (PNG, JPG, EXR) y la mapea sobre el mesh usando UVs.

```
[Texture Coordinate] → UV → [Image Texture] → Color → [Principled BSDF] → Base Color
```

Parámetros:
- **Image**: la imagen cargada
- **Color Space**: sRGB para color, Non-Color para datos (normal maps, roughness)
- **Extension**: Repeat, Extend, Clip (cómo se comporta fuera del UV space)

### ColorRamp
Remapea un valor escalar a un gradiente de color. Muy versátil.

```
[Noise Texture] → Fac → [ColorRamp] → Color → [Base Color]
```

Usos: convertir texturas en blanco y negro a color, controlar máscaras, añadir contraste.

### Mix (ShaderNodeMix / MixRGB)
Mezcla dos valores (colores, floats, vectores) con un factor.

```
Color A ─┐
         ├─ [Mix] → Result
Color B ─┘
Factor ──┘
```

### Bump
Convierte una textura de altura en un normal aproximado para bump mapping.

```
[Noise Texture] → Height → [Bump] → Normal → [Principled BSDF] → Normal
```

### Normal Map
Convierte una imagen de normal map (RGB) en normales reales.

```
[Image Texture (Non-Color)] → Color → [Normal Map] → Normal → [Principled BSDF] → Normal
```

### Texture Coordinate
Proporciona las coordenadas para muestrear texturas.

| Socket de salida | Descripción |
|-----------------|-------------|
| **UV** | Coordenadas UV del mesh (lo más usado) |
| **Generated** | Coordenadas generadas (0-1 sobre el bounding box) |
| **Object** | Coordenadas en espacio local del objeto |
| **Camera** | Coordenadas desde la perspectiva de la cámara |

### Mapping
Transforma las coordenadas (escalar, rotar, trasladar la textura sobre el objeto).

```
[Texture Coordinate] → UV → [Mapping] → Vector → [Image Texture]
```

---

## Material Procedural: Ejemplo Completo

Un material de madera sin texturas externas:

```
[Texture Coordinate] UV
        ↓
[Mapping] (escala para tamaño del grano)
        ↓
[Wave Texture] (patrón de vetas)
        ↓
[ColorRamp] (mapea blanco-negro a colores de madera)
        ↓
[Noise Texture] → [Mix con el ColorRamp] (añade variación aleatoria)
        ↓
[Principled BSDF] Base Color
[Roughness Texture] → Roughness
        ↓
[Material Output]
```

---

## bpy — Construir Node Trees

```python
import bpy

mat = bpy.data.materials.new(name="BC_Procedural")
mat.use_nodes = True
nodes = mat.node_tree.nodes
links = mat.node_tree.links
nodes.clear()

# Crear nodos
tex_coord = nodes.new('ShaderNodeTexCoord')
tex_coord.location = (-600, 0)

noise = nodes.new('ShaderNodeTexNoise')
noise.location = (-400, 0)
noise.inputs['Scale'].default_value = 5.0

ramp = nodes.new('ShaderNodeValToRGB')
ramp.location = (-200, 0)
ramp.color_ramp.elements[0].color = (0.3, 0.15, 0.05, 1)
ramp.color_ramp.elements[1].color = (0.7, 0.4, 0.1, 1)

bsdf = nodes.new('ShaderNodeBsdfPrincipled')
bsdf.location = (100, 0)
bsdf.inputs['Roughness'].default_value = 0.8

output = nodes.new('ShaderNodeOutputMaterial')
output.location = (400, 0)

# Conectar
links.new(tex_coord.outputs['UV'], noise.inputs['Vector'])
links.new(noise.outputs['Fac'], ramp.inputs['Fac'])
links.new(ramp.outputs['Color'], bsdf.inputs['Base Color'])
links.new(bsdf.outputs['BSDF'], output.inputs['Surface'])
```

---

## Checklist de Verificación

- [ ] Sé añadir nodos con `Shift+A` y conectar sockets
- [ ] Puedo conectar una Image Texture al Base Color del Principled BSDF
- [ ] Sé usar ColorRamp para controlar máscaras y gradientes
- [ ] Entiendo la diferencia entre Color Space sRGB y Non-Color
- [ ] Puedo construir un node tree completo desde bpy
