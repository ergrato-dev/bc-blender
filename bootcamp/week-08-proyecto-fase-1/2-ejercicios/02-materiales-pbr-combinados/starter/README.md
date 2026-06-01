# Starter — Ejercicio 02: Materiales PBR Múltiples

## Punto de Partida

Escena en blanco. Guarda como `materiales-pbr.blend`.

```
Ctrl+N > General → elimina cubo
  → Cubo en    (-2, 0, 0)
  → Esfera en  ( 0, 0, 0)
  → Cilindro en ( 2, 0, 0) con escala Z 0.5
  → Sun Lamp, Energy 2.0, rotación (-35°, 0°, 45°)
  → Z > Rendered
```

---

## Valores de Referencia PBR

| Material | Metallic | Roughness | Notas |
|----------|:--------:|:---------:|-------|
| Piedra | 0.0 | 0.85–0.95 | Muy mate, sin reflejo |
| Metal pulido | 1.0 | 0.05–0.15 | Muy reflectivo |
| Metal oxidado | 0.9 | 0.65–0.80 | Reflejo difuso |
| Madera | 0.0 | 0.60–0.75 | Semi-mate |
| Piel | 0.0 | 0.40–0.55 | Subsurface Scattering para render físico |
| Plástico brillante | 0.0 | 0.10–0.25 | Especular alto, no metálico |

---

## Nodos Útiles para Variación Procedural

| Nodo | `Shift+A >` | Uso |
|------|-------------|-----|
| Noise Texture | Texture | Variación aleatoria de granos |
| Wave Texture | Texture | Vetas de madera, bandas |
| ColorRamp | Converter | Remapear valores a un rango de colores |
| MixRGB | Color | Mezclar dos colores con factor |
