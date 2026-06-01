# Recursos — Semana 04

## Documentación Oficial de Blender

- **UV Editor** — Referencia del editor de UV
  `https://docs.blender.org/manual/en/latest/editors/uv/index.html`

- **Principled BSDF** — Parámetros y ejemplos
  `https://docs.blender.org/manual/en/latest/render/shader_nodes/shader/principled.html`

- **Shader Nodes Reference** — Todos los nodos disponibles
  `https://docs.blender.org/manual/en/latest/render/shader_nodes/index.html`

- **EEVEE Next** — Configuración y limitaciones
  `https://docs.blender.org/manual/en/latest/render/eevee/index.html`

- **Cycles** — Parámetros de render
  `https://docs.blender.org/manual/en/latest/render/cycles/index.html`

## Atajos del UV Editor y Shader Editor

| Acción | Atajo |
|--------|-------|
| Marcar seam | Edit Mode → selecciona arista → `Ctrl+E > Mark Seam` |
| Limpiar seam | `Ctrl+E > Clear Seam` |
| Unwrap | Edit Mode → `A` → `U > Unwrap` |
| Smart UV Project | `U > Smart UV Project` |
| Pack Islands | UV Editor → `U > Pack Islands` |
| Add node (Shader Ed.) | `Shift+A` |
| Connect nodes | arrastra desde el socket |
| Frame nodes | selecciona nodos → `Ctrl+J` |
| Hide/show sockets | `H` sobre un nodo |

## Materiales desde bpy

```python
import bpy

# Crear material con nodos
mat = bpy.data.materials.new(name="BC_Plastic")
mat.use_nodes = True
nodes = mat.node_tree.nodes
links = mat.node_tree.links

# Limpiar nodos por defecto
nodes.clear()

# Añadir Principled BSDF
bsdf = nodes.new(type='ShaderNodeBsdfPrincipled')
bsdf.inputs['Base Color'].default_value = (0.9, 0.9, 0.9, 1.0)
bsdf.inputs['Roughness'].default_value = 0.4
bsdf.inputs['Metallic'].default_value = 0.0

# Añadir Material Output
output = nodes.new(type='ShaderNodeOutputMaterial')
output.location = (300, 0)

# Conectar
links.new(bsdf.outputs['BSDF'], output.inputs['Surface'])

# Asignar al objeto activo
obj = bpy.context.active_object
obj.data.materials.append(mat)
```

## Recursos Complementarios

- **Poliigon** — Texturas PBR gratuitas y de pago para practicar
- **ambientCG** — Texturas PBR completamente gratuitas (CC0)
  `https://ambientcg.com`
- **Poly Haven** — Texturas, HDRIs y modelos CC0
  `https://polyhaven.com`
- **Blender Guru — PBR Materials Explained** (YouTube)
