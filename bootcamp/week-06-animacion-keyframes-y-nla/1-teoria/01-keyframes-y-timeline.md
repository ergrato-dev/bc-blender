# Keyframes y Timeline

## Objetivos

- Entender qué es un keyframe y cómo funciona la interpolación automática
- Insertar, mover y eliminar keyframes en el Timeline
- Configurar FPS y rango de frames para un proyecto
- Insertar keyframes desde bpy

---

## ¿Qué es un Keyframe?

Un keyframe es un **fotograma donde se guarda el valor de una o más propiedades**.
Blender calcula automáticamente los valores intermedios entre dos keyframes
(proceso llamado **interpolación**).

![Keyframes en el Timeline: frames, playhead y keyframes](../0-assets/01-keyframes-timeline.svg)

En una animación simple de un objeto que se mueve de izquierda a derecha:
```
Frame 1:  objeto en X=0  ← keyframe
Frame 24: objeto en X=5  ← keyframe
Frames 2-23: Blender interpola automáticamente
```

---

## El Timeline

El Timeline (barra inferior por defecto) muestra:
- La **línea de tiempo** en frames
- Los **keyframes** del objeto seleccionado (diamantes amarillos)
- El **playhead** (línea azul vertical) = frame actual
- Los controles de **reproducción**

### Controles principales

| Elemento | Descripción |
|----------|-------------|
| Rango verde | Rango de frames del proyecto |
| Diamante amarillo | Keyframe |
| Diamante naranja | Keyframe seleccionado |
| Frame Start / End | Inicio y fin del rango de reproducción |

### Navegación

| Atajo | Acción |
|-------|--------|
| `←` / `→` | Frame anterior / siguiente |
| `↑` / `↓` | Keyframe anterior / siguiente del objeto activo |
| `Shift+←` | Ir al frame de inicio |
| `Shift+→` | Ir al frame de fin |
| `Space` | Play / Pause |
| `Alt+A` | Play desde el inicio |
| Click en la línea de tiempo | Ir al frame clickeado |

---

## Insertar Keyframes

### Desde el viewport

1. Ve al frame donde quieres el keyframe
2. Selecciona el objeto
3. Configura el valor de la propiedad (mueve, rota, escala)
4. `I` → menú de keyframe → elige qué guardar:
   - **Location** — solo posición
   - **Rotation** — solo rotación
   - **Scale** — solo escala
   - **LocRot** — posición + rotación
   - **LocRotScale** — todo
   - **Visual LocRotScale** — lo que se ve (incluyendo constraints)

### Desde el panel de propiedades

Hover sobre cualquier campo numérico → `I` → inserta keyframe de ese valor.
El campo se vuelve **amarillo** cuando tiene keyframe en el frame actual.

### Auto Keying

Activa el botón de grabación (círculo rojo en la Timeline):
Con Auto Keying activado, cualquier transformación crea un keyframe automáticamente.

---

## FPS y Rango del Proyecto

En **Output Properties** (icono de impresora):

```python
import bpy

scene = bpy.context.scene

# FPS
scene.render.fps = 24          # Cine
scene.render.fps = 30          # TV/Web
scene.render.fps = 60          # Juegos/alta fluidez

# Rango de frames
scene.frame_start = 1
scene.frame_end = 240          # 10 segundos a 24fps

# Frame actual
scene.frame_current = 12
```

---

## Keyframes desde bpy

```python
import bpy

obj = bpy.context.active_object
scene = bpy.context.scene

# Método 1: keyframe_insert (requiere estar en el frame correcto)
scene.frame_set(1)
obj.location.x = 0
obj.keyframe_insert(data_path="location", index=0, frame=1)

scene.frame_set(48)
obj.location.x = 5
obj.keyframe_insert(data_path="location", index=0, frame=48)

# index: 0=X, 1=Y, 2=Z, -1=todos los ejes

# Keyframe de rotación
scene.frame_set(24)
import math
obj.rotation_euler.z = math.radians(45)
obj.keyframe_insert(data_path="rotation_euler", index=2, frame=24)

# Eliminar keyframe
obj.keyframe_delete(data_path="location", index=0, frame=1)

# Insertar keyframe de una propiedad de material
mat = obj.data.materials[0]
bsdf = mat.node_tree.nodes.get("Principled BSDF")
bsdf.inputs['Roughness'].default_value = 0.1
bsdf.inputs['Roughness'].keyframe_insert("default_value", frame=1)
```

---

## Leer Keyframes Existentes

```python
action = obj.animation_data.action
if action:
    for fc in action.fcurves:
        print(f"\n{fc.data_path}[{fc.array_index}]:")
        for kp in fc.keyframe_points:
            print(f"  Frame {kp.co.x:.0f}: valor={kp.co.y:.3f}")
```

---

## Checklist de Verificación

- [ ] Sé insertar keyframes con `I` y elegir Location, Rotation o Scale
- [ ] Puedo mover el playhead con `←/→` y ver los valores interpolados
- [ ] Sé configurar FPS y rango de frames del proyecto
- [ ] Puedo insertar y leer keyframes desde bpy
- [ ] Entiendo qué es la interpolación automática entre keyframes
