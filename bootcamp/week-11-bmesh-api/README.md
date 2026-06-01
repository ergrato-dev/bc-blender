# Semana 11: BMesh API — Crear y Editar Geometría desde Código

> **Fase 2** — bpy Core: Python en Blender · Mid-level

## Objetivos de Aprendizaje

Al finalizar esta semana, serás capaz de:

- Distinguir los dos flujos de trabajo de BMesh: Object Mode y Edit Mode
- Iterar `bm.verts`, `bm.edges` y `bm.faces` y leer propiedades de cada elemento
- Crear y modificar geometría directamente en un `BMesh` con `bm.verts.new()` y `bm.faces.new()`
- Usar `bmesh.ops` para extruir, biselar y subdividir sin pasar por la UI
- Asignar coordenadas UV por loop usando el sistema de layers de BMesh
- Liberar memoria correctamente con `bm.free()` en todo flujo de trabajo

---

## Requisitos Previos

- Semana 10: `bpy.data.objects.new()`, `mesh.from_pydata()`, colecciones, mathutils
- Python: comprensiones de lista, `math.sin/cos`, type hints

---

## Estructura de la Semana

```
week-11-bmesh-api/
├── README.md
├── rubrica-evaluacion.md
├── 0-assets/
│   ├── 01-bmesh-flujos-de-trabajo.svg
│   └── 02-bmesh-estructura-topologica.svg
├── 1-teoria/
│   ├── 01-bmesh-fundamentos.md
│   ├── 02-vertices-aristas-y-caras.md
│   ├── 03-operaciones-bmesh-ops.md
│   └── 04-layers-uvs-y-custom-data.md
├── 2-ejercicios/
│   ├── 01-leer-y-modificar-vertices/
│   ├── 02-operaciones-extrude-y-bevel/
│   └── 03-generar-malla-procedural/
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
| 1 | BMesh: fundamentos, flujos de trabajo y ciclo de vida | 30 min | [01-bmesh-fundamentos.md](1-teoria/01-bmesh-fundamentos.md) |
| 2 | Vértices, aristas y caras — iteración y modificación | 30 min | [02-vertices-aristas-y-caras.md](1-teoria/02-vertices-aristas-y-caras.md) |
| 3 | `bmesh.ops` — extruir, biselar, subdividir | 25 min | [03-operaciones-bmesh-ops.md](1-teoria/03-operaciones-bmesh-ops.md) |
| 4 | Layers, UV y datos personalizados por loop | 25 min | [04-layers-uvs-y-custom-data.md](1-teoria/04-layers-uvs-y-custom-data.md) |

---

## Ejercicios Guiados

| # | Ejercicio | Duración | Carpeta |
|:-:|-----------|:--------:|---------|
| 1 | Leer y deformar vértices de una malla existente | 45 min | [01-leer-y-modificar-vertices/](2-ejercicios/01-leer-y-modificar-vertices/) |
| 2 | Extruir y biselar con `bmesh.ops` | 50 min | [02-operaciones-extrude-y-bevel/](2-ejercicios/02-operaciones-extrude-y-bevel/) |
| 3 | Generador de cilindro procedural con BMesh | 45 min | [03-generar-malla-procedural/](2-ejercicios/03-generar-malla-procedural/) |

---

## Proyecto Semanal: Terrain Patch

Un script que crea un parche de terreno procedural: genera una cuadrícula NxN
con `bmesh.ops.create_grid()`, desplaza cada vértice en Z con una función de onda
senoidal parametrizable, asigna UVs planares por loop y reporta estadísticas de la
malla resultante (vértices, caras, Z mín/máx, manifold).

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

1. **`terrain_patch.py`** — script funcional que genera el terreno
2. **Captura del viewport** con el terreno en modo Wireframe y Solid
3. **Capturas de los 3 ejercicios** — output de consola o viewport
4. **Quiz de BMesh API** (≥70%)

---

## Criterios de Evaluación

| Evidencia | Peso | Criterio |
|-----------|:----:|---------|
| Conocimiento | 30% | Quiz: flujos de trabajo, `bm.free()`, `bmesh.ops`, layers, ensure_lookup_table ≥70% |
| Desempeño | 40% | 3 ejercicios con geometría correcta o output de análisis en consola |
| Producto | 30% | Terrain Patch: grid con desplazamiento senoidal, UVs asignadas, reporte impreso |

📋 [Ver rúbrica detallada](rubrica-evaluacion.md)

---

## Navegación

| [← Semana 10](../week-10-scripting-de-objetos/README.md) | [Inicio](../../README.md) | [Semana 12 →](../week-12-materiales-y-shaders-via-python/README.md) |
|----------------------------------------------------------|:-------------------------:|---------------------------------------------------------------------|
