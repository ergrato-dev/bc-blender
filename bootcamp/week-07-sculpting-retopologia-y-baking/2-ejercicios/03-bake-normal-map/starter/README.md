# Starter — Ejercicio 03: Bake de Normal Map y AO

## Punto de Partida

Continúa desde `roca-retopo.blend` del ejercicio anterior.
Guarda como `roca-bake.blend`.

Necesitas tener en la escena:
- `roca_sculpt` — el sculpt high-poly con Multiresolution
- `roca_lowpoly` — la malla retopologizada del ejercicio 02

---

## Checklist Antes de Bakear

- [ ] `roca_lowpoly` tiene UV Unwrap (UV Editor → sin overlaps)
- [ ] Render Engine = Cycles
- [ ] `roca_lowpoly` tiene un material con un nodo `Image Texture` (imagen `roca_normal`, sin conectar)
- [ ] Selección: `roca_lowpoly` + `roca_sculpt` activo (contorno naranja)
- [ ] `Selected to Active` activado en Bake settings
- [ ] Extrusion: 0.05

---

## Orden de Operaciones

```
1. UV Unwrap del low-poly (si no está hecho)
2. Crear imagen "roca_normal" (1024×1024, Float, negra)
3. Seleccionar nodo roca_normal en Shader Editor
4. Cycles + Bake Type: Normal + Bake
5. Guardar roca_normal.png
6. Crear imagen "roca_ao" → seleccionarla → Bake Type: AO → Bake
7. Guardar roca_ao.png
8. Conectar Normal Map al material
9. Cambiar Color Space a Non-Color en ambas imágenes
```
