# Proyecto Semana 04: Los Materiales del Dado BC

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## Descripción

Toma el dado modelado en la Semana 02 (o modela uno nuevo si no lo tienes),
haz el UV unwrap completo, asigna dos materiales PBR y renderiza con EEVEE Next.

Este proyecto une todos los temas de la semana: UV, material slots, Principled BSDF
y render engine.

**Tiempo estimado:** 1.5 horas

---

## Instrucciones

### 1. Preparar el dado

Abre `dado-bc.blend` de la Semana 02 (o modela un dado nuevo en 30 min).
El dado debe tener pips (puntos) hundidos como caras diferenciadas.

### 2. UV Unwrap

1. Edit Mode, Edge Select
2. Marca seams en las aristas de cada cara del dado (una por esquina de cubo)
3. `A` → `U > Unwrap`
4. Verifica en el UV Editor que las 6 caras sean islas rectangulares sin distorsión
5. `U > Pack Islands` con margin 0.02

### 3. Materiales

**Material 1: Cuerpo del dado (blanco/marfil)**
- Nombre: `Dado_Cuerpo`
- Base Color: `(0.95, 0.92, 0.88)` — blanco marfil
- Metallic: 0
- Roughness: 0.4 — plástico semibrilante
- Asignar a: todas las caras del cuerpo

**Material 2: Pips (negro)**
- Nombre: `Dado_Pips`
- Base Color: `(0.02, 0.02, 0.02)` — negro casi puro
- Metallic: 0
- Roughness: 0.6
- Asignar a: solo las caras interiores de los pips (en Edit Mode → Face Select → seleccionar las caras del pip → Assign)

### 4. Iluminación

- World Properties → Surface → Color → Environment Texture
- Carga un HDRI (o usa el color sólido gris oscuro si no tienes HDRI)
- Añade un Area Light posicionado sobre el dado

### 5. Render

1. Render Properties → Engine: EEVEE Next
2. Samples: 64
3. `F12` → render

### 6. Snippet de verificación

```python
import bpy

obj = bpy.context.active_object

print(f"Objeto: {obj.name}")
print(f"Material slots: {len(obj.material_slots)}")

for i, slot in enumerate(obj.material_slots):
    mat = slot.material
    if mat and mat.use_nodes:
        bsdf = mat.node_tree.nodes.get("Principled BSDF")
        if bsdf:
            color = bsdf.inputs['Base Color'].default_value
            rough = bsdf.inputs['Roughness'].default_value
            print(f"  [{i}] {mat.name}: color={tuple(round(c,2) for c in color[:3])}, roughness={rough:.2f}")

# Verificar UV
mesh = obj.data
has_uv = len(mesh.uv_layers) > 0
print(f"\nUV Map: {'Sí' if has_uv else 'No'}")
if has_uv:
    print(f"  Nombre: {mesh.uv_layers.active.name}")
```

---

## Entregables

```
dado-materiales.blend
dado-render-eevee.png          ← render F12 con EEVEE Next
dado-uv-editor.png             ← captura del UV Editor mostrando las islas
```
