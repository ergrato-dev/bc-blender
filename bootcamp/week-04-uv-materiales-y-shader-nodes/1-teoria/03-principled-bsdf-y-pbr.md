# Principled BSDF y Workflow PBR

## Objetivos

- Entender qué es PBR y por qué es el estándar de la industria
- Dominar los parámetros principales del Principled BSDF
- Saber elegir valores realistas para distintos tipos de material

---

## ¿Qué es PBR?

**Physically Based Rendering** es un enfoque de shading basado en física real:
los parámetros del material representan propiedades físicas medibles.

La ventaja: si describes bien el material físico, el resultado es correcto
en cualquier entorno de iluminación, sin necesidad de ajustar manualmente.

Antes de PBR, los artistas ajustaban valores arbitrarios (ambient, diffuse, specular)
que no correspondían a ninguna propiedad física real y debían reajustarse con cada
cambio de iluminación.

![Principled BSDF: parámetros PBR](../0-assets/02-principled-bsdf.svg)

---

## El Principled BSDF

El nodo estrella de Blender. Implementa el modelo **Disney PBR** (2012), adoptado
por toda la industria (Unreal, Unity, Substance, Arnold, etc.).

### Parámetros principales

#### Base Color
El color difuso del material. Lo que ves en luz blanca difusa.
- Plástico rojo → (0.8, 0.1, 0.1)
- Madera → marrón medio
- Metal → el color del metal (cobre, oro, etc.)

**En metal, Base Color es el color del reflejo especular, no del difuso.**

#### Metallic (0 → 1)
Define si el material es metálico o no.
- 0 = dieléctrico (plástico, madera, piedra, piel) — usa solo difuso + especular
- 1 = metal (acero, oro, cobre) — sin difuso, todo especular coloreado

**Regla:** en materiales reales solo hay 0 o 1, nunca intermedio
(excepto materiales oxidados o sucios, donde se mezcla con texturas).

#### Roughness (0 → 1)
Cuán rugosa es la microsuperficie.
- 0 = espejo perfecto (sin difusión del reflejo)
- 1 = completamente mate (máxima difusión)

Valores típicos:
| Material | Roughness |
|----------|:---------:|
| Espejo pulido | 0.0 |
| Metal cepillado | 0.3 |
| Plástico brillante | 0.2 |
| Plástico mate | 0.7 |
| Madera sin barnizar | 0.8 |
| Piedra | 0.9 |
| Tela | 1.0 |

#### Specular (0 → 1) — Blender legacy
Controla la intensidad del reflejo especular (en dieléctricos).
En PBR correcto se calcula desde el IOR, pero Blender lo expone para control manual.
Valor por defecto (0.5) corresponde a la mayoría de plásticos.

**En Blender 4+, Specular fue reemplazado por IOR en algunas versiones** —
verifica la documentación de la versión que uses.

#### Normal
Conecta un Normal Map para añadir microdatos de superficie sin geometría adicional.

#### Emission Color + Strength
Hace que el material emita luz propia. Útil para LEDs, pantallas, fuego.

#### Alpha (0 → 1)
Transparencia. 1 = opaco, 0 = invisible.
Requiere ajustar el Blend Mode en Material Settings (Opaque, Alpha Blend, Alpha Clip).

#### Subsurface (SSS)
Simula la luz que penetra ligeramente en el material (piel, cera, leche, hojas).
- Subsurface Weight: intensidad del efecto
- Subsurface Radius: distancia de dispersión por canal RGB

#### Transmission
Material transparente o translúcido (vidrio, agua, hielo).
Con Transmission = 1 + IOR = 1.45 → vidrio estándar.

---

## Valores de Referencia por Material

```python
# Plástico blanco mate
bsdf.inputs['Base Color'].default_value = (0.9, 0.9, 0.9, 1)
bsdf.inputs['Metallic'].default_value = 0.0
bsdf.inputs['Roughness'].default_value = 0.7

# Metal pulido (acero)
bsdf.inputs['Base Color'].default_value = (0.8, 0.8, 0.8, 1)
bsdf.inputs['Metallic'].default_value = 1.0
bsdf.inputs['Roughness'].default_value = 0.1

# Oro
bsdf.inputs['Base Color'].default_value = (1.0, 0.78, 0.34, 1)
bsdf.inputs['Metallic'].default_value = 1.0
bsdf.inputs['Roughness'].default_value = 0.15

# Vidrio
bsdf.inputs['Base Color'].default_value = (1, 1, 1, 1)
bsdf.inputs['Metallic'].default_value = 0.0
bsdf.inputs['Roughness'].default_value = 0.0
bsdf.inputs['Transmission Weight'].default_value = 1.0
bsdf.inputs['IOR'].default_value = 1.45
```

---

## Checklist de Verificación

- [ ] Entiendo la diferencia entre un material metálico y uno dieléctrico
- [ ] Sé ajustar Base Color, Metallic y Roughness para distintos materiales
- [ ] Puedo crear un material de vidrio con Transmission
- [ ] Entiendo por qué PBR es el estándar de la industria
- [ ] Puedo configurar el Principled BSDF completamente desde bpy
