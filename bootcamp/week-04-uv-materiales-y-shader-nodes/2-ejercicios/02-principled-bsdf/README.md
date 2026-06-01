# Ejercicio 02: Principled BSDF — Materiales PBR

**Duración estimada:** 50 minutos
**Entregable:** 3 capturas en Material Preview

---

## Qué vas a practicar

- Crear materiales con el Principled BSDF ajustando valores PBR reales
- Ver la diferencia entre metal, plástico y vidrio
- Configurar iluminación básica con HDRI

---

## Preparación

Añade un HDRI para tener iluminación de referencia:
`World Properties > Surface > Color > Environment Texture`
→ Carga cualquier HDRI de Poly Haven o el incluido en Blender.

Activa **Material Preview** en el viewport.

---

## Material 1: Plástico Rojo Mate (12 min)

1. `Shift+A > Mesh > UV Sphere`
2. Material Properties → New
3. En el Shader Editor, ajusta el Principled BSDF:
   - Base Color: rojo `(0.8, 0.05, 0.05, 1)`
   - Metallic: 0
   - Roughness: 0.75
4. Observa el resultado en Material Preview

Toma **captura 1**: esfera rojo mate.

---

## Material 2: Metal Cepillado (15 min)

1. `Shift+A > Mesh > Cylinder` (posiciona al lado de la esfera)
2. Material Properties → New → "Metal_Cepillado"
3. Principled BSDF:
   - Base Color: gris claro `(0.75, 0.75, 0.75, 1)`
   - Metallic: 1.0
   - Roughness: 0.3
4. Compara con la esfera roja — el cilindro refleja el entorno

Prueba cambiar Roughness entre 0.0 y 1.0 para ver el rango completo:
- 0.0 = espejo de acero
- 1.0 = metal completamente mate

Toma **captura 2**: cilindro metálico.

---

## Material 3: Vidrio (15 min)

1. `Shift+A > Mesh > Cube` (otro cubo)
2. Material Properties → New → "Vidrio"
3. Principled BSDF:
   - Base Color: blanco `(1, 1, 1, 1)`
   - Metallic: 0
   - Roughness: 0
   - Transmission Weight: 1.0
   - IOR: 1.45
4. En Material Settings → Blend Mode: **Alpha Blend** (para EEVEE)
5. Observa la refracción

Toma **captura 3**: cubo de vidrio.

---

## Paso 4: Script de creación desde bpy (8 min)

```python
import bpy

def crear_material_pbr(nombre, color, metallic, roughness):
    mat = bpy.data.materials.new(name=nombre)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs['Base Color'].default_value = (*color, 1.0)
    bsdf.inputs['Metallic'].default_value = metallic
    bsdf.inputs['Roughness'].default_value = roughness
    return mat

# Crear varios materiales de prueba
materiales = [
    ("BC_Plastico_Azul", (0.05, 0.2, 0.8), 0.0, 0.6),
    ("BC_Cobre",         (0.95, 0.64, 0.54), 1.0, 0.2),
    ("BC_Goma_Negra",    (0.02, 0.02, 0.02), 0.0, 0.9),
]

for nombre, color, met, rough in materiales:
    mat = crear_material_pbr(nombre, color, met, rough)
    print(f"Creado: {mat.name}")
```

---

## Entregables

```
02-plastico-rojo-mate.png
02-metal-cepillado.png
02-vidrio-transparente.png
```
