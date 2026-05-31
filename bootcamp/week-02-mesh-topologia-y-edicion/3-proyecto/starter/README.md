# Starter — Proyecto Semana 02

## Archivo de inicio

No se requiere un `.blend` previo. El estudiante construye el dado desde cero:

1. Abre Blender
2. Guarda como `dado-bc.blend`
3. Sigue las instrucciones del proyecto

## Referencia visual

Un dado estándar de casino tiene:
- Bordes ligeramente redondeados
- Pips hundidos (no salientes)
- Caras opuestas que suman 7

## Verificación rápida de topología

```python
import bpy
mesh = bpy.context.active_object.data
ngons = [p for p in mesh.polygons if len(p.vertices) > 4]
print(f"N-gons: {len(ngons)}")  # debe ser 0
```
