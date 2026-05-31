# Semana 02: Mesh — Topología, Vértices, Aristas, Caras y Normals

> **Fase 1** — Alfabetización de Artista · Junior

## Objetivos de Aprendizaje

Al finalizar esta semana, serás capaz de:

- Identificar los tres elementos de un mesh: vértices, aristas y caras
- Operar Edit Mode con soltura: selección, transformación y operaciones básicas
- Reconocer topología limpia y detectar problemas (n-gons, vértices sueltos, non-manifold)
- Entender qué son los normals y cómo afectan al shading del objeto
- Identificar edge loops y poles — los conceptos de topología que verás en cualquier mesh de producción

---

## Requisitos Previos

- Semana 01 completada: interfaz, viewport, atajos esenciales

---

## Estructura de la Semana

```
week-02-mesh-topologia-y-edicion/
├── README.md
├── rubrica-evaluacion.md
├── 0-assets/
│   ├── 01-anatomia-mesh.svg
│   ├── 02-topologia-loops-poles.svg
│   └── 03-normals-shading.svg
├── 1-teoria/
│   ├── 01-anatomia-del-mesh.md
│   ├── 02-edit-mode-y-seleccion.md
│   ├── 03-topologia-edge-loops-poles.md
│   ├── 04-normals-y-shading.md
│   └── 05-operaciones-basicas-de-mesh.md
├── 2-ejercicios/
│   ├── 01-edit-mode-seleccion-y-transformacion/
│   ├── 02-edge-loops-y-topologia/
│   └── 03-operaciones-fundamentales/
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
| 1 | Anatomía del mesh: vértices, aristas, caras | 20 min | [01-anatomia-del-mesh.md](1-teoria/01-anatomia-del-mesh.md) |
| 2 | Edit Mode y selección | 25 min | [02-edit-mode-y-seleccion.md](1-teoria/02-edit-mode-y-seleccion.md) |
| 3 | Topología, edge loops y poles | 30 min | [03-topologia-edge-loops-poles.md](1-teoria/03-topologia-edge-loops-poles.md) |
| 4 | Normals y shading | 20 min | [04-normals-y-shading.md](1-teoria/04-normals-y-shading.md) |
| 5 | Operaciones básicas de mesh | 25 min | [05-operaciones-basicas-de-mesh.md](1-teoria/05-operaciones-basicas-de-mesh.md) |

---

## Ejercicios Guiados

| # | Ejercicio | Duración | Carpeta |
|:-:|-----------|:--------:|---------|
| 1 | Edit Mode: selección y transformación | 45 min | [01-edit-mode-seleccion-y-transformacion/](2-ejercicios/01-edit-mode-seleccion-y-transformacion/) |
| 2 | Edge loops y topología | 50 min | [02-edge-loops-y-topologia/](2-ejercicios/02-edge-loops-y-topologia/) |
| 3 | Operaciones fundamentales: extrude, inset, bevel | 55 min | [03-operaciones-fundamentales/](2-ejercicios/03-operaciones-fundamentales/) |

---

## Proyecto Semanal: El Dado BC

Modela un dado de 6 caras con topología limpia — pips incluidos — usando solo las
operaciones aprendidas esta semana: extrude, inset, loop cut y bevel.

El dado es el proyecto clásico de introducción al mesh modeling: simple de entender,
pero demanda topología correcta para que los bordes se vean bien y los pips queden
en las posiciones exactas.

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

1. **Ejercicios completados** — captura de pantalla por cada ejercicio
2. **Archivo `.blend`** del dado con topología limpia
3. **Screenshot** del dado en Material Preview (mostrando smooth shading)
4. **Quiz de topología** (≥70%)

---

## Criterios de Evaluación

| Evidencia | Peso | Criterio |
|-----------|:----:|---------|
| Conocimiento | 30% | Quiz: vértices, aristas, caras, poles, normals ≥70% |
| Desempeño | 40% | 3 ejercicios completados con capturas |
| Producto | 30% | Dado con 6 pips correctos, topología all-quads, smooth shading |

📋 [Ver rúbrica detallada](rubrica-evaluacion.md)

---

## Navegación

| [← Semana 01](../week-01-interfaz-viewport-y-workspaces/README.md) | [Inicio](../../README.md) | [Semana 03 →](../week-03-modificadores-y-workflow-modelado/README.md) |
|---------------------------------------------------------------------|:-------------------------:|-----------------------------------------------------------------------|
