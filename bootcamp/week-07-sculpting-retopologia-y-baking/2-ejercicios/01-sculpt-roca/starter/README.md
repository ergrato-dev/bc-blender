# Starter — Ejercicio 01: Sculpt de una Roca

## Punto de Partida

Escena en blanco. El ejercicio construye el sculpt desde cero.

Guarda el archivo como `roca-sculpt.blend` antes de empezar.

---

## Setup Rápido

```
Ctrl+N > General
  → Borrar el cubo default (X)
  → Shift+A > Mesh > UV Sphere (Segments: 12, Rings: 8)
  → Properties > Modifier > Add > Multiresolution
  → Subdivide × 3
  → Tab → Sculpt Mode
```

---

## Referencia de Brushes

| Brush | Atajo rápido | Efecto |
|-------|:------------:|--------|
| Clay Strips | — | Añade/quita arcilla en bandas |
| Smooth | `Shift` | Suaviza mientras mantienes Shift |
| Grab | `G` | Mueve la superficie sin deformar |
| Flatten | — | Aplana hacia un plano implícito |
| Crease | — | Surcos profundos / aristas con `Ctrl` |
| Draw Sharp | — | Grietas finas y precisas |
| Mask | `M` | Protege zonas del sculpt |

Invierte cualquier brush con `Ctrl`.
