# Ejercicio 01: UV Unwrapping

**Duración estimada:** 45 minutos
**Entregable:** 2 capturas del UV Editor

---

## Qué vas a practicar

- Marcar seams estratégicamente
- Hacer unwrap de un cubo y un objeto más complejo
- Evaluar distorsión y usar Pack Islands

---

## Paso 1: UV de un Cubo (15 min)

1. Cubo en el origen, Edit Mode, Edge Select
2. Marca seams en 7 aristas para que el cubo se despliegue en cruz:
   - 4 aristas verticales de las 4 caras laterales (menos una)
   - 2 aristas entre la tapa y los lados (top y bottom)
3. `A` para seleccionar todo → `U > Unwrap`
4. Abre el UV Editor (workspace UV Editing)

Verás el cubo desplegado en forma de cruz. Activa `Overlay > Stretching`:
- Azul uniforme = sin distorsión
- Rojo = alta distorsión

Toma **captura del UV Editor** con el cubo desplegado.

> **Entregable 1**: UV del cubo en forma de cruz.

---

## Paso 2: Smart UV Project en objeto complejo (15 min)

Añade un Monkey (Suzanne): `Shift+A > Mesh > Monkey`.

1. Edit Mode → `A` → `U > Smart UV Project`
2. Angle Limit: 66° (default)
3. Margin: 0.02
4. Observa las islas en el UV Editor — muchas islas pequeñas

Ahora compara con Unwrap manual:
1. `U > Unwrap` (sin seams) — observa la distorsión
2. Marca algunos seams en Suzanne (contorno de la cabeza, orejas) → `U > Unwrap`
3. Compara resultados

Toma **captura** de la Suzanne unwrapeada.

> **Entregable 2**: UV de Suzanne.

---

## Paso 3: Pack Islands (5 min)

Con el UV de Suzanne activo en el UV Editor:
`U > Pack Islands` (Margin: 0.02)

Observa cómo las islas se reordenan para usar mejor el espacio disponible.

---

## Paso 4: Verificar desde bpy (10 min)

```python
import bpy

obj = bpy.context.active_object
mesh = obj.data
uv_layer = mesh.uv_layers.active

# Contar loops con coordenadas UV fuera del 0-1 range
out_of_range = 0
for data in uv_layer.data:
    u, v = data.uv
    if not (0 <= u <= 1 and 0 <= v <= 1):
        out_of_range += 1

print(f"UV loops fuera del rango 0-1: {out_of_range}")
print(f"Total UV loops: {len(uv_layer.data)}")
```

---

## Entregables

```
01-uv-cubo-cruz.png
01-uv-suzanne.png
```
