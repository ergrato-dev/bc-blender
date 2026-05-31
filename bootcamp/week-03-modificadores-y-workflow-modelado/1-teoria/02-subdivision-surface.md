# Subdivision Surface

## Objetivos

- Aplicar y configurar el modificador Subdivision Surface
- Entender la diferencia entre niveles de viewport y render
- Controlar el resultado con supporting loops y creases
- Conocer cuándo subdividir y cuándo no

---

## ¿Qué Hace Subdivision Surface?

Subdivision Surface (SubSurf) divide cada quad en 4 quads y suaviza las posiciones
usando el algoritmo **Catmull-Clark**. El resultado es una superficie suave a partir
de una malla de baja resolución (low-poly).

![Subdivision Surface: low-poly → niveles → smooth](../0-assets/02-subdivision-surface.svg)

```
Low-poly (6 caras) → SubDiv Level 1 (24 caras) → SubDiv Level 2 (96 caras) → ...
```

**Cuándo usarlo:**
- Personajes orgánicos
- Vehículos y objetos con superficies curvas
- Cualquier objeto donde el low-poly es demasiado anguloso

**Cuándo NO usarlo:**
- Arquitectura con bordes duros intencionados
- Game assets (se aplica solo al final para baking, nunca en tiempo real)
- Objetos planos o mecánicos rectos

---

## Parámetros Principales

| Parámetro | Descripción |
|-----------|-------------|
| **Levels Viewport** | Subdivisiones visibles en el viewport (mantener en 1-2) |
| **Levels Render** | Subdivisiones al renderizar (puede ser mayor) |
| **Algorithm** | Catmull-Clark (suave, para orgánicos) o Simple (sin suavizado) |
| **Use Crease** | Respeta los pesos de crease asignados a las aristas |
| **Use Custom Normals** | Respeta los normals personalizados |

**Regla de rendimiento:**
- Viewport Level 1–2 máximo durante modelado
- Render Level 2–3 para resultado final
- Level 4+ solo en renders finales de alta resolución

Desde bpy:
```python
mod = obj.modifiers.new(name="SubSurf", type='SUBSURF')
mod.levels = 2           # viewport
mod.render_levels = 3    # render
mod.subdivision_type = 'CATMULL_CLARK'  # o 'SIMPLE'
```

---

## El Problema: Bordes Redondeados No Deseados

SubSurf redondea **todo** — incluyendo los bordes que deberían ser duros.
Un cubo con SubSurf se convierte en una esfera.

La solución: **controlar la dureza de los bordes**.

### Método 1: Supporting Loops (recomendado)

Añadir edge loops muy cerca de los bordes que deben mantenerse duros.
Cuanto más cerca estén del borde, más duro quedará.

```
Con SubSurf sin supporting loops:
  □ → ⬬ (completamente redondeado)

Con supporting loops cerca del borde:
  □ → ⬜ (bordes casi duros con esquinas ligeramente redondeadas)
```

Cómo añadirlos: `Ctrl + R` en Edit Mode, luego `Ctrl + Click` para posicionar
a un porcentaje exacto del borde.

### Método 2: Crease (alternativa)

Asigna un "peso" a las aristas para que SubSurf las respete.

En Edit Mode, selecciona la arista → `Shift + E` → arrastra (1.0 = completamente duro).
O en el panel Properties sidebar (N) → Item → Edge Data → Mean Crease.

Desde bpy:
```python
# Asignar crease a una arista específica
import bpy
import bmesh

obj = bpy.context.active_object
bm = bmesh.from_edit_mesh(obj.data)
crease_layer = bm.edges.layers.crease.verify()

for edge in bm.edges:
    if edge.select:
        edge[crease_layer] = 1.0  # borde completamente duro

bmesh.update_edit_mesh(obj.data)
```

### Método 3: Bevel Modifier antes de SubSurf

Añadir un Bevel modifier antes del SubSurf con pocos segmentos:
el bevel crea los supporting loops automáticamente de forma paramétrica.

**Stack típico para objeto con bordes controlados:**
```
[Bevel]          ← crea supporting loops en los bordes seleccionados
[SubSurf]        ← suaviza el resultado del bevel
```

---

## Adaptive Subdivision (Cycles)

En Cycles, SubSurf tiene un modo **Adaptive** que ajusta la subdivisión según
la distancia a la cámara — más detalle donde hace falta, menos donde no se ve.

Requiere: `Render Properties > Feature Set > Experimental`.

No es necesario para esta fase, pero es importante para pipelines de VFX.

---

## Checklist de Verificación

- [ ] Puedo añadir SubSurf y ajustar los niveles de viewport y render
- [ ] Sé añadir supporting loops con `Ctrl+R` para controlar bordes duros
- [ ] Entiendo la diferencia entre Catmull-Clark y Simple
- [ ] Sé asignar crease a aristas con `Shift+E`
- [ ] Puedo configurar SubSurf desde bpy con `modifiers.new(type='SUBSURF')`
