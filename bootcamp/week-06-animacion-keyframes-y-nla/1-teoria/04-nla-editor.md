# NLA Editor

## Objetivos

- Entender la arquitectura del NLA Editor (tracks y strips)
- Convertir una Action en un NLA Strip
- Escalar, mezclar y repetir strips
- Combinar animaciones proceduralmente desde bpy

---

## ¿Qué es el NLA Editor?

El **Non-Linear Animation Editor** permite combinar múltiples Actions como
capas independientes — igual que capas de audio en un editor de video.

![NLA Editor: tracks, strips y blend types](../0-assets/03-nla-editor.svg)

Cada Action se convierte en un **NLA Strip** que puede:
- Escalarse en el tiempo (más rápido o más lento)
- Repetirse N veces
- Mezclarse con otros strips (blend in/out)
- Solaparse con otros strips con blend modes

---

## Arquitectura del NLA

```
Objeto
└── Animation Data
    ├── Action activa (la que se edita directamente)
    └── NLA Tracks (capas)
        ├── Track 1
        │   ├── Strip A (walk_cycle, frames 1-30, ×3 repeticiones)
        │   └── Strip B (jump_action, frames 90-110)
        └── Track 2
            └── Strip C (idle_breathing, frames 1-300, blend 0.3)
```

---

## Convertir una Action en NLA Strip

Con el objeto seleccionado en el NLA Editor:
1. El nombre de la Action activa aparece arriba (en amarillo)
2. Click en el botón de "Push Down" (flecha hacia abajo) junto al nombre
3. La Action se convierte en un Strip en el Track

**O:** en el NLA Editor, `Shift+A` → selecciona la Action que quieres añadir.

---

## Operaciones sobre Strips

| Atajo | Acción |
|-------|--------|
| `G` | Mover strip en el tiempo |
| `S` | Escalar strip (cambia la velocidad) |
| `Tab` | Entrar en edición del strip (como el Graph Editor) |
| `N` | Abrir panel lateral con propiedades del strip |
| `Shift+D` | Duplicar strip |
| `X` | Eliminar strip |
| `Ctrl+G` | Agrupar strips |

### Propiedades del strip (panel N)

| Propiedad | Descripción |
|-----------|-------------|
| **Action Start/End** | Qué parte de la Action usa el strip |
| **Strip Start/End** | Dónde está colocado en el tiempo |
| **Repeat** | Número de repeticiones del loop |
| **Scale** | Factor de escala del tiempo |
| **Blend In/Out** | Frames de fundido al entrar/salir |
| **Blend Type** | Cómo se mezcla con el strip de debajo |

---

## Blend Types

| Tipo | Comportamiento |
|------|---------------|
| **Replace** | El strip reemplaza completamente los valores de abajo |
| **Add** | Suma los valores al resultado de abajo |
| **Subtract** | Resta los valores al resultado |
| **Multiply** | Multiplica los valores |
| **Combine** | Modo inteligente que combina según el tipo de canal |

**Influence** (0-1): cuánto afecta el strip al resultado final.
0 = invisible, 1 = completamente activo.

---

## bpy — NLA API

```python
import bpy

obj = bpy.context.active_object

# Asegurarse de que tiene animation data
if not obj.animation_data:
    obj.animation_data_create()

anim = obj.animation_data

# Crear un NLA Track
track = anim.nla_tracks.new()
track.name = "Walk Cycle"

# Añadir la action como strip en el track
action = bpy.data.actions["walk_cycle"]
strip = track.strips.new(
    name="walk_strip",
    start=1,
    action=action
)
strip.repeat = 3.0       # repite 3 veces
strip.blend_type = 'REPLACE'
strip.influence = 1.0
strip.blend_in = 5       # fade in 5 frames
strip.blend_out = 5      # fade out 5 frames

# Escalar el strip (reproduce a la mitad de velocidad)
strip.scale = 2.0

# Listar todos los strips de un objeto
for track in anim.nla_tracks:
    print(f"\nTrack: {track.name}")
    for s in track.strips:
        print(f"  Strip: {s.name} | frames {s.frame_start:.0f}-{s.frame_end:.0f}")
        print(f"  Action: {s.action.name} | repeat: {s.repeat}")
```

---

## Checklist de Verificación

- [ ] Entiendo la diferencia entre una Action y un NLA Strip
- [ ] Sé convertir una Action activa en NLA Strip con "Push Down"
- [ ] Puedo escalar y repetir un strip desde el panel N
- [ ] Entiendo qué hace el Blend Type Add vs Replace
- [ ] Puedo crear tracks y strips programáticamente desde bpy
