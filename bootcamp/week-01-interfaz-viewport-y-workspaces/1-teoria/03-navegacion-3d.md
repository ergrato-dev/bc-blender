# Navegación 3D en el Viewport

## Objetivos

- Dominar los tres movimientos básicos: orbit, pan, zoom
- Usar las vistas numpad para posicionamiento preciso
- Alternar entre proyección perspectiva y ortogonal
- Navegar escenas sin numpad (laptop)

---

## Los Tres Movimientos Fundamentales

Todo en la navegación 3D se reduce a tres movimientos. Márcalos como el ABC:

![Navegación en el viewport 3D](../0-assets/03-navegacion-viewport.svg)

### Orbit (rotar la vista)

Gira la cámara de visualización alrededor del punto de interés.

| Input | Acción |
|-------|--------|
| `MMB drag` | Orbit libre |
| `Numpad 4` / `Numpad 6` | Orbit horizontal 15° |
| `Numpad 8` / `Numpad 2` | Orbit vertical 15° |

> `MMB` = botón central del mouse (rueda presionada).

### Pan (desplazar la vista)

Mueve la cámara lateralmente sin rotar. Como deslizar un papel sobre la mesa.

| Input | Acción |
|-------|--------|
| `Shift + MMB drag` | Pan libre |
| `Shift + Numpad 4/6/8/2` | Pan en pasos |

### Zoom (acercar/alejar)

| Input | Acción |
|-------|--------|
| `Scroll wheel` | Zoom suave |
| `Ctrl + MMB drag` | Zoom continuo |
| `Numpad +` / `Numpad -` | Zoom en pasos |

---

## Vistas Predefinidas (Numpad)

Blender usa el numpad para acceder a vistas ortogonales y de cámara de forma instantánea.
Un artista salta constantemente entre estas vistas para posicionar objetos con precisión.

| Numpad | Vista | Descripción |
|:------:|-------|-------------|
| `1` | Front | Vista frontal (eje Y negativo) |
| `3` | Right | Vista lateral derecha (eje X positivo) |
| `7` | Top | Vista superior (eje Z positivo) |
| `Ctrl + 1` | Back | Vista trasera |
| `Ctrl + 3` | Left | Vista lateral izquierda |
| `Ctrl + 7` | Bottom | Vista inferior |
| `0` | Camera | Vista desde la cámara activa de la escena |
| `5` | Toggle | Alterna perspectiva/ortogonal |
| `.` | Frame Selected | Centra la vista en el objeto seleccionado |
| `Home` | Frame All | Centra la vista para ver toda la escena |

---

## Perspectiva vs Ortogonal

### Perspectiva

La vista normal con profundidad. Los objetos lejanos se ven más pequeños.
Útil para evaluar composición y proporciones generales.

### Ortogonal

Sin perspectiva — los objetos mantienen su tamaño real sin importar la distancia.
**Los artistas modelan casi siempre en ortogonal** porque permite ver y medir
dimensiones exactas.

Atajo: `Numpad 5` para alternar. El viewport muestra `[Ortho]` o `[Persp]`
en la esquina superior izquierda para indicar el modo activo.

---

## Frame: Centrar la Vista

Dos atajos esenciales que usarás docenas de veces por sesión:

| Atajo | Acción |
|-------|--------|
| `Numpad .` | Frame Selected — centra la vista en el objeto(s) seleccionado(s) |
| `Home` | Frame All — centra la vista para ver toda la escena |

Cuando te "pierdas" en el viewport (el objeto no aparece en pantalla), `Home`
siempre te trae de vuelta.

---

## Sin Numpad: Opciones para Laptop

Si no tienes teclado numérico:

**Opción 1 — Activar emulación de numpad:**
`Edit > Preferences > Input > Keyboard > Emulate Numpad`
Activa esta opción y los números `1-0` de la fila superior funcionan como el numpad.

**Opción 2 — Gizmo de navegación:**
Haz click en el gizmo de ejes (esquina superior derecha del viewport) para cambiar
de vista. Click en `X`, `Y`, `Z` del gizmo para ir a esa vista ortogonal.

**Opción 3 — Menú View:**
`View > Viewpoint` en el header del viewport tiene todos los accesos a vistas.

---

## Orbit Around Selection

Por defecto, el orbit gira alrededor del centro de la escena. Cuando trabajas con
un objeto en un extremo de la escena, esto es incómodo.

**Activar Orbit Around Selection:**
`Edit > Preferences > Navigation > Orbit Around Selection` ✓

Con esto activado, el orbit siempre gira alrededor del objeto que tengas seleccionado.
**Recomendado activarlo desde el inicio.**

---

## Walk / Fly Navigation

Para escenas grandes (arquitectura, entornos), Blender ofrece navegación tipo videojuego:

- `Shift + ~` (tilde) — activa Walk Navigation
- `WASD` para moverse, mouse para rotar la vista
- `Click` o `Enter` para confirmar la posición

---

## Checklist de Verificación

- [ ] Puedo hacer orbit, pan y zoom con el mouse sin pensar en los atajos
- [ ] Sé ir a la vista frontal, lateral, superior y cámara con el numpad
- [ ] Puedo alternar entre perspectiva y ortogonal
- [ ] Sé usar `Numpad .` para centrar la vista en un objeto
- [ ] Si me "pierdo" en el viewport, sé cómo volver a ver la escena
