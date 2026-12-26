# Proyecto — Semana 06: El Péndulo BC

> **Fase 1** — Ejercicio de artista (Blender UI, sin código Python requerido)
> Tiempo estimado: **1.5 horas**

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## Descripción

Anima un péndulo físicamente creíble usando todas las herramientas de animación
vistas en la semana:

1. **Keyframes** para definir las posiciones extremas del swing
2. **Graph Editor** para ajustar la FCurve y lograr movimiento sinusoidal real
3. **NLA Editor** para empaquetar la animación como Action reutilizable
4. **Driver** para controlar la amplitud del swing mediante una custom property

El resultado es un `.blend` que cualquier artista puede reusar: cambia un slider
y el péndulo oscila más o menos — sin tocar los keyframes.

---

## La Escena

```
         ●  ← Punto de pivot (Empty)
         |
         | ← Cilindro (el brazo del péndulo)
         |
        [●] ← Esfera (el peso)
═══════════════ ← Plano (techo/soporte)
```

### Objetos requeridos

| Objeto | Tipo | Propósito |
|--------|------|-----------|
| `Pendulum.Pivot` | Empty (Plain Axes) | Punto de rotación en el techo |
| `Pendulum.Arm` | Cilindro | Brazo visible del péndulo |
| `Pendulum.Weight` | UV Sphere | Peso al final del brazo |
| `Pendulum.Support` | Plano / Cubo | Estructura donde cuelga el pivot |

---

## Paso 1: Construir la Escena (15 min)

### 1.1 El pivot y el brazo

1. Añade un **Empty (Plain Axes)**: `Shift+A > Empty > Plain Axes`
   - Nombre: `Pendulum.Pivot`
   - Posición: `(0, 0, 3)` — en el techo

2. Añade un **Cylinder**: `Shift+A > Mesh > Cylinder`
   - Nombre: `Pendulum.Arm`
   - Dimensiones: radio=0.05, height=2.0
   - Posición: `(0, 0, 2)` — el centro del cilindro queda en medio del brazo
   - En **Edit Mode**, mueve todos los vértices `+Z 1` para que el extremo superior
     quede en el origin y el brazo cuelgue hacia abajo

3. **Parenta** `Pendulum.Arm` a `Pendulum.Pivot`:
   - Selecciona `Pendulum.Arm` → luego `Pendulum.Pivot` (último seleccionado = padre)
   - `Ctrl+P > Object (Keep Transform)`

### 1.2 El peso

4. Añade una **UV Sphere**: `Shift+A > Mesh > UV Sphere`
   - Nombre: `Pendulum.Weight`
   - Escala: `0.2`
   - Posición: `(0, 0, 1)` — al final del brazo
   - Parenta a `Pendulum.Arm` con `Ctrl+P > Object (Keep Transform)`

### 1.3 El soporte

5. Añade un **Cube** aplastado como techo:
   - Escala: `(1, 0.3, 0.1)`
   - Posición: `(0, 0, 3.1)`
   - Nombre: `Pendulum.Support`

---

## Paso 2: Keyframes de Rotación (20 min)

El péndulo oscila rotando el **Empty pivot** en el eje Y.

Configura la animación:
- FPS: 24
- Frame start: 1, Frame end: 120 (5 segundos)

Inserta keyframes en `Pendulum.Pivot` → `Rotation Y`:

| Frame | Rotation Y | Posición en el ciclo |
|:-----:|:----------:|----------------------|
| 1 | +30° | Extremo derecho |
| 13 | 0° | Centro (velocidad máxima) |
| 25 | −30° | Extremo izquierdo |
| 37 | 0° | Centro |
| 49 | +30° | Extremo derecho |

Para insertar: en el frame indicado → `G Y 30 Enter` (o escribe en el campo) → `I > Rotation`

Con estos 5 keyframes el péndulo completa un ciclo completo en 48 frames (2 segundos a 24fps).

---

## Paso 3: Ajustar la FCurve (20 min)

La FCurve de rotación automática (Bézier) no refleja físicamente cómo se mueve
un péndulo real. El péndulo real:
- **Desacelera** cerca de los extremos (casi se detiene)
- **Acelera** al pasar por el centro (velocidad máxima)

Este patrón se llama **ease in/out acentuado** — más extremo que el Bézier por defecto.

### Ajuste manual en el Graph Editor

1. Selecciona `Pendulum.Pivot` → abre el Graph Editor
2. Filtra para ver solo `rotation_euler[1]` (Rotation Y)
3. Selecciona los keyframes de los **extremos** (frames 1, 25, 49):
   - `V > Vector` → los handles quedan lineales, la curva se aplana en los extremos
4. Selecciona los keyframes del **centro** (frames 13, 37):
   - `V > Auto` → handles suaves en el paso por cero

**Resultado esperado:** la curva de rotación tiene forma de sinusoide natural —
plana en los extremos, inclinada en el centro.

---

## Paso 4: Empaquetar como Action (10 min)

1. Con `Pendulum.Pivot` seleccionado, abre el **Dope Sheet** → modo **Action Editor**
2. Haz click en el nombre de la action → renómbrala `pendulum_swing`
3. Activa el botón **F** (Fake User) para proteger la Action

### Pasar al NLA Editor

1. Cambia el editor a **NLA Editor**
2. La action `pendulum_swing` aparece en amarillo (action activa)
3. Click en **Push Down** (▼ junto al nombre)
4. La action se convierte en un **NLA Strip**
5. En el panel N del strip: establece **Repeat: 2.5** para cubrir los 120 frames

---

## Paso 5: Driver de Amplitud (25 min)

Un driver vinculará la rotación del pivot a una custom property `amplitude` del
mismo objeto. Cambiando `amplitude` (0.0 → 1.0), el swing va de 0° a 60°.

### 5.1 Crear la Custom Property

1. Selecciona `Pendulum.Pivot`
2. En **Object Properties** (icono de cuadrado naranja) → scroll hasta abajo → **Custom Properties**
3. Click en **New** → crea una propiedad:
   - Name: `amplitude`
   - Default: `0.5`
   - Min: `0.0`
   - Max: `1.0`

### 5.2 Añadir el Driver

1. En el **Graph Editor**, cambia el modo a **Drivers**
2. Click derecho sobre la FCurve de `rotation_euler[1]` → **Add Driver**

O desde el viewport:
1. Click derecho sobre el campo **Rotation Y** en el panel N del viewport
2. **Add Driver**

### 5.3 Configurar el Driver

En el **Driver Editor** (Graph Editor → modo Drivers):

1. Driver Type: **Scripted Expression**
2. Expression: `amplitude * 0.5236` (0.5236 = π/6 ≈ 30° en radianes, con amplitude=1 da 30°)

   > Más preciso: `amplitude * radians(30)` donde `radians` es una variable especial.
   > En Blender, usa directamente: `amplitude * 0.5236`

3. En **Variables** → click **New**:
   - Name: `amplitude`
   - Type: `Single Property`
   - Object: `Pendulum.Pivot`
   - Data Path: `["amplitude"]` (la custom property)

4. Verifica: cambia el valor de `amplitude` en Object Properties → el péndulo debe
   cambiar de amplitud en tiempo real.

---

## Paso 6: Exportar Video (10 min)

1. En **Output Properties**:
   - Resolución: 1280×720
   - FPS: 24
   - Output: `//renders/pendulo` (carpeta local)
   - Format: **FFmpeg Video** → Container: MPEG-4 → Codec: H.264

2. `Ctrl+F12` para renderizar la animación completa (120 frames)

O usa `Ctrl+Shift+F12` para preview (OpenGL render, más rápido).

---

## Entregables

```
pendulo-bc.blend                 ← escena completa con driver activo
renders/pendulo0001-0120.mp4     ← (o GIF de 3+ segundos)
captura-nla-strip.png            ← NLA Editor mostrando el strip pendulum_swing
captura-driver.png               ← Driver Editor mostrando la expresión
```

---

## Criterios de Éxito

| Criterio | Descripción |
|----------|-------------|
| ✅ Movimiento creíble | La FCurve tiene forma sinusoidal (no Bézier plano) |
| ✅ Action nombrada | La action se llama `pendulum_swing` con Fake User activo |
| ✅ NLA Strip activo | El strip aparece en el NLA Editor con Repeat ≥ 2 |
| ✅ Driver funcional | Cambiar `amplitude` modifica la amplitud del swing en tiempo real |
| ✅ Video entregado | 3+ segundos de animación renderizada o capturada |

---

## Desafío Extra (opcional)

Añade un segundo driver que controle la **velocidad** del swing:
- Custom property `speed` (0.5 → 2.0)
- Controla el `scale` del NLA Strip vía driver
- Con `speed=2.0` el péndulo oscila el doble de rápido

---

## Navegación

| [← Ver ejercicios](../2-ejercicios/) | [README de la semana](../README.md) |
|--------------------------------------|-------------------------------------|
