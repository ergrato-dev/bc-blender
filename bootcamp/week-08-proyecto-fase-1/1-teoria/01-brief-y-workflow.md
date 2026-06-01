# Brief del Proyecto: El Relicario

## Qué vas a construir

Una escena 3D estática de un santuario de piedra en ruinas. El asset principal
es un fragmento de lápida esculpido, montado sobre un pedestal de piedra,
flanqueado por dos rocas menores. La iluminación simula luz dorada de atardecer.

![Layout de la escena](../0-assets/02-scene-layout.svg)

**Estilo**: fantasy/game art, muted — piedra vieja, atmósfera misteriosa.
**Motor de render**: EEVEE.
**Resolución**: 1920×1080.

---

## Los Objetos de la Escena

| Objeto | Tipo | Técnica principal | Semana |
|--------|------|-------------------|:------:|
| `ground` | Plane 4×4m | Procedural PBR material | 04 |
| `relicario_plinth` | Cube modelado | Bevel + Subdivision | 02/03 |
| `fragment_highpoly` | UV Sphere esculpida | Multiresolution + sculpt | 07 |
| `fragment_lowpoly` | Retopo manual | Snap to surface, quads | 07 |
| `rock_side_L` | UV Sphere simple | Edit Mode, deformación | 02 |
| `rock_side_R` | UV Sphere simple | Idem | 02 |
| `light_key` | Sun Lamp | Energy 3.0, rotación diagonal | 01 |
| `light_fill` | Area Light | Energy 20, lado opuesto | 01 |
| `camera` | Camera | Perspective, 50mm | 01 |

---

## Dirección Artística

### Materiales

| Material | Características |
|----------|----------------|
| Suelo | Roughness alta (0.9), color gris oscuro (#3A3530), variación procedural con Noise |
| Pedestal | Roughness 0.85, color piedra cálido (#5A5040), sin reflexión |
| Fragmento | Roughness 0.8–0.95 (variada por AO map), grietas oscuras, Normal Map aplicado |
| Rocas secundarias | Mismo shader que pedestal, tint ligeramente más frío |

### Iluminación

```
Key light (Sun):    rotación (-35°, 0°, 45°) — viene del frente-izquierda superior
                    Color: #FFF8E8 (cálido, 3200K)
                    Energy: 3.0

Fill light (Area):  posición opuesta al key, distante
                    Color: #D0E8FF (frío, cielo)
                    Energy: 20

World Sky Texture:  Sun Size 0.05, Turbidity 4.0
```

---

## Mapa de Habilidades

![Integración de habilidades de Fase 1](../0-assets/01-skills-map.svg)

Cada objeto de la escena activa habilidades de semanas anteriores. El fragmento
esculpido (asset principal) integra el pipeline completo de semana 07.

---

## Orden de Producción Recomendado

El orden importa: construir en la secuencia incorrecta obliga a rehacer trabajo.

```
1. Configurar la escena (unidades, FPS, output) ................ 10 min
2. Ground: plane + material procedural ......................... 20 min
3. Sky Texture en el World ..................................... 5 min
4. Plinth: modelado con modifiers + material ................... 30 min
5. Rocas secundarias: forma básica + material .................. 15 min
6. Hero asset (fragment):
   a. Sculpt highpoly (Multiresolution × 4) ................... 35 min
   b. Retopología (300–450 quads) .............................. 30 min
   c. UV Unwrap ................................................ 10 min
   d. Bake Normal Map + AO ..................................... 15 min
   e. Material con baked maps .................................. 15 min
7. Lighting rig final .......................................... 20 min
8. Camera placement y composición .............................. 10 min
9. Render final y ajustes de post .............................. 10 min
                                                        Total: ~3h30
```

> El sculpt del fragmento es el paso más largo. Si el tiempo es limitado,
> reduce la resolución de Multiresolution a 3 niveles.

---

## Checklist Pre-Producción

Antes de abrir Blender y empezar a modelar, verifica mentalmente:

- [ ] ¿Sabes qué modificadores usarás en el plinth?
- [ ] ¿Recuerdas cómo configurar Snap to Surface para retopo?
- [ ] ¿Tienes claro el orden: UV Unwrap → Image Texture node → Bake?
- [ ] ¿Sabes cómo cambiar el Color Space de un Normal Map a Non-Color?
- [ ] ¿Recuerdas cómo añadir un Sun Lamp y configurar su rotación?
- [ ] ¿Tienes claro dónde guardar el archivo y cómo nombrar los objetos?

Si dudas en alguno de estos puntos, consulta el archivo de repaso antes de empezar.

---

## Convención de Nombres

Usa estos nombres exactos — el script de verificación del starter los espera:

```
ground             ← Plane, suelo
relicario_plinth   ← Pedestal central
fragment_highpoly  ← Sculpt de alta resolución
fragment_lowpoly   ← Malla retopologizada
rock_side_L        ← Roca izquierda
rock_side_R        ← Roca derecha
```
