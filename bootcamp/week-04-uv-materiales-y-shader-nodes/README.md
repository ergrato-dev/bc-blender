# Semana 04: UV, Materiales, PBR y Shader Nodes

> **Fase 1** — Alfabetización de Artista · Junior

## Objetivos de Aprendizaje

Al finalizar esta semana, serás capaz de:

- Explicar qué son las coordenadas UV y para qué sirven
- Marcar seams y hacer unwrap de objetos simples y complejos
- Crear materiales PBR con el Principled BSDF
- Construir node trees de materiales en el Shader Editor
- Elegir entre EEVEE Next y Cycles según el contexto del proyecto

---

## Requisitos Previos

- Semana 02: Edit Mode, selección de aristas
- Semana 03: modifier stack (para entender el contexto de render)

---

## Estructura de la Semana

```
week-04-uv-materiales-y-shader-nodes/
├── README.md
├── rubrica-evaluacion.md
├── 0-assets/
│   ├── 01-uv-mapping.svg
│   ├── 02-principled-bsdf.svg
│   └── 03-shader-nodes.svg
├── 1-teoria/
│   ├── 01-uv-mapping.md
│   ├── 02-materiales-y-slots.md
│   ├── 03-principled-bsdf-y-pbr.md
│   ├── 04-shader-nodes.md
│   └── 05-eevee-next-vs-cycles.md
├── 2-ejercicios/
│   ├── 01-uv-unwrapping/
│   ├── 02-principled-bsdf/
│   └── 03-node-materials/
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
| 1 | UV Mapping: coordenadas, seams y unwrap | 25 min | [01-uv-mapping.md](1-teoria/01-uv-mapping.md) |
| 2 | Materiales y slots de material | 20 min | [02-materiales-y-slots.md](1-teoria/02-materiales-y-slots.md) |
| 3 | Principled BSDF y workflow PBR | 25 min | [03-principled-bsdf-y-pbr.md](1-teoria/03-principled-bsdf-y-pbr.md) |
| 4 | Shader Nodes: el editor de nodos | 20 min | [04-shader-nodes.md](1-teoria/04-shader-nodes.md) |
| 5 | EEVEE Next vs Cycles | 30 min | [05-eevee-next-vs-cycles.md](1-teoria/05-eevee-next-vs-cycles.md) |

---

## Ejercicios Guiados

| # | Ejercicio | Duración | Carpeta |
|:-:|-----------|:--------:|---------|
| 1 | UV Unwrapping: de un cubo al dado | 45 min | [01-uv-unwrapping/](2-ejercicios/01-uv-unwrapping/) |
| 2 | Principled BSDF: materiales PBR | 50 min | [02-principled-bsdf/](2-ejercicios/02-principled-bsdf/) |
| 3 | Node Materials: material procedural | 55 min | [03-node-materials/](2-ejercicios/03-node-materials/) |

---

## Proyecto Semanal: Los Materiales del Dado BC

Toma el dado de la Semana 02, haz el UV unwrap, asigna dos materiales
(cuerpo blanco + pips negros) y renderiza con EEVEE Next.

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
2. **Archivo `.blend`** del dado con UV y materiales
3. **Render** en EEVEE Next (F12)
4. **Quiz de UV y PBR** (≥70%)

---

## Criterios de Evaluación

| Evidencia | Peso | Criterio |
|-----------|:----:|---------|
| Conocimiento | 30% | Quiz: UV, PBR, Principled BSDF, EEVEE vs Cycles ≥70% |
| Desempeño | 40% | 3 ejercicios completados con capturas |
| Producto | 30% | Dado con UV correcto, 2 materiales PBR, render entregado |

📋 [Ver rúbrica detallada](rubrica-evaluacion.md)

---

## Navegación

| [← Semana 03](../week-03-modificadores-y-workflow-modelado/README.md) | [Inicio](../../README.md) | [Semana 05 →](../week-05-rigging-armaduras-y-bones/README.md) |
|-----------------------------------------------------------------------|:-------------------------:|---------------------------------------------------------------|
