# Edit Mode y Selección

## Objetivos

- Dominar los tres modos de selección en Edit Mode
- Usar las herramientas de selección avanzada (loop, ring, linked)
- Transformar elementos de geometría individualmente

---

## Entrar en Edit Mode

`Tab` — alterna entre Object Mode y Edit Mode.
`Ctrl + Tab` — menú de modos (también da acceso a Sculpt, Vertex Paint, etc.).

En Edit Mode el mesh se vuelve naranja (seleccionado) o negro (no seleccionado).

> **Importante para el TD**: desde bpy, el modo se cambia con:
> ```python
> bpy.ops.object.mode_set(mode='EDIT')
> bpy.ops.object.mode_set(mode='OBJECT')
> ```

---

## Los Tres Modos de Selección

| Atajo | Modo | Selecciona |
|:-----:|------|-----------|
| `1` | Vertex Select | Puntos individuales |
| `2` | Edge Select | Aristas |
| `3` | Face Select | Caras completas |

Puedes combinar selecciones de distintos tipos manteniendo `Shift` al cambiar de modo:
`Shift + 1/2/3` — añade el tipo al modo de selección actual.

---

## Herramientas de Selección

### Selección básica

| Atajo | Acción |
|-------|--------|
| `Click` | Seleccionar elemento |
| `Shift + Click` | Añadir / quitar de selección |
| `A` | Seleccionar todo |
| `Alt + A` | Deseleccionar todo |
| `Ctrl + I` | Invertir selección |
| `B` | Box select |
| `C` | Circle select |

### Selección avanzada — las más usadas en producción

| Atajo | Acción |
|-------|--------|
| `Alt + Click` en arista | Seleccionar **edge loop** completo |
| `Ctrl + Alt + Click` en arista | Seleccionar **edge ring** |
| `Ctrl + Click` | Seleccionar **shortest path** entre dos elementos |
| `L` (hover) | Seleccionar geometría **linked** (conectada) |
| `Ctrl + L` | Seleccionar todo lo conectado al elemento bajo el cursor |
| `Shift + G` | **Select Similar** — elementos con características similares |

### Select Similar (`Shift + G`)

Permite seleccionar todos los elementos con características similares al seleccionado:

- **Vértices**: por número de aristas conectadas, por posición
- **Aristas**: por longitud, ángulo, tipo (seam, sharp, crease)
- **Caras**: por área, perímetro, normal, material

Muy útil para seleccionar todos los n-gons de un mesh:
1. Selecciona un n-gon manualmente
2. `Shift + G > Polygon Sides > Greater Than 4`
→ Todos los n-gons quedan seleccionados

---

## Transformaciones en Edit Mode

Las mismas teclas que en Object Mode (`G`, `R`, `S`) aplican, pero ahora
afectan solo a los elementos seleccionados, no al objeto completo.

**Ejemplo:** mover solo los vértices superiores de un cubo:
1. `Tab` → Edit Mode, Face Select (`3`)
2. Click en la cara superior → seleccionada (naranja)
3. `G Z 1 Enter` → mueve esa cara 1 unidad arriba

El resultado: el cubo se convierte en un cuboide alargado, con el origin
del objeto todavía en el centro original.

---

## Proporcional Editing

`O` — activa Proportional Editing. Las transformaciones afectan a los vértices
cercanos al elemento seleccionado con una influencia que decae con la distancia.

`Scroll wheel` (durante la transformación) — ajusta el radio de influencia.

Útil para crear deformaciones suaves (ondas, superficies orgánicas) sin tener
que seleccionar muchos vértices manualmente.

---

## Checklist de Verificación

- [ ] Puedo cambiar entre los 3 modos de selección sin pensar
- [ ] Sé seleccionar un edge loop completo con `Alt + Click`
- [ ] Sé seleccionar todos los n-gons de un mesh con `Shift + G`
- [ ] Puedo mover, rotar y escalar elementos en Edit Mode con restricción de ejes
- [ ] Entiendo la diferencia entre transformar en Object Mode vs Edit Mode
