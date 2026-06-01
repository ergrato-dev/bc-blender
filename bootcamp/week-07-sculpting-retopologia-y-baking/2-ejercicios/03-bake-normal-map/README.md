# Ejercicio 03: Bake de Normal Map y AO

**Duración estimada:** 40 minutos
**Entregable:** captura del Image Editor con el Normal Map generado + captura del viewport con el material aplicado

---

## Qué vas a practicar

- Hacer UV Unwrap del low-poly antes del bake
- Crear la imagen destino del bake en el Shader Editor
- Configurar Selected to Active con Extrusion correcta
- Bakear Normal Map (tangent space) y AO en Cycles
- Aplicar los mapas al material con el nodo Normal Map

---

## El Objetivo

Al final del ejercicio:
- El low-poly `roca_lowpoly` tiene UV Unwrap limpio (sin overlaps)
- Existe un `roca_normal.png` de 1024×1024 con el detalle del sculpt codificado
- Existe un `roca_ao.png` de 1024×1024 con las sombras de oclusión
- El material del low-poly usa ambos mapas y en EEVEE parece mucho más detallado

---

## Paso 1: UV Unwrap del Low-poly (10 min)

Selecciona `roca_lowpoly` → Edit Mode.

### Colocar seams

Los seams son las "costuras" donde se abre la malla para aplanarla. Para una roca,
el lugar menos visible suele ser la parte trasera inferior.

1. Selecciona aristas en la parte trasera/inferior de la roca
   (donde menos se verán las costuras en el resultado final)
2. `Ctrl+E > Mark Seam` — las aristas marcadas se vuelven rojas

Mínimo necesario: 1–2 seams que permitan abrir la malla sin demasiado estiramiento.

### Unwrap

1. Selecciona todo (`A`)
2. `U > Unwrap`
3. Abre el **UV Editor** (cambia un área a UV Editor o usa el workspace Shading)
4. Verifica:
   - Todas las islas están dentro del cuadrado 0–1
   - No hay islas solapadas (overlaps)
   - Las islas son proporcionales al tamaño de sus caras en 3D

Si hay estiramiento excesivo (islas muy elongadas):
- `U > Smart UV Project` (menos control, pero sin costuras visibles)
- O añadir más seams y re-hacer el unwrap

---

## Paso 2: Crear la Imagen Destino (5 min)

El bake necesita una imagen donde escribir. Créala en el **Shader Editor** del low-poly:

1. Selecciona `roca_lowpoly` → abre el **Shader Editor**
2. Asegúrate de que tiene un material (créalo si no tiene)
3. `Shift+A > Texture > Image Texture`
4. En el nodo Image Texture: click en **New**:
   - Name: `roca_normal`
   - Width: 1024, Height: 1024
   - Color: negro (`0,0,0,1`)
   - Float Buffer: ✅ (mayor precisión)
5. **No conectes** el nodo al shader — debe estar solo, seleccionado

Repite para AO:
- Mismo proceso → New → Name: `roca_ao` → las demás opciones iguales

> **Crítico**: el nodo Image Texture con la imagen correcta debe estar
> **seleccionado** (borde blanco) antes de ejecutar cada bake.

---

## Paso 3: Configurar el Bake (5 min)

Cambia el Render Engine a **Cycles**:
`Properties > Render > Render Engine: Cycles`

En **Render Properties → Bake**:

```
Bake Type: Normal
Space: Tangent
✅ Selected to Active
  Extrusion: 0.05
  Max Ray Distance: 0.1
Margin: 16 px
```

Ajusta **Extrusion** si hay problemas (ver paso 5).

---

## Paso 4: Ejecutar los Bakes (10 min)

### Bake del Normal Map

1. En el viewport: selecciona `roca_lowpoly` (`Click`)
2. `Shift+Click` en el sculpt `roca_sculpt` — el sculpt queda **activo** (contorno naranja)
3. En el Shader Editor del low-poly, selecciona el nodo con `roca_normal`
4. `Render Properties > Bake > Bake` — espera

Cuando termine, el Image Editor mostrará el normal map (azul/lila con variaciones).

5. **Guarda**: `Image Editor > Image > Save As > roca_normal.png`

### Bake del AO

1. Mantén la misma selección (low activo, sculpt seleccionado)
2. Cambia en Render Properties: **Bake Type: Ambient Occlusion**
3. Ajusta **Samples: 64** (en el panel Sampling del bake)
4. En el Shader Editor, selecciona el nodo con `roca_ao`
5. `Bake` — espera (suele tardar más que el Normal)
6. **Guarda**: `Image Editor > Image > Save As > roca_ao.png`

---

## Paso 5: Solucionar Problemas de Bake

### Manchas negras en el Normal Map

Causa: los rayos de bake no alcanzan el sculpt.
Solución: aumenta **Extrusion** a 0.1 o 0.15.

### Artefactos en zonas de seams del UV

Causa: **Margin** insuficiente.
Solución: aumenta Margin a 32 px y repite el bake.

### El Normal Map parece liso (sin detalle)

Causas posibles:
- ¿Está el sculpt seleccionado Y activo? (contorno naranja en el sculpt)
- ¿El Multiresolution del sculpt está en el nivel más alto?
- ¿La imagen `roca_normal` es la que está seleccionada en el nodo?

---

## Paso 6: Aplicar los Mapas al Material (10 min)

En el **Shader Editor** del `roca_lowpoly`, construye el material:

### Normal Map

```
Image Texture (roca_normal.png)
  Color Space: Non-Color          ← cambiar de sRGB a Non-Color
  └→ Normal Map (nodo: Shift+A > Vector > Normal Map)
        Space: Tangent
        Strength: 1.0
        └→ Principled BSDF: Normal
```

### AO sobre Base Color

```
Image Texture (roca_ao.png)
  Color Space: Non-Color
  └→ MixRGB
        Blend Type: Multiply
        Factor: 0.7
        Color1: ← Image Texture (color de roca, puedes usar color sólido por ahora)
        Color2: ← AO map
        └→ Principled BSDF: Base Color
```

### Verificar en EEVEE

1. Cambia el Render Engine a **EEVEE**
2. Viewport shading en **Rendered** o **Material Preview**
3. Oculta temporalmente el sculpt (`H`)
4. Gira el low-poly bajo una luz — el Normal Map debe reaccionar a la iluminación

**Resultado esperado**: el low-poly de 300–500 quads muestra grietas y rugosidad
que provienen del sculpt de alta resolución.

---

## Verificar con bpy

```python
import bpy

obj = bpy.data.objects.get("roca_lowpoly")
if not obj or not obj.data.materials:
    print("Sin objeto o sin material")
else:
    mat = obj.data.materials[0]
    nodes = mat.node_tree.nodes

    normal_map_node = next((n for n in nodes if n.type == 'NORMAL_MAP'), None)
    img_nodes = [n for n in nodes if n.type == 'TEX_IMAGE']

    print(f"Material: {mat.name}")
    print(f"Image Texture nodes: {len(img_nodes)}")
    for n in img_nodes:
        img = n.image
        cs = n.image.colorspace_settings.name if img else "—"
        print(f"  {img.name if img else 'vacío':30s} | Color Space: {cs}")

    print(f"Normal Map node: {'✅' if normal_map_node else '❌ falta'}")

    # Verificar UVs
    mesh = obj.data
    uv = mesh.uv_layers.active
    print(f"UV layer activo: {uv.name if uv else '❌ sin UVs'}")
```

---

## Entregables

```
03-normal-map.png          ← captura del Image Editor mostrando el Normal Map (azul/lila)
03-ao-map.png              ← captura del Image Editor mostrando el AO (blanco y negro)
03-material-eevee.png      ← captura del viewport con el low-poly y el Normal Map aplicado
```
