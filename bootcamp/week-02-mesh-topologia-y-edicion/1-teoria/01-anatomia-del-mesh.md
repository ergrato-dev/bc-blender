# Anatomía del Mesh

## Objetivos

- Identificar los tres elementos constitutivos de un mesh
- Entender cómo se relacionan vértices, aristas y caras
- Conocer cómo Blender almacena internamente un mesh (base para bpy)

---

## ¿Qué es un Mesh?

Un **mesh** (malla) es un objeto 3D compuesto por tres tipos de elementos geométricos
que se construyen entre sí:

![Anatomía del mesh: vértices, aristas, caras](../0-assets/01-anatomia-mesh.svg)

```
Vértices → Aristas → Caras
(puntos)   (líneas)  (superficies)
```

Sin vértices no hay aristas. Sin aristas no hay caras.

---

## Vértice (Vertex)

Un vértice es un **punto en el espacio 3D** definido por coordenadas X, Y, Z.

- Es el elemento más básico del mesh
- Por sí solo no tiene área ni volumen — solo posición
- En Blender aparece como un punto naranja cuando está seleccionado

**En bpy:**
```python
obj = bpy.context.active_object
mesh = obj.data

# Acceder a todos los vértices
for v in mesh.vertices:
    print(f"Vértice {v.index}: {v.co}")
    # v.co es un Vector(x, y, z) en Local Space

# Número total de vértices
print(f"Total vértices: {len(mesh.vertices)}")
```

---

## Arista (Edge)

Una arista es un **segmento que conecta exactamente dos vértices**.

- Cada arista tiene dos extremos (vértices)
- Forma los bordes de las caras
- Una arista puede pertenecer a ninguna cara (arista suelta), una cara (arista de borde) o dos caras (arista interior)

**En bpy:**
```python
for e in mesh.edges:
    v1_idx, v2_idx = e.vertices
    print(f"Arista {e.index}: {v1_idx} → {v2_idx}")
```

---

## Cara (Face / Polygon)

Una cara es una **superficie plana delimitada por tres o más aristas**.

| Tipo | Vértices | Nombre | Uso |
|------|:--------:|--------|-----|
| Triángulo | 3 | Tri | Game assets, render engines |
| Cuadrado | 4 | Quad | Producción 3D — el preferido |
| Polígono | 5+ | N-gon | Problemático — evitar |

Los **quads son el estándar de producción** porque:
- Subdividen de forma predecible
- Se deforman mejor en animación
- Los edge loops son continuos

**En bpy:**
```python
for p in mesh.polygons:
    print(f"Cara {p.index}: {list(p.vertices)} — normal: {p.normal}")
```

---

## La Cara Normal

Cada cara tiene asociado un **normal**: un vector perpendicular a su superficie
que indica hacia dónde "mira" la cara.

Los normals determinan:
- De qué lado de la cara entra la luz
- Cómo se calcula el shading
- Si la cara se ve o no desde cierto ángulo (back-face culling)

Un normal apuntando hacia afuera del objeto = cara visible.
Un normal apuntando hacia adentro = cara renderiza al revés.

Para visualizar los normals en Blender:
`Viewport Overlays > Geometry > Face Orientation`
Caras azules = normals hacia afuera ✓
Caras rojas = normals hacia adentro ✗

---

## Cómo Blender Almacena un Mesh

Esta es información clave para el TD — entender la estructura de datos del mesh
es fundamental para manipularlo desde Python:

```
Mesh
├── vertices[]     ← lista de Vector(x, y, z)
├── edges[]        ← lista de pares (v1_index, v2_index)
├── polygons[]     ← lista de índices de vértices por cara
├── loops[]        ← datos por vértice-en-cara (UVs, normals, etc.)
└── uv_layers[]    ← coordenadas UV por loop
```

El acceso directo a `mesh.vertices`, `mesh.edges` y `mesh.polygons` es lo que
usarás intensamente en la Semana 11 (BMesh API).

---

## Checklist de Verificación

- [ ] Puedo seleccionar vértices, aristas y caras por separado en Edit Mode
- [ ] Entiendo por qué los quads son preferidos sobre tris y n-gons
- [ ] Sé activar Face Orientation para ver los normals
- [ ] Entiendo que `mesh.vertices`, `mesh.edges` y `mesh.polygons` son las estructuras de datos en bpy
