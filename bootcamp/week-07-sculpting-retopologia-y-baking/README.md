# Semana 07: Sculpting, Retopología y Baking

> **Fase 1** — Alfabetización de Artista · Junior

## Objetivos de Aprendizaje

Al finalizar esta semana, serás capaz de:

- Operar el Sculpt Mode con los brushes fundamentales para dar forma a geometría orgánica
- Explicar qué es la retopología y por qué es necesaria antes de animar o exportar
- Crear una malla low-poly limpia sobre un sculpt usando snap to surface
- Configurar y ejecutar un bake de Normal Map y Ambient Occlusion en Cycles
- Describir el pipeline completo: sculpt high-poly → retopo → UV → bake → game-ready

---

## Requisitos Previos

- Semana 01: interfaz, viewport, modos de objeto
- Semana 02: topología, vértices/aristas/caras, Edit Mode
- Semana 04: UV básico, materiales y nodos

---

## Estructura de la Semana

```
week-07-sculpting-retopologia-y-baking/
├── README.md
├── rubrica-evaluacion.md
├── 0-assets/
│   ├── 01-sculpt-brushes.svg
│   ├── 02-retopo-workflow.svg
│   └── 03-baking-diagram.svg
├── 1-teoria/
│   ├── 01-sculpt-mode-y-brushes.md
│   ├── 02-retopologia.md
│   ├── 03-baking.md
│   └── 04-pipeline-high-to-low.md
├── 2-ejercicios/
│   ├── 01-sculpt-roca/
│   ├── 02-retopo-manual/
│   └── 03-bake-normal-map/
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
| 1 | Sculpt Mode y brushes fundamentales | 30 min | [01-sculpt-mode-y-brushes.md](1-teoria/01-sculpt-mode-y-brushes.md) |
| 2 | Retopología: flujo y herramientas | 35 min | [02-retopologia.md](1-teoria/02-retopologia.md) |
| 3 | Baking: Normal Maps y AO | 35 min | [03-baking.md](1-teoria/03-baking.md) |
| 4 | Pipeline completo high-to-low | 20 min | [04-pipeline-high-to-low.md](1-teoria/04-pipeline-high-to-low.md) |

---

## Ejercicios Guiados

| # | Ejercicio | Duración | Carpeta |
|:-:|-----------|:--------:|---------|
| 1 | Sculpt de una roca con brushes básicos | 45 min | [01-sculpt-roca/](2-ejercicios/01-sculpt-roca/) |
| 2 | Retopología manual sobre el sculpt | 50 min | [02-retopo-manual/](2-ejercicios/02-retopo-manual/) |
| 3 | Bake de Normal Map y AO | 40 min | [03-bake-normal-map/](2-ejercicios/03-bake-normal-map/) |

---

## Proyecto Semanal: La Piedra BC

Pipeline completo de un asset de roca estilizada:

1. **Sculpt** en alta resolución con Multiresolution (≥3 niveles)
2. **Retopo** manual a malla limpia de quads (300–600 polígonos)
3. **UV Unwrap** de la malla low-poly
4. **Bake** de Normal Map (1024×1024) y AO desde high-poly
5. **Material** en EEVEE con el Normal Map aplicado

📁 [Ver instrucciones del proyecto](3-proyecto/README.md)

---

## Distribución del Tiempo

| Actividad | Horas | % |
|-----------|:-----:|:-:|
| Teoría | 2.0h | 33% |
| Ejercicios | 2.5h | 42% |
| Proyecto | 1.5h | 25% |
| **Total** | **6.0h** | 100% |

---

## Entregables

1. **Ejercicios completados** — captura por cada ejercicio
2. **Archivo `.blend`** con sculpt + low-poly + UV + bake configurado
3. **Normal Map exportado** (PNG 1024×1024)
4. **Captura del viewport** mostrando el low-poly con el normal map aplicado
5. **Quiz de sculpting/baking** (≥70%)

---

## Criterios de Evaluación

| Evidencia | Peso | Criterio |
|-----------|:----:|---------|
| Conocimiento | 30% | Quiz: Sculpt Mode, retopología, baking, pipeline ≥70% |
| Desempeño | 40% | 3 ejercicios completados con capturas |
| Producto | 30% | Roca con sculpt high-poly, retopo limpio, normal map funcional |

📋 [Ver rúbrica detallada](rubrica-evaluacion.md)

---

## Navegación

| [← Semana 06](../week-06-animacion-keyframes-y-nla/README.md) | [Inicio](../../README.md) | [Semana 08 →](../week-08-proyecto-fase-1/README.md) |
|---------------------------------------------------------------|:-------------------------:|-----------------------------------------------------|
