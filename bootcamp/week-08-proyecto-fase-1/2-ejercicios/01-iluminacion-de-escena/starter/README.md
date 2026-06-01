# Starter — Ejercicio 01: Rig de Iluminación

## Punto de Partida

Escena en blanco. Guarda el archivo como `lighting-rig.blend` antes de empezar.

```
Ctrl+N > General
  → Eliminar cubo default (X)
  → Shift+A > Mesh > UV Sphere  (sujeto de prueba)
  → Shift+A > Mesh > Plane → S 5 → G Z -1  (suelo)
  → Z > Rendered  (viewport mode)
```

---

## Referencia de Tipos de Luz

| Tipo | Cómo añadir | Simula |
|------|-------------|--------|
| Sun | `Shift+A > Light > Sun` | Sol, luz de ventana lejana |
| Area | `Shift+A > Light > Area` | Softbox, luz difusa grande |
| Point | `Shift+A > Light > Point` | Bombilla, vela |
| Spot | `Shift+A > Light > Spot` | Foco de teatro, linterna |

---

## Referencia de la Iluminación de 3 Puntos

```
             cámara

    fill ←         ← rim
         \           /
          \         /
           [esfera]
              ↑
             key
```

- **Key**: la más fuerte. Define la dirección de las sombras.
- **Fill**: 1/3 de la intensidad del key. Suaviza sin eliminar sombras.
- **Rim**: detrás del sujeto. Crea separación contra el fondo.
