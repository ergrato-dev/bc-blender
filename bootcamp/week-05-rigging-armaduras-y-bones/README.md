# Semana 05: Rigging — Armaduras, Bones, Constraints e IK/FK

> **Fase 1** — Alfabetización de Artista · Junior

## Objetivos de Aprendizaje

Al finalizar esta semana, serás capaz de:

- Crear una armadura y editar bones en Edit Mode
- Entender la jerarquía de bones: parent-child, cadenas conectadas
- Posicionar una armadura en Pose Mode
- Aplicar bone constraints (Copy Rotation, Limit Rotation, Track To)
- Configurar una cadena IK y explicar la diferencia con FK

---

## Requisitos Previos

- Semana 01: interfaz y viewport
- Semana 02: Edit Mode (los conceptos son análogos para bones)

---

## Estructura de la Semana

```
week-05-rigging-armaduras-y-bones/
├── README.md
├── rubrica-evaluacion.md
├── 0-assets/
│   ├── 01-anatomia-bone.svg
│   ├── 02-jerarquia-rig.svg
│   └── 03-ik-vs-fk.svg
├── 1-teoria/
│   ├── 01-armaduras-y-bones.md
│   ├── 02-jerarquia-y-cadenas.md
│   ├── 03-pose-mode.md
│   ├── 04-bone-constraints.md
│   └── 05-ik-vs-fk.md
├── 2-ejercicios/
│   ├── 01-primera-armadura/
│   ├── 02-constraints-basicos/
│   └── 03-ik-chain/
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
| 1 | Armaduras y bones: anatomía y modos | 20 min | [01-armaduras-y-bones.md](1-teoria/01-armaduras-y-bones.md) |
| 2 | Jerarquía y cadenas de bones | 25 min | [02-jerarquia-y-cadenas.md](1-teoria/02-jerarquia-y-cadenas.md) |
| 3 | Pose Mode: posicionar y animar | 25 min | [03-pose-mode.md](1-teoria/03-pose-mode.md) |
| 4 | Bone Constraints | 20 min | [04-bone-constraints.md](1-teoria/04-bone-constraints.md) |
| 5 | IK vs FK: cinemática inversa y directa | 30 min | [05-ik-vs-fk.md](1-teoria/05-ik-vs-fk.md) |

---

## Ejercicios Guiados

| # | Ejercicio | Duración | Carpeta |
|:-:|-----------|:--------:|---------|
| 1 | Primera armadura: crear y editar bones | 40 min | [01-primera-armadura/](2-ejercicios/01-primera-armadura/) |
| 2 | Bone Constraints: Copy, Limit y Track To | 55 min | [02-constraints-basicos/](2-ejercicios/02-constraints-basicos/) |
| 3 | Cadena IK: setup para un brazo robótico | 55 min | [03-ik-chain/](2-ejercicios/03-ik-chain/) |

---

## Proyecto Semanal: El Brazo Robótico BC

Construye un rig de brazo robótico con 3 bones (upper arm, forearm, hand),
un IK constraint y un pole target. Demuestra el rig en 3 poses distintas.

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
2. **Archivo `.blend`** del brazo robótico con IK funcionando
3. **3 screenshots** del rig en poses distintas
4. **Quiz de rigging** (≥70%)

---

## Criterios de Evaluación

| Evidencia | Peso | Criterio |
|-----------|:----:|---------|
| Conocimiento | 30% | Quiz: armadura, constraints, IK vs FK ≥70% |
| Desempeño | 40% | 3 ejercicios completados con capturas |
| Producto | 30% | Brazo con IK, pole target y 3 poses distintas entregadas |

📋 [Ver rúbrica detallada](rubrica-evaluacion.md)

---

## Navegación

| [← Semana 04](../week-04-uv-materiales-y-shader-nodes/README.md) | [Inicio](../../README.md) | [Semana 06 →](../week-06-animacion-keyframes-y-nla/README.md) |
|-------------------------------------------------------------------|:-------------------------:|---------------------------------------------------------------|
