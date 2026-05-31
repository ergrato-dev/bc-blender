# Semana 03: Modificadores y Workflow de Modelado

> **Fase 1** — Alfabetización de Artista · Junior

## Objetivos de Aprendizaje

Al finalizar esta semana, serás capaz de:

- Entender qué es el modifier stack y por qué el orden importa
- Aplicar los 5 modificadores más usados en producción: Subdivision Surface, Mirror, Array, Solidify, Boolean
- Trabajar de forma no-destructiva: modificadores activos, no aplicados
- Modelar objetos simétricos usando Mirror como acelerador de workflow
- Controlar la subdivisión con supporting loops en lugar de aplicar el modificador

---

## Requisitos Previos

- Semana 01: interfaz y viewport
- Semana 02: Edit Mode, extrude, inset, loop cut, bevel

---

## Estructura de la Semana

```
week-03-modificadores-y-workflow-modelado/
├── README.md
├── rubrica-evaluacion.md
├── 0-assets/
│   ├── 01-modifier-stack.svg
│   ├── 02-subdivision-surface.svg
│   └── 03-mirror-array.svg
├── 1-teoria/
│   ├── 01-que-son-los-modificadores.md
│   ├── 02-subdivision-surface.md
│   ├── 03-mirror-y-array.md
│   ├── 04-solidify-y-boolean.md
│   └── 05-workflow-no-destructivo.md
├── 2-ejercicios/
│   ├── 01-stack-de-modificadores/
│   ├── 02-mirror-y-subdivision/
│   └── 03-array-y-solidify/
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
| 1 | Qué son los modificadores y el modifier stack | 20 min | [01-que-son-los-modificadores.md](1-teoria/01-que-son-los-modificadores.md) |
| 2 | Subdivision Surface: suavizar y subdividir | 25 min | [02-subdivision-surface.md](1-teoria/02-subdivision-surface.md) |
| 3 | Mirror y Array: simetría y repetición | 25 min | [03-mirror-y-array.md](1-teoria/03-mirror-y-array.md) |
| 4 | Solidify y Boolean: grosor y operaciones | 20 min | [04-solidify-y-boolean.md](1-teoria/04-solidify-y-boolean.md) |
| 5 | Workflow no-destructivo en producción | 30 min | [05-workflow-no-destructivo.md](1-teoria/05-workflow-no-destructivo.md) |

---

## Ejercicios Guiados

| # | Ejercicio | Duración | Carpeta |
|:-:|-----------|:--------:|---------|
| 1 | El modifier stack: orden y dependencias | 40 min | [01-stack-de-modificadores/](2-ejercicios/01-stack-de-modificadores/) |
| 2 | Mirror + Subdivision Surface: modelado simétrico | 50 min | [02-mirror-y-subdivision/](2-ejercicios/02-mirror-y-subdivision/) |
| 3 | Array + Solidify: rejilla paramétrica | 60 min | [03-array-y-solidify/](2-ejercicios/03-array-y-solidify/) |

---

## Proyecto Semanal: La Mesa BC

Modela una mesa de madera usando Mirror (patas simétricas), Solidify (tablero desde
un plano), Array (travesaños) y Subdivision Surface (bordes suaves). Sin aplicar
ningún modificador — workflow 100% no-destructivo.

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

1. **Ejercicios completados** — captura por ejercicio
2. **Archivo `.blend`** de La Mesa BC con todos los modificadores activos (sin aplicar)
3. **Screenshot** en Rendered viewport shading
4. **Quiz de modificadores** (≥70%)

---

## Criterios de Evaluación

| Evidencia | Peso | Criterio |
|-----------|:----:|---------|
| Conocimiento | 30% | Quiz sobre modifier stack y orden ≥70% |
| Desempeño | 40% | 3 ejercicios completados con capturas |
| Producto | 30% | Mesa con ≥4 modificadores activos, sin ninguno aplicado |

📋 [Ver rúbrica detallada](rubrica-evaluacion.md)

---

## Navegación

| [← Semana 02](../week-02-mesh-topologia-y-edicion/README.md) | [Inicio](../../README.md) | [Semana 04 →](../week-04-uv-materiales-y-shader-nodes/README.md) |
|--------------------------------------------------------------|:-------------------------:|------------------------------------------------------------------|
