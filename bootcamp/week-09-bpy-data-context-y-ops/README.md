# Semana 09: La Consola Python de Blender, bpy.data, bpy.context y bpy.ops

> **Fase 2** — bpy Core: Python en Blender · Mid-level

## Objetivos de Aprendizaje

Al finalizar esta semana, serás capaz de:

- Usar la consola interactiva de Blender y el Script Editor para ejecutar código Python
- Distinguir `bpy.data`, `bpy.context` y `bpy.ops` y cuándo usar cada uno
- Acceder a cualquier objeto, mesh o material de la escena con `bpy.data`
- Leer el estado actual del editor (objeto activo, selección, modo) con `bpy.context`
- Ejecutar operaciones de la UI por código con `bpy.ops`
- Usar el tooltip de Python para encontrar el equivalente de cualquier botón

---

## Requisitos Previos

- Python 3.x básico: variables, funciones, bucles `for`, f-strings, `print()`
- Semana 08: conocer los tipos de objetos de Blender (mesh, light, camera, etc.)

---

## Estructura de la Semana

```
week-09-bpy-data-context-y-ops/
├── README.md
├── rubrica-evaluacion.md
├── 0-assets/
│   ├── 01-bpy-tres-modulos.svg
│   └── 02-data-hierarchy.svg
├── 1-teoria/
│   ├── 01-consola-python-de-blender.md
│   ├── 02-bpy-data.md
│   ├── 03-bpy-context.md
│   └── 04-bpy-ops.md
├── 2-ejercicios/
│   ├── 01-exploracion-con-bpy-data/
│   ├── 02-inspeccion-con-bpy-context/
│   └── 03-primeros-operadores-bpy-ops/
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
| 1 | La consola Python de Blender y el Script Editor | 30 min | [01-consola-python-de-blender.md](1-teoria/01-consola-python-de-blender.md) |
| 2 | `bpy.data` — la base de datos global de Blender | 35 min | [02-bpy-data.md](1-teoria/02-bpy-data.md) |
| 3 | `bpy.context` — el estado actual del editor | 25 min | [03-bpy-context.md](1-teoria/03-bpy-context.md) |
| 4 | `bpy.ops` — operadores y acciones de la UI | 30 min | [04-bpy-ops.md](1-teoria/04-bpy-ops.md) |

---

## Ejercicios Guiados

| # | Ejercicio | Duración | Carpeta |
|:-:|-----------|:--------:|---------|
| 1 | Exploración de la escena con `bpy.data` | 50 min | [01-exploracion-con-bpy-data/](2-ejercicios/01-exploracion-con-bpy-data/) |
| 2 | Inspección del estado con `bpy.context` | 40 min | [02-inspeccion-con-bpy-context/](2-ejercicios/02-inspeccion-con-bpy-context/) |
| 3 | Primeros operadores con `bpy.ops` | 50 min | [03-primeros-operadores-bpy-ops/](2-ejercicios/03-primeros-operadores-bpy-ops/) |

---

## Proyecto Semanal: Scene Inspector

Un script Python que genera un reporte completo de cualquier escena Blender:
conteo de objetos por tipo, estadísticas de mallas, materiales faltantes y
propiedades de luces — todo usando `bpy.data`, `bpy.context` y lectura directa
de propiedades.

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

1. **`scene_inspector.py`** — script funcional que reporta la escena activa
2. **Capturas de los 3 ejercicios** — output de la consola para cada ejercicio
3. **Quiz de bpy fundamentals** (≥70%)

---

## Criterios de Evaluación

| Evidencia | Peso | Criterio |
|-----------|:----:|---------|
| Conocimiento | 30% | Quiz: bpy.data vs bpy.context vs bpy.ops, ID blocks, acceso por nombre ≥70% |
| Desempeño | 40% | 3 ejercicios con output correcto en la consola |
| Producto | 30% | `scene_inspector.py` produce reporte completo sin errores |

📋 [Ver rúbrica detallada](rubrica-evaluacion.md)

---

## Navegación

| [← Semana 08](../week-08-proyecto-fase-1/README.md) | [Inicio](../../README.md) | [Semana 10 →](../week-10-scripting-de-objetos/README.md) |
|-----------------------------------------------------|:-------------------------:|----------------------------------------------------------|
