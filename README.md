<p align="center">
  <img src="assets/bootcamp-header.svg" alt="Bootcamp Blender 5 — Zero to Hero" width="800">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License MIT"></a>
  <a href="#"><img src="https://img.shields.io/badge/semanas-36-yellow.svg" alt="36 Semanas"></a>
  <a href="#"><img src="https://img.shields.io/badge/horas-216-orange.svg" alt="216 Horas"></a>
  <a href="#"><img src="https://img.shields.io/badge/Blender-5.0+-EA7600?logo=blender&logoColor=white" alt="Blender 5.0+"></a>
  <a href="#"><img src="https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white" alt="Python 3.11+"></a>
  <a href="#"><img src="https://img.shields.io/badge/bpy-API-EA7600?logoColor=white" alt="bpy API"></a>
</p>

---

> 🚧 **En construcción: 11 de 36 semanas publicadas.** Hoy están disponibles las semanas 01 a 11; el resto está pendiente y su temario puede cambiar.

## Descripción

Bootcamp de **36 semanas (~9 meses)** que lleva de cero a nivel Hero en Blender 5,
con énfasis en **Python scripting para artistas 3D**.

El objetivo no es convertirte en artista 3D — es convertirte en el **Technical Director (TD)**
que los artistas necesitan: alguien que entiende su workflow, habla su idioma y construye
las herramientas que multiplican su productividad.

> **El 78% del bootcamp es Python.** La Fase 1 te da el lenguaje para que ese Python
> resuelva problemas reales, no solo demos de consola.

---

<!-- uso-ia:inicio -->
## 🤖 Uso de IA e integridad académica

> [!IMPORTANT]
> **Puedes usar IA, pero es obligatorio declararla y citarla.** Toda entrega incluye un archivo
> `USO-IA.md`, también si no usaste IA. Sin esa declaración, la entrega no se evalúa. Ocultar el uso de
> IA se trata como plagio.

- 📜 [Política de uso de IA](docs/uso-de-ia.md): qué se declara, cómo se cita y cómo afecta la evaluación.
- 📝 [Plantilla `USO-IA.md`](docs/plantillas/USO-IA.md): cópiala en cada entrega.

Este material se elaboró con asistencia de IA generativa. El autor del bootcamp responde por su contenido.
<!-- uso-ia:fin -->

---

## ¿Por qué Python en Blender?

Blender 5 expone prácticamente toda su funcionalidad a través de su API Python (`bpy`).
Esto significa que puedes:

- **Automatizar** tareas repetitivas que a un artista le tomarían horas
- **Construir add-ons** que se distribuyen en Blender Extensions (marketplace oficial)
- **Scriptear pipelines** completos: desde el asset crudo hasta el entregable final
- **Integrar Blender** con sistemas externos — Shotgrid, render farms, CDN, APIs REST
- **Generar geometría** proceduralmente desde código (Geometry Nodes + Python)
- **Controlar renders** en batch sin abrir la interfaz (Blender headless)

Un **Blender Technical Director con Python sólido** es uno de los perfiles más demandados
en estudios de animación, VFX y videojuegos.

---

## Objetivos por Fase

| Fase | Semanas | Horas | Nivel | Logros principales |
|:----:|:-------:|:-----:|:-----:|---------------------|
| **1** | 1–8 | 48h | Junior | Alfabetización artista: UI, mesh, materiales, rigging, animación |
| **2** | 9–18 | 60h | Mid-level | bpy API core: operadores, propiedades, UI panels, animación via Python |
| **3** | 19–28 | 60h | Senior | Pipelines: Geometry Nodes, render farm, File I/O, APIs externas |
| **4** | 29–36 | 48h | Master | Add-on profesional, testing, distribución en Extensions platform |

---

## Curriculum Completo

### Fase 1 — Alfabetización de Artista (Semanas 1–8) · 48h · Junior

> Aprende Blender como lo ve un artista — para poder scriptear soluciones reales.

| Semana | Tema |
|:------:|------|
| 01 | Interfaz, viewport, workspaces y terminología base |
| 02 | Mesh — topología, vértices, aristas, caras, normals, edge loops |
| 03 | Modificadores y workflow de modelado |
| 04 | UV, materiales, PBR, Shader Nodes — EEVEE Next vs Cycles |
| 05 | Rigging — armaduras, bones, constraints, IK/FK |
| 06 | Animación — keyframes, NLA, actions, drivers, Graph Editor |
| 07 | Sculpting, retopología, baking — pipeline high-poly → game-ready |
| **08** | **Proyecto Fase 1** — Escena completa siguiendo el workflow de artista |

### Fase 2 — bpy Core: Python en Blender (Semanas 9–18) · 60h · Mid-level

> La API de Blender desde Python — la base de todo lo que construirás.

| Semana | Tema |
|:------:|------|
| 09 | La consola Python de Blender, `bpy.data`, `bpy.context`, `bpy.ops` |
| 10 | Scripting de objetos — crear, transformar, nombrar, colecciones vía Python |
| 11 | BMesh API — crear y editar geometría desde código |
| 12 | Materiales y shaders vía Python — construir node trees programáticamente |
| 13 | Operadores (`bpy.types.Operator`) — `poll`, `invoke`, `execute`, `modal` |
| 14 | Propiedades — `IntProperty`, `FloatProperty`, `EnumProperty`, `CollectionProperty` |
| 15 | UI — `Panel`, `Menu`, `UIList`, popups, dialogs |
| 16 | Animación vía Python — keyframes, fcurves, drivers, constraints por script |
| 17 | AppHandlers y depsgraph — eventos, callbacks, dependency graph |
| **18** | **Proyecto Fase 2** — Add-on completo: herramienta de productividad para artistas |

### Fase 3 — Scripting de Producción (Semanas 19–28) · 60h · Senior

> Automatización de pipelines reales, integración con sistemas de estudio.

| Semana | Tema |
|:------:|------|
| 19 | Geometry Nodes + Python — crear y manipular node trees por código |
| 20 | Generadores procedurales — assets paramétricos desde Python |
| 21 | Rigging automation — scripts de auto-rigging, constraint setup masivo |
| 22 | Render automation — batch render, passes, output paths, render farm |
| 23 | Asset Library vía Python — catalogs, asset tagging, metadata |
| 24 | File I/O custom — importadores/exportadores (FBX, OBJ, glTF, USD) |
| 25 | Blender headless — render server, scripts vía CLI sin GUI |
| 26 | Integración con pipelines externos — Shotgrid/Flow, APIs REST, webhooks |
| 27 | GPU module — viewport drawing custom, overlays, shaders en Python |
| **28** | **Proyecto Fase 3** — Pipeline tool: `asset → process → deliver` automatizado |

### Fase 4 — Add-on Profesional y Master (Semanas 29–36) · 48h · Master

> Herramientas de calidad comercial, publicables en Blender Extensions.

| Semana | Tema |
|:------:|------|
| 29 | Add-on architecture avanzada — estructura multi-archivo, preferences, versionado |
| 30 | Modal operators avanzados — herramientas interactivas, gizmos custom |
| 31 | Testing de add-ons — pytest, blender-addon-tester, CI/CD |
| 32 | Performance — perfilado de scripts, optimización, threading con bpy |
| 33 | Distribución — Blender Extensions platform (sistema 4.2+), packaging |
| 34 | USD y OpenColorIO — integración con pipelines de estudio avanzados |
| 35 | Python + Simulation Nodes — control de simulaciones vía script |
| **36** | **Proyecto Final Master** — Add-on de producción completo, publicado en Extensions |

---

## Estructura de Cada Semana

```
bootcamp/week-NN-slug/
├── README.md                  ← objetivos, contenidos, tiempo, entregables
├── rubrica-evaluacion.md      ← criterios de evaluación
├── 0-assets/                  ← SVGs y recursos visuales
├── 1-teoria/                  ← guías .md + referencias a bpy docs
├── 2-ejercicios/              ← ejercicios guiados paso a paso
│   └── NN-nombre/
│       ├── README.md
│       └── starter/           ← .blend (Fase 1) o .py (Fases 2–4)
├── 3-proyecto/
│   ├── README.md              ← instrucciones del proyecto semanal
│   └── starter/               ← punto de partida para el estudiante
├── 4-recursos/                ← links, add-ons, docs, assets libres
└── 5-glosario/
    └── README.md              ← términos clave de la semana, A-Z
```

**Distribución del tiempo semanal (6h):**

| Actividad | Horas | % |
|-----------|:-----:|:-:|
| Teoría | 2.0h | 33% |
| Ejercicios guiados | 2.5h | 42% |
| Proyecto semanal | 1.5h | 25% |

---

## Evaluación

Cada semana incluye tres tipos de evidencias:

| Evidencia | Peso | Descripción |
|-----------|:----:|-------------|
| Conocimiento | 30% | Quiz teórico (≥70% para aprobar) |
| Desempeño | 40% | Ejercicios completados correctamente |
| Producto | 30% | Proyecto funcional y documentado |

---

## Navegar el Bootcamp

- Empieza en [`bootcamp/week-01-interfaz-y-viewport/`](bootcamp/week-01-interfaz-y-viewport/README.md)
- Cada semana tiene navegación `← anterior | siguiente →` al final del README
- El glosario de cada semana acumula la terminología del bootcamp

---

## Licencia

MIT © [ergrato-dev](https://github.com/ergrato-dev)
