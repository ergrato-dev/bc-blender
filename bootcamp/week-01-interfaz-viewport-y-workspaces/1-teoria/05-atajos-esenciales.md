# Atajos Esenciales de Blender 5

## Objetivos

- Memorizar los atajos de selección, transformación y modos
- Ejecutar operaciones básicas sin usar los menús
- Entender la lógica detrás del sistema de atajos de Blender

---

## La Lógica del Sistema de Atajos

Blender tiene una característica única: los atajos son **sensibles al contexto**.
El mismo atajo puede hacer cosas diferentes según:

- En qué área esté el mouse (viewport, outliner, properties...)
- En qué modo estés (Object Mode, Edit Mode...)
- Qué tipo de objeto esté seleccionado

Esta es exactamente la lógica que usarás desde Python para saber qué
operador (`bpy.ops.*`) está disponible en cada contexto.

---

## Selección

| Atajo | Acción |
|-------|--------|
| `Click izquierdo` | Seleccionar objeto |
| `Shift + Click` | Añadir/quitar de la selección |
| `A` | Seleccionar todo / deseleccionar todo |
| `Alt + A` | Deseleccionar todo |
| `B` | Box select (dibuja un rectángulo de selección) |
| `C` | Circle select (pincel de selección circular) |
| `Ctrl + Click` | Lasso select |
| `Ctrl + I` | Invertir selección |
| `Click derecho` | Menú contextual (opciones del objeto) |

---

## Transformaciones

Las tres transformaciones básicas son `G` (Grab/Move), `R` (Rotate), `S` (Scale).
Todas siguen el mismo patrón:

```
Atajo → confirmación automática con movimiento del mouse
       → Click izquierdo para confirmar
       → Escape o Click derecho para cancelar
```

### Restricción de ejes

Después de `G`, `R` o `S`, presiona una letra de eje para restringir la transformación:

| Atajo | Acción |
|-------|--------|
| `G` | Mover libremente |
| `G X` | Mover solo en X (World Space) |
| `G Y` | Mover solo en Y |
| `G Z` | Mover solo en Z |
| `G XX` | Mover en X Local Space del objeto |
| `G Shift+X` | Mover en el plano YZ (todos los ejes excepto X) |

El mismo patrón aplica para `R` y `S`.

### Entrada numérica

Después de activar una transformación, puedes escribir un número:

```
G Z 2       → mover 2 unidades en Z
R Y 45      → rotar 45° en Y
S 0.5       → escalar al 50%
S X 2       → escalar x2 solo en X
```

### Tabla de transformaciones

| Atajo | Acción |
|-------|--------|
| `G` | Grab — mover |
| `R` | Rotate — rotar |
| `S` | Scale — escalar |
| `Alt + G` | Resetear posición al origin |
| `Alt + R` | Resetear rotación a 0° |
| `Alt + S` | Resetear escala a 1 |

---

## Añadir y Eliminar Objetos

| Atajo | Acción |
|-------|--------|
| `Shift + A` | Menú Add — añadir objeto en la posición del cursor 3D |
| `X` o `Delete` | Eliminar objeto seleccionado (pide confirmación) |
| `Ctrl + Z` | Undo |
| `Ctrl + Shift + Z` | Redo |

---

## Modos del Viewport

| Atajo | Acción |
|-------|--------|
| `Tab` | Alternar Object Mode / Edit Mode |
| `Ctrl + Tab` | Menú de modos (Sculpt, Vertex Paint, etc.) |
| `1` (en Edit Mode) | Vertex select |
| `2` (en Edit Mode) | Edge select |
| `3` (en Edit Mode) | Face select |

---

## Visibilidad

| Atajo | Acción |
|-------|--------|
| `H` | Hide — ocultar seleccionado |
| `Alt + H` | Unhide All — mostrar todo lo oculto |
| `Shift + H` | Hide Unselected — ocultar todo excepto selección |
| `M` | Move to Collection — mover a colección |
| `/` (Numpad) | Local View — aislar el objeto seleccionado |

---

## Viewport Shading

| Atajo | Acción |
|-------|--------|
| `Alt + Z` | Alternar Wireframe / Solid |
| `Z` | Menú radial de shading modes |

---

## Herramientas Frecuentes

| Atajo | Acción |
|-------|--------|
| `F3` | Buscar cualquier comando o operador |
| `F12` | Render |
| `F11` | Ver último render |
| `Ctrl + S` | Guardar archivo |
| `Ctrl + Shift + S` | Guardar como |
| `N` | Toggle Sidebar |
| `T` | Toggle Toolbar |
| `.` (Numpad) | Frame selected |
| `Home` | Frame all |
| `Ctrl + Space` | Maximizar área (toggle) |

---

## Duplicar Objetos

| Atajo | Acción |
|-------|--------|
| `Shift + D` | Duplicate — duplica y entra en modo grab |
| `Alt + D` | Linked Duplicate — duplica compartiendo el mismo mesh |

> `Alt + D` (Linked Duplicate) crea una copia que comparte los datos del mesh.
> Si editas el mesh de uno, todos los linked duplicates cambian.
> Muy útil para instancing — lo usarás mucho desde Python.

---

## Snap

El snap permite mover objetos alineados a la cuadrícula, a otros objetos, a vértices, etc.

| Atajo | Acción |
|-------|--------|
| `Ctrl` (al transformar) | Activar snap temporal |
| `Shift + Tab` | Toggle snap permanente |

En el header del viewport hay un imán que activa/desactiva el snap y un selector del tipo.

---

## El Menú de Búsqueda: tu Salvavidas

Si no recuerdas un atajo, `F3` abre el buscador de comandos.
Escribe cualquier parte del nombre de la operación y aparecerá la lista.

Este buscador también es útil para descubrir qué `bpy.ops.*` corresponde
a cada operación de Blender: simplemente ejecuta la operación desde el buscador
y mira el **Info Editor** (o la consola) para ver qué operador se llamó.

---

## Checklist de Verificación

- [ ] Puedo seleccionar, deseleccionar y usar box select sin pensar
- [ ] Domino `G`, `R`, `S` con restricción de ejes y entrada numérica
- [ ] Sé añadir primitivos con `Shift + A` y eliminar con `X`
- [ ] Puedo ocultar y mostrar objetos con `H` / `Alt + H`
- [ ] Uso `F3` cuando no recuerdo un atajo
- [ ] Sé la diferencia entre `Shift + D` y `Alt + D`
