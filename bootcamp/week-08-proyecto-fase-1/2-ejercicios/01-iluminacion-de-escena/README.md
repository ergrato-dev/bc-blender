# Ejercicio 01: Rig de Iluminación de 3 Puntos

**Duración estimada:** 30 minutos
**Entregable:** captura del viewport en modo Rendered mostrando las 3 luces diferenciadas sobre una esfera gris

---

## Qué vas a practicar

- Añadir y configurar Sun Lamp, Area Light y Point Light
- Distinguir el rol de key light, fill light y rim light
- Usar el viewport Rendered de EEVEE para evaluar la iluminación en tiempo real
- Ajustar Energy, Color y Rotation de cada fuente de luz

---

## El Objetivo

Una esfera gris neutra iluminada con 3 fuentes diferenciadas:

- **Key light** (Sun): dirección clara, sombras bien definidas
- **Fill light** (Area): reduce la dureza de las sombras sin eliminarlas
- **Rim light** (Point): silueta luminosa en el borde opuesto al key

La iluminación de 3 puntos es el punto de partida de cualquier escena real.

---

## Paso 1: Escena Base (3 min)

1. Nuevo archivo → modo **General**
2. Elimina el cubo default (`X`)
3. `Shift+A > Mesh > UV Sphere` — queda en el centro
4. `Shift+A > Mesh > Plane` → escala `S 5` → baja `G Z -1` (suelo)
5. Aplica un material gris neutro a la esfera:
   - `Properties > Material > New`
   - Principled BSDF: Base Color `#888888`, Roughness `0.8`, Metallic `0.0`
6. Cambia el viewport a **Rendered** (`Z > Rendered`)

---

## Paso 2: Key Light — Sun Lamp (8 min)

El key light es la fuente principal. Define la dirección de las sombras y
el carácter de la iluminación.

1. Elimina la luz default si existe (`X`)
2. `Shift+A > Light > Sun`
3. Nombre: `light_key`
4. En `Properties > Object > Transform > Rotation`:
   - X: `-35°` (inclina hacia abajo)
   - Y: `0°`
   - Z: `45°` (viene del frente-izquierda)
5. En `Properties > Light`:
   - Energy: `3.0`
   - Color: `#FFF8E0` (blanco cálido)
   - Angle: `2°` (luz más dura, sombras más definidas)

Observa en el viewport Rendered: la esfera debe tener una sombra clara y definida.

---

## Paso 3: Fill Light — Area Light (8 min)

El fill light rellena las zonas de sombra para que no sean completamente negras.
Debe ser más débil que el key y de color neutro o ligeramente frío.

1. `Shift+A > Light > Area`
2. Nombre: `light_fill`
3. Posición: opuesta al key — `G` para moverla al lado derecho-trasero, elevada
   - Posición aproximada: `(2.5, 2.5, 3.0)`
4. Orientación: apunta hacia la esfera
   - En Object Mode seleccionada: `Ctrl+Alt+Numpad0` no disponible — usa `R` para rotar
   - O: en `Properties > Object > Transform`, ajusta Rotation para que apunte al centro
5. En `Properties > Light`:
   - Energy: `20` (Area Lights necesitan valores más altos)
   - Color: `#D8E8FF` (ligeramente azul-frío)
   - Shape: Square, Size: `2.0m`

La sombra del key light debe suavizarse pero no desaparecer.

---

## Paso 4: Rim Light — Point Light (5 min)

El rim light crea un halo de luz en el borde del objeto, separándolo del fondo.
Va detrás del sujeto, opuesto a la cámara.

1. `Shift+A > Light > Point`
2. Nombre: `light_rim`
3. Posición detrás de la esfera: aproximadamente `(-1.5, -2.0, 1.5)`
4. En `Properties > Light`:
   - Energy: `40`
   - Color: `#FFFFFF` o ligeramente más cálido
   - Radius: `0.1m` (fuente pequeña = luz más dura)

El borde trasero de la esfera debe brillar más que el resto, creando separación visual.

---

## Paso 5: World y Ajuste Final (6 min)

El World (ambiente global) puede competir con las luces si está muy fuerte.

1. `Properties > World > Surface`
2. Color del fondo: `#1A1A1A` (oscuro, para que las luces dominen)
   - O usa Sky Texture con strength baja: `0.2`

Ajustes finales:
- Activa **Ambient Occlusion** en `Properties > Render > Ambient Occlusion` ✅
- Activa **Bloom** (opcional): `Properties > Render > Bloom`

---

## Verificar con bpy

```python
import bpy

for obj in bpy.data.objects:
    if obj.type == 'LIGHT':
        light = obj.data
        print(f"Luz: {obj.name:20s} | Tipo: {light.type:8s} | "
              f"Energy: {light.energy:.1f} | Color: {light.color[:]}")
```

Resultado esperado:
```
Luz: light_key           | Tipo: SUN      | Energy: 3.0  | Color: (1.0, 0.97, 0.88)
Luz: light_fill          | Tipo: AREA     | Energy: 20.0 | Color: (0.85, 0.91, 1.0)
Luz: light_rim           | Tipo: POINT    | Energy: 40.0 | Color: (1.0, 1.0, 1.0)
```

---

## Entregables

```
01-lighting-rendered.png    ← viewport Rendered con las 3 luces sobre la esfera
```

La esfera debe mostrar: iluminación lateral clara, sombra suavizada (no negra total),
y borde iluminado que la separa del fondo.
