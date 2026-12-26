# Rúbrica de Evaluación — Semana 09

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Condición para evaluar:** la entrega incluye `USO-IA.md` completo, según la
> [política de uso de IA](../../docs/uso-de-ia.md). Si falta, se devuelve sin nota y se puede corregir una vez. Ocultar
> el uso de IA se trata como plagio. Declararlo no baja la nota.
<!-- uso-ia:fin -->

## Conocimiento · 30%

**Quiz de bpy fundamentals** (≥70% para aprobar)

| Criterio | Logrado | En proceso | No logrado |
|----------|:-------:|:----------:|:----------:|
| Explica la diferencia entre `bpy.data`, `bpy.context` y `bpy.ops` con un ejemplo de cada uno | 100% | 70–99% | <70% |
| Describe qué es un ID block y por qué `bpy.data` es un namespace plano | 100% | 70–99% | <70% |
| Explica cuándo `bpy.context.active_object` puede ser `None` | 100% | 70–99% | <70% |
| Describe por qué `bpy.ops` requiere contexto correcto para funcionar | 100% | 70–99% | <70% |
| Identifica la diferencia entre `bpy.data.objects["Cube"]` y `bpy.data.objects.get("Cube")` | 100% | 70–99% | <70% |

---

## Desempeño · 40%

| Ejercicio | Completo | Parcial | No entregado |
|-----------|:--------:|:-------:|:------------:|
| 01 — `bpy.data`: captura de consola con lista de objetos, tipos y materiales | 15% | 8% | 0% |
| 02 — `bpy.context`: captura mostrando active_object, selected_objects y modo | 15% | 8% | 0% |
| 03 — `bpy.ops`: captura del viewport después de ejecutar los operadores del ejercicio | 10% | 5% | 0% |

---

## Producto · 30%

**Proyecto: Scene Inspector**

| Criterio | Puntos |
|----------|:------:|
| Script ejecuta sin errores en una escena con al menos 5 objetos | 5% |
| La función `get_object_stats()` clasifica objetos por tipo correctamente | 8% |
| La función `check_missing_materials()` detecta meshes sin material | 7% |
| El reporte impreso es legible y formateado (alineación, separadores) | 5% |
| El script usa `bpy.context.scene` como punto de entrada (no hardcoded) | 5% |

---

## Calificación Final

| Rango | Nivel |
|-------|-------|
| 90–100% | Sobresaliente |
| 70–89% | Aprobado |
| <70% | Requiere refuerzo |

> Mínimo **70% en cada tipo de evidencia** para aprobar la semana.

---

## Nota sobre el Uso de bpy.ops

Los ejercicios y el proyecto de esta semana evalúan la **comprensión conceptual** de
los tres módulos. Un script que usa `bpy.ops` donde debería usar acceso directo a
propiedades (por ejemplo, `bpy.ops.object.select_all()` cuando solo necesita leer
`obj.select_get()`) se penaliza parcialmente — no por estar incorrecto, sino por
no demostrar comprensión de cuándo cada módulo es la herramienta adecuada.
