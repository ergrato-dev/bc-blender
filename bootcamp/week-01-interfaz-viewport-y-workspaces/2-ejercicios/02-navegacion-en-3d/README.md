# Ejercicio 02: Navegación en el Viewport 3D

**Duración estimada:** 50 minutos  
**Entregable:** 4 capturas de pantalla (una por vista numpad)

---

## Qué vas a practicar

- Orbit, pan y zoom con el mouse
- Las 6 vistas ortogonales + cámara (numpad)
- Alternar proyección perspectiva / ortogonal
- Frame Selected y Frame All
- Activar Orbit Around Selection

---

## Preparación

Abre el archivo `starter/escena-navegacion.blend`.

> Si no tienes el archivo, consulta `starter/README.md` para crearlo manualmente.
> Toma menos de 2 minutos.

Deberías ver una escena con varios objetos distribuidos en la escena (cubo, esfera,
cilindro, un mono Suzanne y una luz).

---

## Paso 1: Los Tres Movimientos Básicos (10 min)

Con el mouse dentro del viewport, practica los tres movimientos fundamentales:

**Orbit:**
- Mantén presionado `MMB` (botón central / rueda) y arrastra
- Gira la vista en todas las direcciones
- Haz orbit hasta ver la escena desde abajo (objetos "colgando")

**Pan:**
- `Shift + MMB` y arrastra
- Desplaza la vista sin rotar
- Mueve la vista a la izquierda, derecha, arriba y abajo

**Zoom:**
- Usa la rueda del mouse para acercar y alejar
- Acércate hasta que el cubo ocupe toda la pantalla
- Aléjate hasta que todos los objetos sean puntos
- Vuelve a una vista cómoda con `Home`

> `Home` = **Frame All** — centra la vista para ver toda la escena.

---

## Paso 2: Vistas Numpad (15 min)

Visita cada vista ortogonal usando el numpad. En cada una, toma nota de
desde qué ángulo se ve la escena:

| Numpad | Vista | Lo que debes ver |
|:------:|-------|-----------------|
| `7` | Top | Vista superior — los objetos como siluetas desde arriba |
| `1` | Front | Vista frontal — objetos de frente |
| `3` | Right | Vista lateral — objetos desde la derecha |
| `Ctrl+7` | Bottom | Vista inferior |
| `Ctrl+1` | Back | Vista trasera |
| `Ctrl+3` | Left | Vista lateral izquierda |
| `0` | Camera | Vista desde la cámara de la escena |

Después de visitar cada vista, toma una captura de cada una **con proyección ortogonal**:

- Presiona `Numpad 5` para asegurarte de estar en **Ortho** (verás `[Ortho]` en la esquina)
- Captura la vista frontal, lateral, superior y cámara

> **Entregables 1-4**: capturas de Front, Right, Top y Camera views.

---

## Paso 3: Perspectiva vs Ortogonal (5 min)

1. Ve a la vista frontal: `Numpad 1`
2. Asegúrate de ver `[Ortho]` en la esquina superior izquierda del viewport
3. Presiona `Numpad 5` → ahora ves `[Persp]`
4. Observa cómo cambia la percepción de profundidad entre los objetos
5. Alterna varias veces (`Numpad 5`) para sentir la diferencia

**¿Cuándo usa cada uno un artista?**
- **Ortho** → modelado (para medir y alinear con precisión)
- **Persp** → evaluación de composición y proporciones

---

## Paso 4: Frame Selected vs Frame All (10 min)

1. Presiona `Home` para ver toda la escena
2. Haz click en el **mono Suzanne** para seleccionarlo
3. Presiona `Numpad .` (punto) → la vista se centra en Suzanne
4. Haz click en el **cubo**
5. Presiona `Numpad .` → la vista se centra en el cubo
6. Presiona `Home` → vuelves a ver toda la escena

**Prueba de "perderse":**
1. Presiona `G Z 50 Enter` para mover el cubo 50 unidades arriba
2. Presiona `MMB` y orbita — el cubo probablemente desaparece de la vista
3. Con el cubo seleccionado, presiona `Numpad .` → vuelve a verlo
4. Presiona `Ctrl + Z` para deshacer el movimiento

---

## Paso 5: Orbit Around Selection (5 min)

Por defecto, el orbit gira alrededor del centro de la escena (el origen mundial).
Vamos a activar que gire alrededor del objeto seleccionado:

1. Ve a `Edit > Preferences > Navigation`
2. Activa la opción **Orbit Around Selection**
3. Cierra Preferencias
4. Selecciona el mono Suzanne
5. Prueba a hacer orbit → ahora gira alrededor de Suzanne

> Esta preferencia se guarda con el startup file. Guárdala con
> `File > Defaults > Save Startup File` si quieres que persista.

---

## Paso 6: Sin Numpad (5 min)

Practica la navegación sin usar el numpad, usando el **Gizmo de ejes**
(esquina superior derecha del viewport):

- Haz click en el eje **Z** del gizmo → vista superior
- Haz click en el eje **X** del gizmo → vista lateral
- Haz click en el eje **Y** del gizmo → vista frontal
- Haz click en el centro del gizmo → alterna perspectiva/ortogonal

---

## Entregables

```
01-nav-vista-front.png      ← Vista frontal en Ortho (Numpad 1 + Numpad 5)
02-nav-vista-right.png      ← Vista lateral en Ortho (Numpad 3 + Numpad 5)
03-nav-vista-top.png        ← Vista superior en Ortho (Numpad 7 + Numpad 5)
04-nav-vista-camera.png     ← Vista de cámara (Numpad 0)
```

---

## Reflexión

- ¿Puedes ir a cualquier vista numpad sin pensar?
- ¿Cómo recuperas la escena cuando un objeto "desaparece" de la vista?
- ¿Cuándo usarías ortogonal vs perspectiva?
