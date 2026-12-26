# Rúbrica de Evaluación — Semana 08

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Condición para evaluar:** la entrega incluye `USO-IA.md` completo, según la
> [política de uso de IA](../../docs/uso-de-ia.md). Si falta, se devuelve sin nota y se puede corregir una vez. Ocultar
> el uso de IA se trata como plagio. Declararlo no baja la nota.
<!-- uso-ia:fin -->

## Conocimiento · 30%

**Quiz integrador de Fase 1** (≥70% para aprobar)

| Criterio | Logrado | En proceso | No logrado |
|----------|:-------:|:----------:|:----------:|
| Explica qué es un manifold mesh y por qué es necesario antes de UV y baking | 100% | 70–99% | <70% |
| Describe el pipeline completo high-poly → retopo → UV → bake → material | 100% | 70–99% | <70% |
| Explica la diferencia entre Tangent Space y Object Space en un Normal Map | 100% | 70–99% | <70% |
| Nombra 3 modificadores no-destructivos y cuándo usar cada uno | 100% | 70–99% | <70% |
| Explica por qué el Color Space de un Normal Map debe ser Non-Color | 100% | 70–99% | <70% |
| Describe el workflow de iluminación de 3 puntos (key, fill, rim) | 100% | 70–99% | <70% |

---

## Desempeño · 40%

### Ejercicios de preparación

| Ejercicio | Completo | Parcial | No entregado |
|-----------|:--------:|:-------:|:------------:|
| 01 — Lighting rig: captura del viewport con 3 fuentes de luz diferenciadas | 10% | 5% | 0% |
| 02 — Materiales PBR: captura del Shader Editor mostrando 3 materiales distintos | 10% | 5% | 0% |

### Pipeline del proyecto

| Etapa del pipeline | Completo | Parcial | No entregado |
|--------------------|:--------:|:-------:|:------------:|
| Modelado: plinth + rocas secundarias con al menos 1 modifier por objeto | 5% | 3% | 0% |
| UV Unwrap del fragment_lowpoly sin overlaps | 5% | 3% | 0% |
| Sculpt del fragmento con detalle visible en nivel ≥3 de Multiresolution | 5% | 3% | 0% |
| Bake completado: Normal Map sin manchas negras, AO sin artefactos | 5% | 3% | 0% |

---

## Producto · 30%

**Proyecto: El Relicario**

| Criterio | Puntos |
|----------|:------:|
| `.blend` entregado con escena completa (highpoly + lowpoly + UV + materiales + luces) | 5% |
| fragment_normal.png 1024×1024 mínimo, Color Space Non-Color en el material | 5% |
| Plinth modelado con modifiers (Bevel + Subdivision mínimo) | 5% |
| Materiales diferenciados: suelo, pedestal y fragmento son visualmente distintos | 5% |
| Iluminación con dirección clara (no plana) y al menos 2 fuentes de luz | 5% |
| Render final 1920×1080 en EEVEE entregado | 5% |

---

## Calificación Final

| Rango | Nivel |
|-------|-------|
| 90–100% | Sobresaliente |
| 70–89% | Aprobado |
| <70% | Requiere refuerzo |

> Mínimo **70% en cada tipo de evidencia** para aprobar la semana.

---

## Nota sobre la Autonomía

La semana 08 evalúa de forma especial la **capacidad de ejecutar sin guía paso a paso**.
Un pipeline correcto pero ejecutado lentamente o con consulta constante se evalúa igual
que uno fluido. Lo que no se acepta es un pipeline incompleto (etapas saltadas).

El quiz de conocimiento integrador es el único mecanismo que evalúa comprensión conceptual
de todas las semanas anteriores. No es posible aprobarlo sin haber cursado las semanas 01–07.
