# Ejercicio 02: Materiales PBR Múltiples en una Escena

**Duración estimada:** 30 minutos
**Entregable:** captura del Shader Editor + viewport Rendered con 3 materiales PBR distintos

---

## Qué vas a practicar

- Crear y asignar materiales PBR distintos a objetos diferentes
- Ajustar Base Color, Roughness y Metallic para diferenciar materiales visualmente
- Añadir variación procedural con Noise Texture conectado a Roughness
- Verificar que los materiales responden correctamente a la iluminación

---

## El Objetivo

Tres objetos en la misma escena con materiales claramente distintos:

| Objeto | Material | Characteristics |
|--------|----------|----------------|
| Cubo | Piedra | Roughness alta, color gris-beige, sin metallic |
| Esfera | Metal oxidado | Roughness media-alta, Metallic 0.9, color marrón-óxido |
| Cilindro | Madera | Roughness 0.7, sin metallic, color cálido, textura de veta |

---

## Paso 1: Escena Base (3 min)

1. Nuevo archivo → borra el cubo default
2. Añade los tres objetos en posiciones separadas:
   - Cubo: `Shift+A > Mesh > Cube` → posición `(-2, 0, 0)`
   - Esfera: `Shift+A > Mesh > UV Sphere` → posición `(0, 0, 0)`
   - Cilindro: `Shift+A > Mesh > Cylinder` → posición `(2, 0, 0)`, escala Z `0.5`
3. Añade una Sun Lamp con Energy `2.0` y rotación `(-35°, 0°, 45°)`
4. Viewport a **Rendered** o **Material Preview** (`Z`)

---

## Paso 2: Material de Piedra — Cubo (8 min)

Selecciona el cubo.

En `Properties > Material > New` → nombre: `mat_stone`

En el **Shader Editor**:

```
Principled BSDF:
  Base Color:  #5A5248  (gris oscuro cálido)
  Roughness:   0.88
  Metallic:    0.0
  Specular:    0.3

Añadir variación al Roughness:
  Shift+A > Texture > Noise Texture
    Scale: 8.0, Detail: 6.0, Roughness: 0.7
  → ColorRamp (mapear 0.0–1.0 a 0.75–0.95)
  → Principled BSDF: Roughness
```

La variación procedural hace que la piedra no sea perfectamente uniforme.

---

## Paso 3: Material de Metal Oxidado — Esfera (8 min)

Selecciona la esfera.

`Properties > Material > New` → nombre: `mat_oxidized_metal`

```
Principled BSDF:
  Base Color:  #6A3020  (marrón-óxido)
  Roughness:   0.72
  Metallic:    0.9

Añadir variación con Noise:
  Noise Texture (Scale: 5.0, Detail: 4.0)
  → ColorRamp
      Pos 0.0 → Color #3A1508 (óxido oscuro)
      Pos 1.0 → Color #8A4830 (óxido claro)
  → Principled BSDF: Base Color
```

Un metal altamente metallic con color y variación procedimental da sensación de metal usado.

---

## Paso 4: Material de Madera — Cilindro (8 min)

Selecciona el cilindro.

`Properties > Material > New` → nombre: `mat_wood`

```
Principled BSDF:
  Base Color:  #7A5030  (madera media)
  Roughness:   0.70
  Metallic:    0.0
  Sheen:       0.1      (suavidad superficial de la madera)

Veta de madera con Wave Texture:
  Shift+A > Texture > Wave Texture
    Type: Rings, Bands Direction: X
    Scale: 3.0, Distortion: 2.0, Detail Scale: 2.0
  → ColorRamp
      Pos 0.0 → #5A3820 (veta oscura)
      Pos 1.0 → #9A6840 (veta clara)
  → Principled BSDF: Base Color
```

---

## Paso 5: Verificación Visual (3 min)

Con la escena en modo Rendered:

1. Los tres objetos deben ser visualmente distintos a primera vista
2. La esfera debe tener reflexión metálica visible
3. La piedra debe tener superficie mate sin reflexión especular
4. La madera debe mostrar el patrón de veta

Si algún material no se diferencia suficientemente, ajusta el Roughness o el Base Color.

---

## Verificar con bpy

```python
import bpy

for obj in bpy.context.scene.objects:
    if obj.type == 'MESH' and obj.data.materials:
        mat = obj.data.materials[0]
        if mat and mat.use_nodes:
            bsdf = mat.node_tree.nodes.get("Principled BSDF")
            if bsdf:
                roughness = bsdf.inputs["Roughness"].default_value
                metallic  = bsdf.inputs["Metallic"].default_value
                print(f"{obj.name:12s} | {mat.name:25s} | "
                      f"Roughness: {roughness:.2f} | Metallic: {metallic:.2f}")
```

---

## Entregables

```
02-materials-shader-editor.png   ← Shader Editor mostrando el nodo tree del material de madera
02-materials-rendered.png        ← Viewport Rendered con los 3 objetos y sus materiales
```

Los tres materiales deben ser claramente identificables en el render.
