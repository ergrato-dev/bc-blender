# EEVEE Next vs Cycles

## Objetivos

- Entender la diferencia técnica entre los dos motores de render de Blender
- Saber cuándo elegir cada uno en un proyecto real
- Configurar los parámetros básicos de render en ambos motores

---

## Los Dos Motores

Blender incluye dos motores de render completamente distintos con filosofías opuestas.

### EEVEE Next

Motor de **rasterización con trazado de rayos limitado** (ray tracing en tiempo real).
Funciona en la GPU usando OpenGL/Vulkan.

**Cómo funciona:** proyecta los polígonos sobre la pantalla y calcula la iluminación
con aproximaciones (shadow maps, screen-space reflections, light probes).
Es rápido porque evita calcular los rebotes de luz completos.

**Características:**
- Render casi en tiempo real (viewport en tiempo real)
- Soporta transparencias, bloom, SSS, reflejos con limitaciones
- Requiere configurar Light Probes para iluminación global correcta
- Los resultados son aproximados pero artísticamente controlables

### Cycles

Motor de **path tracing** (trazado de rayos completo).
Simula físicamente los rebotes de luz.

**Cómo funciona:** lanza rayos desde la cámara que rebotan entre superficies
calculando la iluminación física completa. Converge progresivamente (más samples = menos ruido).

**Características:**
- Fotorrealismo físico (si el material es físicamente correcto, el resultado es correcto)
- Slow: minutos u horas por frame en escenas complejas
- GPU acceleration (CUDA, OptiX, HIP, Metal)
- Resultado determinista: mismos parámetros = mismo resultado siempre

---

## Tabla Comparativa

| Aspecto | EEVEE Next | Cycles |
|---------|:----------:|:------:|
| Velocidad | Tiempo real / segundos | Minutos / horas |
| Fotorrealismo | Bueno | Excelente |
| Iluminación global | Aproximada (probes) | Exacta (path tracing) |
| Cáusticas | No (nativas) | Sí |
| Transparencias | Limitadas | Completas |
| Subsurface | Aproximado | Exacto |
| GPU requerido | Sí (OpenGL/Vulkan) | Opcional (CUDA/OptiX) |
| Ruido | No | Sí (samples insuficientes) |
| Mejor para | Animación, lookdev, juegos | VFX, product render, cine |

---

## Cuándo Usar Cada Uno

### Usa EEVEE Next cuando:

- Necesitas **velocidad** (previews, animación larga, juegos)
- El cliente aprueba en previews rápidos
- Estás en **producción de videojuegos** o motion graphics
- El proyecto tiene plazos ajustados
- La escena tiene muchos objetos (EEVEE escala mejor en frame time)

### Usa Cycles cuando:

- Necesitas **fotorrealismo** (producto, arquitectura, VFX)
- La escena tiene cáusticas, transparencias complejas o SSS crítico
- Tienes tiempo de render disponible (farm, noche)
- Estás creando imágenes estáticas de alta calidad

---

## Configuración Básica de Render

### EEVEE Next

En Render Properties → Motor: EEVEE:

```python
import bpy

scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE_NEXT'

# Samples
scene.eevee.taa_render_samples = 64    # samples de render
scene.eevee.taa_samples = 16           # samples de viewport

# Sombras
scene.eevee.use_shadows = True
scene.eevee.shadow_cube_size = '1024'  # resolución sombras puntuales

# Bloom
scene.eevee.use_bloom = True
scene.eevee.bloom_threshold = 0.8
```

### Cycles

```python
scene.render.engine = 'CYCLES'
scene.cycles.device = 'GPU'           # o 'CPU'
scene.cycles.samples = 128            # samples de render (más = menos ruido)
scene.cycles.preview_samples = 32     # samples de viewport

# Denoising
scene.cycles.use_denoising = True
scene.cycles.denoiser = 'OPENIMAGEDENOISE'  # o 'OPTIX'

# Performance
scene.cycles.tile_size = 256          # tamaño de tile para GPU
```

---

## Output: Configurar el Render Final

```python
# Resolución
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100

# Formato de salida
scene.render.image_settings.file_format = 'PNG'
scene.render.image_settings.color_mode = 'RGBA'
scene.render.image_settings.compression = 15

# Ruta de salida
scene.render.filepath = "/tmp/render_"

# Renderizar desde Python
bpy.ops.render.render(write_still=True)
```

---

## Checklist de Verificación

- [ ] Sé cambiar entre EEVEE Next y Cycles en Render Properties
- [ ] Entiendo por qué EEVEE es más rápido pero menos fotorrealista
- [ ] Puedo configurar samples en ambos motores
- [ ] Sé activar el denoiser en Cycles
- [ ] Puedo cambiar el motor de render y lanzar un render desde bpy
