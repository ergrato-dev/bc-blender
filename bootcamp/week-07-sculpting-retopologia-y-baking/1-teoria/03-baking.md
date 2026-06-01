# Baking: Normal Maps y AO

## Objetivos

- Entender qué es el baking y qué problema resuelve
- Diferenciar Normal Map en tangent space vs object space
- Ejecutar un bake de Normal Map y AO en Cycles
- Aplicar los mapas bakeados a un material en EEVEE

---

## ¿Qué es el Baking?

El baking es el proceso de **pre-calcular información compleja** (iluminación,
sombras, detalle geométrico) y guardarla en una textura. Esa textura se aplica
al low-poly para que *parezca* tan detallado como el high-poly.

![Proceso de baking: rayos desde low-poly hacia high-poly](../0-assets/03-baking-diagram.svg)

```
Sin bake:        Con bake:
Low-poly plano   Low-poly + Normal Map = ilusión de alto detalle
  └ 500 tris       └ 500 tris con aspecto de 500,000 tris
```

El baking **no añade polígonos**: solo crea una ilusión óptica aprovechando
cómo el motor de render calcula la iluminación.

---

## ¿Qué se Puede Bakear?

| Tipo de bake | Guarda | Cuándo usarlo |
|:------------|--------|--------------|
| **Normal** | Dirección de la normal en cada texel | Detalle de sculpt sobre low-poly |
| **AO (Ambient Occlusion)** | Oclusión ambiental | Sombras en grietas y esquinas |
| **Diffuse** | Color sin iluminación | Texturas pintadas / vertex color |
| **Roughness** | Mapa de rugosidad | Material complejo bakeado |
| **Combined** | Render completo | Lightmaps, arquitectura estática |

---

## Normal Maps

Un Normal Map codifica la **dirección de la normal de superficie** en los canales
RGB de una imagen:

```
R (rojo)   = desviación en X
G (verde)  = desviación en Y
B (azul)   = desviación en Z (normal apunta hacia afuera)
```

El color azul/lila característico de los normal maps proviene del valor alto
del canal Z (la normal base apunta hacia la cámara: Z≈1, X≈0.5, Y≈0.5 en
espacio tangente → RGB ≈ 128, 128, 255).

### Tangent Space vs Object Space

| Espacio | Descripción | Uso |
|---------|-------------|-----|
| **Tangent Space** | Relativo a la superficie del objeto. Se mueve con el mesh. | ✅ Animación, game engines, posición variable |
| **Object Space** | Relativo al origen del objeto. Colores más vivos. | Objetos estáticos, técnicas avanzadas |

**Usa siempre Tangent Space** para assets de juego y animación.

---

## Configurar el Bake en Cycles

> El baking requiere **Cycles** como render engine.
> EEVEE no puede bakear (solo renderiza en tiempo real).

### Paso 1: Preparar el material del low-poly

El bake necesita saber *dónde escribir* los datos. Crea una **Image Texture node**
sin conectar en el material del low-poly:

```
Shader Editor → Add > Texture > Image Texture
  → New → nombre: "roca_normal" → 1024×1024 → Color: Black
  → NO conectar al shader (solo necesita estar seleccionada)
```

**Esta es la imagen donde Blender escribirá el bake.**

### Paso 2: Configurar la selección

El bake "dispara rayos" desde el **low-poly hacia el high-poly**:

1. Selecciona el **low-poly** → `Shift+Click` para añadir el **high-poly**
2. El **high-poly** es el objeto **activo** (último seleccionado, contorno naranja)
3. Activa **Selected to Active** en el panel de Render Properties → Bake

```
Render Properties → Bake:
  Bake Type: Normal
  Space: Tangent
  ✅ Selected to Active
  Extrusion: 0.05  (distancia máxima de los rayos)
  Max Ray Distance: 0.1
```

### Paso 3: Ejecutar el Bake

```
Render Properties → Bake → Click en "Bake"
```

Cycles disparará rayos desde cada texel del UV del low-poly hacia el high-poly,
registrando la dirección de normal en ese punto → escribe el resultado en la imagen.

> **Tiempo estimado**: 10–60 segundos para 1024×1024 dependiendo del hardware.

### Paso 4: Guardar la imagen

El resultado existe solo en memoria hasta que lo guardes:

```
Image Editor → Image → Save As → roca_normal.png
```

O: `Alt+S` en el Image Editor.

---

## Bake de AO

El proceso es idéntico, solo cambia el tipo:

```
Bake Type: Ambient Occlusion
  Samples: 64  (más = mejor calidad, más lento)
```

El AO no requiere **Selected to Active** — puede bakearse del objeto solo
(sus propias sombras) o con referencia al high-poly.

---

## Aplicar los Mapas al Material

Una vez bakeadas las texturas, conecta en el Shader Editor del low-poly:

```
Image Texture (roca_normal.png)
  Color Space: Non-Color           ← CRÍTICO: los normales no son color
  └→ Normal Map node
        └→ Principled BSDF: Normal
```

```
Image Texture (roca_ao.png)
  Color Space: Non-Color
  └→ MixRGB (modo Multiply)
        └→ Image Texture (color base)
              └→ Principled BSDF: Base Color
```

### ¿Por qué Non-Color?

Los normal maps y mapas de AO no son imágenes de color — son datos numéricos
codificados como valores RGB. Si Blender aplica corrección gamma (sRGB) a un
normal map, los normales quedan incorrectos y aparecen artefactos de iluminación.

---

## Configuración rápida con bpy

```python
import bpy

# Activar Cycles
bpy.context.scene.render.engine = 'CYCLES'
bpy.context.scene.cycles.device = 'GPU'  # si tienes GPU compatible

# Configurar bake
bake = bpy.context.scene.render.bake
bake.use_selected_to_active = True
bake.cage_extrusion = 0.05
bake.max_ray_distance = 0.1

# Bake de Normal Map (los objetos ya deben estar seleccionados)
bpy.context.scene.cycles.bake_type = 'NORMAL'
bpy.ops.object.bake(type='NORMAL')

# Bake de AO
bpy.ops.object.bake(type='AO')
```

---

## Problemas Comunes

| Síntoma | Causa | Solución |
|---------|-------|---------|
| Normal map todo azul liso | No se usó Selected to Active | Verifica la selección: low → high activo |
| Manchas negras en el bake | Extrusion demasiado pequeña | Aumenta Extrusion a 0.1–0.2 |
| Normal map con artefactos verdes/rojos | Color Space incorrecto | Cambia Image Texture a Non-Color |
| El bake tarda mucho | Muchas muestras o alta resolución | Baja samples o usa 512×512 para test |
| "No active image found" | Image Texture node no creada o no seleccionada | Crea la imagen y asegúrate de tenerla seleccionada en el Shader Editor |

---

## Checklist de Verificación

- [ ] Entiendo qué es el baking y por qué resuelve el problema high-poly/low-poly
- [ ] Sé crear una Image Texture node en el material del low-poly para recibir el bake
- [ ] Puedo configurar Selected to Active y Extrusion correctamente
- [ ] Sé bakear Normal Map y AO en Cycles
- [ ] Conozco la diferencia entre Tangent Space y Object Space
- [ ] Sé conectar el Normal Map bakeado al material con el nodo Normal Map y Color Space correcto
