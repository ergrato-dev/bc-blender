# Instrucciones para GitHub Copilot — Bootcamp Blender 5

## Contexto

Bootcamp de **36 semanas · 216 horas** de cero a nivel Hero en Blender 5,
con énfasis en **Python scripting para artistas 3D** (bpy API, automatización,
add-ons, pipelines). Solo developer. Sin PRs, sin colaboradores.

El estudiante aprende Blender desde el punto de vista de un **desarrollador Python
que sirve a artistas**, no desde el punto de vista del artista. El 78% del bootcamp
es Python.

---

## Fases del Bootcamp

| Fase | Semanas | Horas | Nivel | Foco |
|:----:|:-------:|:-----:|:-----:|------|
| 1 | 1–8 | 48h | Junior | Alfabetización artista: terminología, UI, workflows |
| 2 | 9–18 | 60h | Mid-level | bpy API core: operadores, propiedades, UI, animación |
| 3 | 19–28 | 60h | Senior | Pipeline: Geometry Nodes, render farm, File I/O, APIs |
| 4 | 29–36 | 48h | Master | Add-on profesional, testing, distribución, Extensions |

---

## Stack Técnico

| Fase | Stack |
|------|-------|
| 1 | Blender 5 (UI only) |
| 2 | Python 3.11+, bpy, bmesh, mathutils |
| 3 | bpy, Geometry Nodes API, USD, Shotgrid API, REST APIs |
| 4 | bpy, pytest, blender-addon-tester, Blender Extensions |

---

## Estructura de Semana

```
bootcamp/week-NN-slug/
├── README.md
├── rubrica-evaluacion.md
├── 0-assets/       ← SVGs dark theme, paleta Blender
├── 1-teoria/       ← .md con teoría + referencias bpy docs
├── 2-ejercicios/   ← ejercicios guiados (uncomment en Fases 2-4)
├── 3-proyecto/     ← proyecto semanal con starter/ y solution/ (oculta)
├── 4-recursos/     ← links, docs, add-ons
└── 5-glosario/     ← términos A-Z
```

---

## Convenciones de Código

### bpy Naming

```python
# Operators:  CATEGORY_OT_name
# Panels:     CATEGORY_PT_name
# Menus:      CATEGORY_MT_name

class STUDIO_OT_batch_rename(bpy.types.Operator):
    bl_idname = "studio.batch_rename"
    bl_label = "Batch Rename"
    bl_description = "Rename selected objects using a pattern"
    bl_options = {'REGISTER', 'UNDO'}
```

### Context Override (Blender 4.0+)

```python
# ✅ Blender 4.0+ / 5.0
with bpy.context.temp_override(active_object=obj):
    bpy.ops.object.shade_smooth()

# ❌ Deprecated
override = {"active_object": obj}
bpy.ops.object.shade_smooth(override)
```

### Type hints

```python
def get_selected_meshes(context: bpy.types.Context) -> list[bpy.types.Object]:
    return [obj for obj in context.selected_objects if obj.type == 'MESH']
```

---

## Idioma

- Código, `bl_label`, `bl_description`: **inglés**
- Documentación, READMEs, teoría: **español**
- Commits: **inglés** (Conventional Commits)

---

## Assets Visuales

- SVG siempre. Dark theme. Sin degradés.
- Paleta: Orange `#EA7600`, Dark `#1A1A1A`, Blue `#4772B3`
- Tipografía: sans-serif únicamente

---

## Formato de Ejercicios (Fases 2–4)

Los ejercicios usan código comentado para descomentar — **no TODOs**.

```python
# Descomenta las siguientes líneas:
# bpy.ops.mesh.primitive_cube_add(size=2, location=(0, 0, 0))
# print(f"Objeto creado: {bpy.context.active_object.name}")
```

Los proyectos semanales SÍ usan TODOs — el estudiante implementa desde cero.

---

## Commits

```
feat(week-09): add bpy.data and bpy.context theory
fix(week-11): correct bmesh loop iteration example
chore(config): update gitignore for blend1 files
```

<!-- uso-ia:inicio -->
## Uso de IA e integridad académica

- Toda semana nueva lleva el aviso de uso de IA en el proyecto y en la rúbrica, antes del primer `##`.
  Copia el bloque `uso-ia` de una semana existente y ajusta los enlaces.
- La norma está en `docs/uso-de-ia.md`. No la contradigas en enunciados ni rúbricas.
<!-- uso-ia:fin -->
