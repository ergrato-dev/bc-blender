# Bootcamp Blender 5 — Zero to Hero (Python Dev Focus)

## Contexto del Proyecto

Bootcamp de **36 semanas · 216 horas** que lleva de cero a nivel Hero en Blender 5,
con énfasis en **Python scripting para artistas 3D** (bpy API, automatización, add-ons,
pipelines de producción). Dev: solo developer.

> Este no es un bootcamp de artista 3D. Es un bootcamp de desarrollador Python
> especializado en el ecosistema Blender.

| Campo | Valor |
|-------|-------|
| Herramienta | Blender 5 |
| Scripting | Python 3.11+ / bpy API |
| Duración | 36 semanas (~9 meses) |
| Dedicación | 6 horas/semana |
| Total | ~216 horas |
| Nivel de salida | Python Developer / Blender TD |
| Dev | Solo — sin PRs, sin colaboradores |

---

## Rol del Estudiante

El estudiante aprende Blender **desde el punto de vista de un desarrollador que sirve
a artistas**, no desde el punto de vista del artista.

- **Fase 1** → Alfabetización de artista: entender terminología, workflows y herramientas
  para poder hablar el idioma del artista y scriptear soluciones reales para ellos.
- **Fases 2–4** → Python scripting: bpy API, operadores custom, UI, add-ons, pipelines.

**El 78% del bootcamp es Python.** La Fase 1 da el contexto para que ese Python resuelva
problemas reales, no solo demos de consola.

---

## Curriculum Completo

### Fase 1 — Alfabetización de Artista (Semanas 1–8) · 48h · Junior

| Sem | Tema |
|-----|------|
| 01 | Interfaz, viewport, workspaces, terminología base (origin, pivot, world/local space) |
| 02 | Mesh — topología, vértices/aristas/caras, normals, manifold, edge loops |
| 03 | Modificadores y workflow de modelado — lo que el artista hace manualmente |
| 04 | UV, materiales, PBR, Shader Nodes — BSDF, roughness, metalness, EEVEE Next vs Cycles |
| 05 | Rigging — armaduras, bones, constraints, IK/FK, lo que necesita un rigger |
| 06 | Animación — keyframes, NLA, actions, drivers, Graph Editor |
| 07 | Sculpting, retopología, baking — pipeline high-poly → game-ready |
| 08 | **Proyecto Fase 1** — Escena completa siguiendo el workflow de artista |

### Fase 2 — bpy Core: Python en Blender (Semanas 9–18) · 60h · Mid-level

| Sem | Tema |
|-----|------|
| 09 | La consola Python de Blender, `bpy.data`, `bpy.context`, `bpy.ops` |
| 10 | Scripting de objetos — crear, transformar, nombrar, colecciones vía Python |
| 11 | BMesh API — crear y editar geometría desde código |
| 12 | Materiales y shaders vía Python — construir node trees programáticamente |
| 13 | Operadores (`bpy.types.Operator`) — `poll`, `invoke`, `execute`, `modal` |
| 14 | Propiedades — `IntProperty`, `FloatProperty`, `EnumProperty`, `CollectionProperty` |
| 15 | UI — `Panel`, `Menu`, `UIList`, popups, dialogs |
| 16 | Animación vía Python — keyframes, fcurves, drivers, constraints por script |
| 17 | AppHandlers y depsgraph — eventos, callbacks, dependency graph |
| 18 | **Proyecto Fase 2** — Add-on completo: herramienta de productividad para artistas |

### Fase 3 — Scripting de Producción (Semanas 19–28) · 60h · Senior

| Sem | Tema |
|-----|------|
| 19 | Geometry Nodes + Python — crear y manipular node trees por código |
| 20 | Generadores procedurales — assets paramétricos desde Python |
| 21 | Rigging automation — scripts de auto-rigging, constraint setup masivo |
| 22 | Render automation — batch render, passes, output paths, render farm |
| 23 | Asset Library vía Python — catalogs, asset tagging, metadata |
| 24 | File I/O custom — importadores/exportadores (FBX, OBJ, glTF, USD) |
| 25 | Blender headless — render server, scripts vía CLI sin GUI |
| 26 | Integración con pipelines externos — Shotgrid/Flow, APIs REST, webhooks |
| 27 | GPU module — viewport drawing custom, overlays, shaders en Python |
| 28 | **Proyecto Fase 3** — Pipeline tool: `asset → process → deliver` automatizado |

### Fase 4 — Add-on Profesional y Master (Semanas 29–36) · 48h · Master

| Sem | Tema |
|-----|------|
| 29 | Add-on architecture avanzada — estructura multi-archivo, preferences, versionado |
| 30 | Modal operators avanzados — herramientas interactivas, gizmos custom |
| 31 | Testing de add-ons — pytest, blender-addon-tester, CI/CD |
| 32 | Performance — perfilado de scripts, optimización, threading con bpy |
| 33 | Distribución — Blender Extensions platform (sistema 4.2+), packaging |
| 34 | USD y OpenColorIO — integración con pipelines de estudio avanzados |
| 35 | Python + Simulation Nodes — control de simulaciones vía script |
| 36 | **Proyecto Final Master** — Add-on de producción completo, publicado en Extensions |

---

## Estructura de Cada Semana

```
bootcamp/week-NN-slug/
├── README.md                  ← objetivos, contenidos, tiempo, entregables
├── rubrica-evaluacion.md      ← criterios de evaluación detallados
├── 0-assets/                  ← SVGs y recursos visuales de la semana
├── 1-teoria/                  ← archivos .md con teoría + referencias bpy docs
├── 2-ejercicios/              ← ejercicios guiados paso a paso
│   └── NN-nombre/
│       ├── README.md
│       └── starter/           ← .blend o .py según la fase
├── 3-proyecto/
│   ├── README.md              ← instrucciones del proyecto semanal
│   └── starter/               ← punto de partida para el estudiante
├── 4-recursos/                ← links, add-ons, assets libres, docs oficiales
└── 5-glosario/
    └── README.md              ← términos clave ordenados A-Z
```

> `solution/` existe solo localmente (en `.gitignore`). No se sube al repo.

---

## Formato de Ejercicios

### Fase 1 — Ejercicios de Blender (UI, no código)

El estudiante opera Blender siguiendo instrucciones paso a paso. El starter es un
archivo `.blend` pre-configurado. No hay código para descomentar.

```
2-ejercicios/01-nombre/
├── README.md         ← pasos guiados con capturas/referencias
└── starter/
    └── ejercicio.blend
```

### Fases 2–4 — Ejercicios de Python/bpy

Misma filosofía que bc-python: el estudiante aprende **descomentando código**.
No hay TODOs en ejercicios — el código funcional está comentado.

**starter/script.py:**
```python
# ============================================
# PASO 1: Crear un objeto desde Python
# ============================================

# bpy.ops.mesh.primitive_cube_add() crea un cubo en el origen
# Descomenta las siguientes líneas:
# bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 0))
# print(f"Objeto creado: {bpy.context.active_object.name}")
```

> Los ejercicios NO tienen carpeta `solution/`.

---

## Formato de Proyectos

Los proyectos semanales SÍ usan TODOs — el estudiante implementa desde cero.

**starter/addon.py:**
```python
class MYADDON_OT_rename_objects(bpy.types.Operator):
    """Renombra objetos seleccionados con prefijo."""
    bl_idname = "myaddon.rename_objects"
    bl_label = "Rename Objects"
    bl_options = {'REGISTER', 'UNDO'}

    prefix: bpy.props.StringProperty(name="Prefix", default="OBJ_")

    def execute(self, context):
        # TODO: Iterar sobre los objetos seleccionados
        # TODO: Renombrar cada uno con self.prefix + nombre actual
        # TODO: Reportar cuántos objetos se renombraron
        return {'FINISHED'}
```

Los proyectos SÍ tienen `solution/` (oculta en `.gitignore`).

---

## Convenciones de Código — bpy / Python

### Naming de registros Blender

```python
# Operators:  CATEGORY_OT_name
# Panels:     CATEGORY_PT_name
# Menus:      CATEGORY_MT_name
# Properties: CATEGORY_PG_name (PropertyGroup)
# Nodes:      CATEGORY_NT_name

class STUDIO_OT_batch_rename(bpy.types.Operator):
    bl_idname = "studio.batch_rename"
    bl_label = "Batch Rename"
    bl_description = "Rename selected objects using a pattern"
    bl_options = {'REGISTER', 'UNDO'}
```

### Context overrides (Blender 4.0+)

```python
# ✅ CORRECTO — Blender 4.0+ usa context.temp_override()
with bpy.context.temp_override(active_object=obj):
    bpy.ops.object.shade_smooth()

# ❌ INCORRECTO — API antigua, deprecated en 4.0+
override = {"active_object": obj}
bpy.ops.object.shade_smooth(override)
```

### BMesh API

```python
import bpy
import bmesh

obj = bpy.context.active_object
bm = bmesh.from_edit_mesh(obj.data)

# Operaciones en bm...

bmesh.update_edit_mesh(obj.data)
bm.free()
```

### Registro de add-ons

```python
classes = [
    STUDIO_PT_main_panel,
    STUDIO_OT_batch_rename,
]

def register():
    for cls in classes:
        bpy.utils.register_class(cls)

def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)
```

### Type hints

```python
# ✅ Usar type hints siempre en funciones de utilidad
def get_selected_meshes(context: bpy.types.Context) -> list[bpy.types.Object]:
    return [obj for obj in context.selected_objects if obj.type == 'MESH']
```

---

## Convenciones de Nomenclatura

| Elemento | Convención |
|----------|-----------|
| Variables / funciones Python | `snake_case` |
| Clases Python | `PascalCase` |
| Constantes | `UPPER_SNAKE_CASE` |
| Archivos `.py` | `snake_case.py` |
| Carpetas de semana | `week-NN-slug-del-tema` |
| Carpetas de ejercicios | `NN-nombre-ejercicio` |
| Archivos `.blend` | `kebab-case.blend` |
| SVG assets | `NN-nombre-descriptivo.svg` |

---

## Idioma

| Contexto | Idioma |
|----------|--------|
| Código Python (variables, funciones, clases) | **Inglés** |
| `bl_label`, `bl_description` | **Inglés** |
| Documentación, READMEs, teoría, glosario | **Español** |
| Comentarios educativos en scripts | **Español** |
| Mensajes de commit | **Inglés** |

---

## Assets Visuales (SVGs)

- **Formato**: SVG siempre. PNG/JPG solo para screenshots.
- **Tema**: Dark. Nunca fondos blancos.
- **Sin degradés** — colores sólidos únicamente.
- **Tipografía**: sans-serif (Inter, Roboto, System UI). Nunca serif.

### Paleta Blender

| Nombre | Hex | Uso |
|--------|-----|-----|
| Orange | `#EA7600` | Acentos, highlights, títulos |
| Dark BG | `#1A1A1A` | Fondo principal |
| Mid Gray | `#2E2E2E` | Fondo de paneles |
| Light Gray | `#4A4A4A` | Bordes, separadores |
| Text | `#CCCCCC` | Texto body |
| Blue | `#4772B3` | Links, referencias bpy |

### Nomenclatura de assets

```
0-assets/
├── 01-nombre-concepto.svg      ← numerados en orden de aparición en teoría
└── 02-otro-concepto.svg
```

Todo SVG debe estar vinculado en al menos un archivo de teoría o ejercicio.

---

## README de Semana — Estructura Obligatoria

```markdown
# Semana NN: Título

## Objetivos de Aprendizaje
Al finalizar esta semana, serás capaz de:
- [objetivo concreto y medible]

## Requisitos Previos
## Estructura de la Semana
## Contenidos (tabla: # | Tema | Duración | Archivo)
## Ejercicios Guiados (tabla)
## Proyecto Semanal
## Distribución del Tiempo (tabla 6h total)
## Entregables
## Criterios de Evaluación
## Navegación (← anterior | inicio | siguiente →)
```

---

## Rúbrica de Evaluación

Cada semana incluye tres tipos de evidencias:

| Evidencia | Peso | Descripción |
|-----------|------|-------------|
| Conocimiento | 30% | Quiz teórico (≥70% para aprobar) |
| Desempeño | 40% | Ejercicios completados correctamente |
| Producto | 30% | Proyecto funcional y documentado |

---

## Commits — Conventional Commits (en inglés)

```
<type>(<scope>): <description>
```

| Tipo | Uso |
|------|-----|
| `feat` | Nuevo contenido / funcionalidad |
| `fix` | Corrección de errores en scripts o teoría |
| `docs` | Cambios en documentación |
| `refactor` | Reorganización sin cambio de contenido |
| `chore` | Configuración, assets, mantenimiento |

**Scopes sugeridos**: `week-NN`, `config`, `assets`, `addon`, `pipeline`, `docs`

```bash
# ✅ Correcto
feat(week-09): add bpy.data and bpy.context theory
fix(week-11): correct bmesh loop iteration example
chore(config): update gitignore for blend1 files

# ❌ Incorrecto
fix: correcciones
feat: semana 9
```

---

## Instrucciones para Claude

### Al crear contenido de semana

1. **Consulta el curriculum** — cada semana tiene un tema definido arriba. No inventar.
2. **Respeta la estructura de carpetas** exactamente como está definida.
3. **Fase 1**: los ejercicios son Blender UI, los starters son `.blend` files.
   Describe el contenido del `.blend` pero no lo generes (Claude no puede crear binarios).
4. **Fases 2–4**: los ejercicios son scripts `.py` con código comentado para descomentar.
5. **Divide el contenido** en múltiples entregas si es extenso. Espera confirmación entre secciones.
6. **SVGs**: genera SVGs inline cuando sea posible. Nunca ASCII art.
7. **bpy API**: usa siempre la API de Blender 4.0+/5.0. Nunca la API deprecated.

### Terminología Blender que debes conocer

| Término | Significado |
|---------|-------------|
| TD (Technical Director) | El rol del estudiante — developer que soporta a artistas |
| Mesh | Geometría 3D: vértices, aristas, caras |
| UV | Coordenadas 2D que mapean texturas sobre 3D |
| Shader | Programa que define el aspecto visual de un material |
| Rig | Sistema de huesos para controlar un personaje |
| Baking | Precalcular iluminación/detalles a una textura |
| Topology | Cómo están organizados los polígonos de un mesh |
| N-gon | Polígono con más de 4 vértices (problemático para animación) |
| Manifold | Mesh cerrado y sin errores geométricos |
| EEVEE | Render engine en tiempo real de Blender |
| Cycles | Render engine de trazado de rayos (fotorrealista) |
| Depsgraph | Dependency Graph — sistema que gestiona dependencias entre objetos |
| Driver | Expresión Python que controla una propiedad de Blender |
| NLA | Non-Linear Animation editor |
| Armature | Objeto contenedor de bones (esqueleto) |
| Weight Paint | Asignar influencia de bones sobre vértices |

### Límites de respuesta

- Nunca generar una semana completa en una sola respuesta.
- Entregar por secciones: `README + rubrica → 1-teoria → 2-ejercicios → 3-proyecto`.
- Indicar siempre qué parte se entrega y qué falta.

---

## Checklist — Nueva Semana

- [ ] Carpeta `week-NN-slug` creada con estructura completa
- [ ] `README.md` con todas las secciones obligatorias
- [ ] `rubrica-evaluacion.md` con los tres tipos de evidencias
- [ ] Al menos 3 archivos en `1-teoria/`
- [ ] Al menos 2 ejercicios en `2-ejercicios/`
- [ ] `3-proyecto/README.md` con instrucciones claras
- [ ] `3-proyecto/starter/` con código/archivo inicial
- [ ] `5-glosario/README.md` con términos de la semana
- [ ] SVGs vinculados en teoría (no SVGs huérfanos)
- [ ] Navegación ← → correcta en README
- [ ] Progresión coherente con semana anterior

<!-- uso-ia:inicio -->
## Uso de IA e integridad académica

- Toda semana nueva lleva el aviso de uso de IA en el proyecto y en la rúbrica, antes del primer `##`.
  Copia el bloque `uso-ia` de una semana existente y ajusta los enlaces.
- La norma está en `docs/uso-de-ia.md`. No la contradigas en enunciados ni rúbricas.
<!-- uso-ia:fin -->
