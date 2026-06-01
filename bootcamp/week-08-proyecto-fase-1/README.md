# Semana 08: Proyecto Fase 1 — El Relicario

> **Fase 1** — Alfabetización de Artista · Proyecto Integrador · Junior

## Objetivos de Aprendizaje

Al finalizar esta semana, habrás demostrado que puedes:

- Planificar y ejecutar una escena 3D completa de principio a fin sin guía paso a paso
- Integrar modelado, modificadores, UV, materiales PBR, sculpt y baking en un mismo archivo
- Construir un asset game-ready (sculpt → retopo → UV → bake → material) de forma autónoma
- Configurar una escena de iluminación con Sun Lamp, Sky Texture y fill light
- Entregar un render final en EEVEE a resolución de producción (1920×1080)

---

## Requisitos Previos

Haber completado las semanas 01–07 de la Fase 1:

| Semana | Habilidad acreditada |
|:------:|----------------------|
| 01 | Interfaz, viewport, workspaces, render setup |
| 02 | Mesh, topología, Edit Mode, manifold |
| 03 | Modificadores no-destructivos (Bevel, Subdivision, Array) |
| 04 | UV Unwrap, materiales PBR, Principled BSDF, Shader Nodes |
| 05 | Armaduras, bones, constraints (referencia, no evaluado aquí) |
| 06 | Animación, keyframes, NLA (referencia, no evaluado aquí) |
| 07 | Sculpting, retopología, baking (Normal Map + AO) |

---

## Estructura de la Semana

```
week-08-proyecto-fase-1/
├── README.md
├── rubrica-evaluacion.md
├── 0-assets/
│   ├── 01-skills-map.svg
│   └── 02-scene-layout.svg
├── 1-teoria/
│   ├── 01-brief-y-workflow.md
│   ├── 02-repaso-fase-1.md
│   └── 03-perspectiva-td.md
├── 2-ejercicios/
│   ├── 01-iluminacion-de-escena/
│   └── 02-materiales-pbr-combinados/
├── 3-proyecto/
│   ├── README.md
│   └── starter/
├── 4-recursos/
│   └── README.md
└── 5-glosario/
    └── README.md
```

---

## Contenidos de Teoría

| # | Tema | Duración | Archivo |
|:-:|------|:--------:|---------|
| 1 | Brief del proyecto, escena y checklist de producción | 20 min | [01-brief-y-workflow.md](1-teoria/01-brief-y-workflow.md) |
| 2 | Repaso Fase 1: conceptos y atajos clave por semana | 15 min | [02-repaso-fase-1.md](1-teoria/02-repaso-fase-1.md) |
| 3 | Perspectiva de TD: el pipeline visto desde Python | 5 min | [03-perspectiva-td.md](1-teoria/03-perspectiva-td.md) |

---

## Ejercicios de Preparación

| # | Ejercicio | Duración | Carpeta |
|:-:|-----------|:--------:|---------|
| 1 | Rig de iluminación de 3 puntos | 30 min | [01-iluminacion-de-escena/](2-ejercicios/01-iluminacion-de-escena/) |
| 2 | Materiales PBR múltiples en una escena | 30 min | [02-materiales-pbr-combinados/](2-ejercicios/02-materiales-pbr-combinados/) |

---

## Proyecto Semanal: El Relicario

Una escena 3D completa de un santuario de piedra en ruinas: pedestal central, fragmento esculpido game-ready como asset principal, dos rocas de flanqueo, suelo de piedra con material PBR y lighting rig de 3 puntos. El estudiante ejecuta el pipeline de artista completo sin instrucciones paso a paso.

![Mapa de habilidades integradas](0-assets/01-skills-map.svg)

📁 [Ver instrucciones del proyecto](3-proyecto/README.md)

---

## Distribución del Tiempo

| Actividad | Horas | % |
|-----------|:-----:|:-:|
| Teoría (brief + repaso + perspectiva TD) | 0.5h | 8% |
| Ejercicios de preparación | 1.0h | 17% |
| Proyecto El Relicario | 4.5h | 75% |
| **Total** | **6.0h** | 100% |

---

## Entregables

1. **`relicario.blend`** — escena completa: highpoly + lowpoly + UV + materiales + luces
2. **`fragment_normal.png`** — Normal Map bakeado del asset principal (mínimo 1024×1024)
3. **`fragment_ao.png`** — AO Map bakeado del asset principal
4. **`relicario-render-final.png`** — render EEVEE 1920×1080
5. **3 capturas de proceso** — documentan el pipeline: sculpt / retopo / material aplicado
6. **Quiz integrador Fase 1** (≥70%)

---

## Criterios de Evaluación

| Evidencia | Peso | Criterio |
|-----------|:----:|---------|
| Conocimiento | 30% | Quiz Fase 1: modelado, UV, materiales, sculpt, baking ≥70% |
| Desempeño | 40% | Pipeline completo ejecutado: modelo + UV + sculpt + bake + material |
| Producto | 30% | Render final: iluminación, materiales visibles, composición clara |

📋 [Ver rúbrica detallada](rubrica-evaluacion.md)

---

## Navegación

| [← Semana 07](../week-07-sculpting-retopologia-y-baking/README.md) | [Inicio](../../README.md) | [Semana 09 →](../week-09-bpy-data-context-y-ops/README.md) |
|--------------------------------------------------------------------|:-------------------------:|------------------------------------------------------------|
