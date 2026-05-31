# Starter — Ejercicio 02

## Archivo requerido: `escena-topologia.blend`

## Cómo crear el starter (3 min)

1. Abre Blender, elimina el cubo default
2. `Shift + A > Mesh > UV Sphere` → posiciona en (-5, 0, 0)
3. `Shift + A > Mesh > Cylinder` → posiciona en (0, 0, 0), vertices: 16
4. **Mesh con topología problemática** — crea manualmente:
   - `Shift + A > Mesh > Cube` → posiciona en (5, 0, 0)
   - Entra en Edit Mode (`Tab`)
   - Selecciona la cara superior
   - `I 0.3` → inset
   - `E Z 0.5` → extrude
   - Selecciona un vértice del borde superior y muévelo: `G Z 0.8`
   - Esto crea un vértice "suelto" que rompe la topología
   - `Alt + N > Flip` en algunas caras para crear normals invertidos
5. Guarda como `escena-topologia.blend`

## Alternativa rápida

Usa cualquier mesh importado de CAD o un modelo descargado de internet que tenga
topología sin limpiar — es más realista para el ejercicio.
