# Starter — Proyecto Semana 01

## Archivo de inicio

Este proyecto **no requiere un `.blend` previo** — el estudiante lo construye
desde cero siguiendo las instrucciones del proyecto.

## Punto de partida

1. Abre Blender
2. Cierra el splash screen
3. Guarda inmediatamente como `mi-primera-escena-bc.blend` en esta carpeta con `Ctrl + S`

## Estado inicial esperado

La escena default de Blender:
- Cubo en el origen (0, 0, 0)
- Area Light en (4.08, 1.01, 5.90)
- Camera en (7.36, -6.93, 4.96)

El estudiante elimina el cubo y construye su propia escena desde instrucciones.

## Snippet de verificación final

Cuando el proyecto esté completo, el estudiante puede abrir la Python Console
(workspace Scripting) y ejecutar esto para verificar su escena:

```python
import bpy

scene = bpy.context.scene
objects = [o for o in scene.objects if o.type == 'MESH']

print(f"Objetos de malla en la escena: {len(objects)}")
for obj in objects:
    loc = obj.location
    print(f"  {obj.name}: ({loc.x:.2f}, {loc.y:.2f}, {loc.z:.2f})")
```

Salida esperada: al menos 4 objetos con posiciones distintas.
