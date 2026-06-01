# Semana 10: Scripting de Objetos — Crear, Transformar, Nombrar, Colecciones

> **Fase 2** — bpy Core: Python en Blender · Mid-level

## Objetivos de Aprendizaje

Al finalizar esta semana, serás capaz de:

- Crear objetos con geometría propia usando `bpy.data.objects.new()` y `mesh.from_pydata()`
- Distinguir el enfoque `bpy.ops` del enfoque de API directa y elegir el correcto
- Establecer location, rotation y scale con `mathutils.Vector` y `mathutils.Euler`
- Nombrar objetos y mallas siguiendo convenciones y evitando conflictos
- Crear colecciones, anidarlas y vincular objetos a ellas programáticamente
- Eliminar objetos y mallas sin dejar ID blocks huérfanos en `bpy.data`

---

## Requisitos Previos

- Semana 09: `bpy.data`, `bpy.context`, `bpy.ops`, ID blocks, acceso por nombre
- Python: bucles `for`, funciones con parámetros, f-strings, módulos `random` y `math`

---

## Estructura de la Semana

```
week-10-scripting-de-objetos/
├── README.md
├── rubrica-evaluacion.md
├── 0-assets/
│   ├── 01-dos-formas-de-crear-objetos.svg
│   └── 02-jerarquia-de-colecciones.svg
├── 1-teoria/
│   ├── 01-crear-objetos-desde-python.md
│   ├── 02-transformar-y-nombrar.md
│   ├── 03-colecciones-y-jerarquia.md
│   └── 04-mathutils-vectores-y-rotaciones.md
├── 2-ejercicios/
│   ├── 01-crear-primitivas-por-script/
│   ├── 02-transformar-y-organizar/
│   └── 03-colecciones-y-jerarquia/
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
| 1 | Crear objetos: `bpy.ops` vs API directa y `from_pydata()` | 30 min | [01-crear-objetos-desde-python.md](1-teoria/01-crear-objetos-desde-python.md) |
| 2 | Transformar y nombrar objetos | 25 min | [02-transformar-y-nombrar.md](1-teoria/02-transformar-y-nombrar.md) |
| 3 | Colecciones y jerarquía de escena | 30 min | [03-colecciones-y-jerarquia.md](1-teoria/03-colecciones-y-jerarquia.md) |
| 4 | `mathutils` — vectores, rotaciones y matrices | 25 min | [04-mathutils-vectores-y-rotaciones.md](1-teoria/04-mathutils-vectores-y-rotaciones.md) |

---

## Ejercicios Guiados

| # | Ejercicio | Duración | Carpeta |
|:-:|-----------|:--------:|---------|
| 1 | Crear primitivas por script: dos métodos | 45 min | [01-crear-primitivas-por-script/](2-ejercicios/01-crear-primitivas-por-script/) |
| 2 | Transformar y organizar objetos en la escena | 45 min | [02-transformar-y-organizar/](2-ejercicios/02-transformar-y-organizar/) |
| 3 | Colecciones: crear, anidar y vincular objetos | 50 min | [03-colecciones-y-jerarquia/](2-ejercicios/03-colecciones-y-jerarquia/) |

---

## Proyecto Semanal: City Generator

Un script que genera una cuadrícula de edificios procedurales usando la API directa:
cada edificio es un `Object`+`Mesh` creado con `from_pydata()`, nombrado con la
convención `Building_R{row}_C{col}`, con altura aleatoria controlada por un `seed`,
y organizado en sub-colecciones por fila dentro de una colección raíz `"City"`.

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

1. **`city_generator.py`** — script funcional que genera la ciudad
2. **Captura del viewport + Outliner** mostrando edificios en colecciones anidadas
3. **Capturas de los 3 ejercicios** — output de consola o viewport según corresponda
4. **Quiz de scripting de objetos** (≥70%)

---

## Criterios de Evaluación

| Evidencia | Peso | Criterio |
|-----------|:----:|---------|
| Conocimiento | 30% | Quiz: API directa vs bpy.ops, from_pydata, colecciones, mathutils ≥70% |
| Desempeño | 40% | 3 ejercicios con objetos creados, transformados y organizados correctamente |
| Producto | 30% | City Generator: edificios nombrados, posicionados y en colecciones anidadas |

📋 [Ver rúbrica detallada](rubrica-evaluacion.md)

---

## Navegación

| [← Semana 09](../week-09-bpy-data-context-y-ops/README.md) | [Inicio](../../README.md) | [Semana 11 →](../week-11-bmesh-api/README.md) |
|------------------------------------------------------------|:-------------------------:|-----------------------------------------------|
