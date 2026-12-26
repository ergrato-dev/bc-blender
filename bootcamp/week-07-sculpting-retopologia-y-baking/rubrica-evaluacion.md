# Rúbrica de Evaluación — Semana 07

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Condición para evaluar:** la entrega incluye `USO-IA.md` completo, según la
> [política de uso de IA](../../docs/uso-de-ia.md). Si falta, se devuelve sin nota y se puede corregir una vez. Ocultar
> el uso de IA se trata como plagio. Declararlo no baja la nota.
<!-- uso-ia:fin -->

## Conocimiento · 30%

**Quiz de sculpting, retopología y baking** (≥70% para aprobar)

| Criterio | Logrado | En proceso | No logrado |
|----------|:-------:|:----------:|:----------:|
| Explica qué es el Sculpt Mode y en qué se diferencia del Edit Mode | 100% | 70–99% | <70% |
| Nombra 5 brushes y describe cuándo usar cada uno | 100% | 70–99% | <70% |
| Explica qué es la retopología y por qué es necesaria | 100% | 70–99% | <70% |
| Describe el proceso de baking y para qué sirve un Normal Map | 100% | 70–99% | <70% |
| Ordena correctamente los pasos del pipeline high-to-low | 100% | 70–99% | <70% |

---

## Desempeño · 40%

| Ejercicio | Completo | Parcial | No entregado |
|-----------|:--------:|:-------:|:------------:|
| 01 — Sculpt de roca (captura del sculpt con silueta reconocible de roca) | 15% | 8% | 0% |
| 02 — Retopo manual (captura del viewport overlay wire mostrando la malla limpia sobre el sculpt) | 15% | 8% | 0% |
| 03 — Bake de Normal Map (captura del Image Editor con el Normal Map generado) | 10% | 5% | 0% |

---

## Producto · 30%

**Proyecto: La Piedra BC**

| Criterio | Puntos |
|----------|:------:|
| `.blend` entregado con sculpt y low-poly visibles | 5% |
| Sculpt con ≥3 niveles de Multiresolution y detalles reconocibles | 5% |
| Malla low-poly de quads (sin triángulos sueltos, sin n-gons) | 5% |
| UV Unwrap sin overlaps y con seams razonables | 5% |
| Normal Map (1024×1024) generado y aplicado al material | 5% |
| Captura final: viewport mostrando el low-poly con Normal Map activado | 5% |

---

## Calificación Final

| Rango | Nivel |
|-------|-------|
| 90–100% | Sobresaliente |
| 70–89% | Aprobado |
| <70% | Requiere refuerzo |

> Mínimo **70% en cada tipo de evidencia** para aprobar la semana.

---

## Nota sobre la Retopología

La calidad de la retopología se evalúa cualitativamente:

- **Sobresaliente**: edge loops limpios, quads uniformes, flujo que sigue las formas del sculpt
- **Aprobado**: mayoría quads, sin n-gons, topología funcional aunque no perfecta
- **Requiere refuerzo**: presencia de n-gons, triángulos en zonas de curvatura, o malla no adherida al sculpt
