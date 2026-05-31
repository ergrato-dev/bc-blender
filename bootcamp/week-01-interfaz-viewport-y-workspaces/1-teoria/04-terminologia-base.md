# Terminología Base del Entorno 3D

## Objetivos

- Dominar los conceptos fundamentales que usan los artistas 3D
- Entender la diferencia entre Object Mode y Edit Mode
- Comprender origin, pivot point y sistemas de coordenadas
- Conocer los modos de visualización del viewport

---

## La Jerarquía de Datos en Blender

Blender organiza todo en una jerarquía clara. Entenderla es fundamental para
scriptar con `bpy` más adelante:

```
Scene (Escena)
└── Collection (Colección)
    ├── Collection anidada
    │   └── Object (Objeto)
    └── Object (Objeto)
        └── Object Data (Mesh, Curve, Armature, etc.)
```

### Scene

El contenedor principal de todo. Un archivo `.blend` puede tener múltiples scenes.
En bpy: `bpy.context.scene`.

### Collection

Equivalente a una carpeta para organizar objetos. Los objetos pueden estar en
múltiples colecciones simultáneamente. En el Outliner se ven como carpetas.
En bpy: `bpy.data.collections`.

### Object

La unidad fundamental de trabajo. Tiene transformaciones (posición, rotación, escala)
y contiene un tipo de datos (mesh, curva, luz, cámara, etc.).
En bpy: `bpy.data.objects`.

---

## Tipos de Objetos

| Tipo | Descripción | Uso típico |
|------|-------------|-----------|
| **Mesh** | Geometría 3D (vértices, aristas, caras) | Modelos, entornos, personajes |
| **Curve** | Curvas NURBS o Bézier | Caminos, cables, fuentes de texto |
| **Surface** | Superficies NURBS | Modelado técnico |
| **Meta** | Objetos "blob" que se fusionan | Efectos especiales |
| **Text** | Texto 3D | Títulos, logos |
| **Volume** | Volúmenes VDB | Humo, fuego, nubes |
| **Grease Pencil** | Dibujo 2D en espacio 3D | Animación 2D, storyboard |
| **Armature** | Esqueleto (huesos) | Rigging de personajes |
| **Lattice** | Jaula de deformación | Deformar objetos complejos |
| **Empty** | Objeto sin geometría visible | Puntos de referencia, helpers |
| **Image** | Imagen de referencia | Referencias visuales |
| **Light** | Fuente de luz | Iluminación de la escena |
| **Light Probe** | Captura de iluminación | EEVEE — luces de entorno |
| **Camera** | Punto de vista de render | Render, animación |
| **Speaker** | Fuente de audio | Animación con audio |

---

## Object Mode vs Edit Mode

Esta es una de las distinciones más importantes en Blender:

### Object Mode

Modo por defecto. Manipulas **objetos completos**: mover, rotar, escalar.
Los cambios afectan a la **transformación** del objeto, no a su geometría.

```
Atajo para activar: Tab (alterna con Edit Mode)
                    Ctrl + Tab → menú de modos
```

### Edit Mode

Editas la **geometría interna** del objeto: vértices, aristas, caras.
Solo disponible para objetos que tienen geometría editable (mesh, curve, etc.).

```
Atajo para activar: Tab (estando en Object Mode)
```

En Edit Mode, tienes tres subselecciones:
- `1` — Vertex select (selección de vértices)
- `2` — Edge select (selección de aristas)
- `3` — Face select (selección de caras)

**Regla importante**: los artistas necesitan estar en el modo correcto para
cada operación. Desde Python (bpy), también necesitarás cambiar de modo
programáticamente con `bpy.ops.object.mode_set(mode='EDIT')`.

---

## Origin (Punto de Origen)

El **origin** (punto naranja) es el punto de referencia local del objeto.

- Las rotaciones giran **alrededor del origin**
- Los escalados se calculan **desde el origin**
- La posición del objeto en la escena es la posición de su **origin**

Un artista puede mover el origin sin mover la geometría (y viceversa).
En bpy: `obj.location` devuelve la posición del origin en World Space.

### Cambiar el Origin

`Right click en el objeto > Set Origin` → opciones:

| Opción | Resultado |
|--------|-----------|
| Origin to Geometry | Mueve el origin al centro geométrico del mesh |
| Origin to 3D Cursor | Mueve el origin donde esté el cursor 3D |
| Origin to Center of Mass | Mueve el origin al centro de masa real |
| Geometry to Origin | Mueve la geometría para que su centro quede en el origin |

---

## Pivot Point

El **pivot point** es el punto alrededor del cual se realizan las transformaciones
(rotar, escalar) cuando hay múltiples objetos seleccionados.

Selector en el header del viewport:

| Pivot | Comportamiento |
|-------|---------------|
| Bounding Box Center | Centro del bounding box de todos los seleccionados |
| 3D Cursor | El cursor 3D |
| Individual Origins | Cada objeto rota/escala desde su propio origin |
| Median Point | Punto medio entre todos los origins |
| Active Element | El origin del objeto activo (el último seleccionado) |

---

## World Space vs Local Space

### World Space (espacio global)

Sistema de coordenadas de la escena. El eje Z siempre apunta hacia arriba,
independientemente de la orientación de los objetos.
`obj.location` en bpy devuelve coordenadas en World Space.

### Local Space (espacio local)

Sistema de coordenadas relativo al origin del objeto.
Si un objeto está rotado 45°, su eje X local apunta en diagonal.

Puedes alternar entre ambos sistemas en las transformaciones del viewport con `G`, `R`, `S`
y luego presionando dos veces la tecla del eje (`XX`, `YY`, `ZZ` para Local Space).

---

## El Cursor 3D

El cursor 3D (la cruz roja/blanca) es un punto de referencia posicionable en la escena.
Se usa como:
- Punto de pivot para transformaciones
- Punto de origen para nuevos objetos (`Shift + A` coloca objetos en el cursor)
- Referencia para operaciones de snapping

| Acción | Atajo |
|--------|-------|
| Mover el cursor al click | `Shift + Click derecho` |
| Mover el cursor al origen | `Shift + C` |
| Mover el cursor al objeto seleccionado | `Object > Snap > Cursor to Selected` |

---

## Viewport Shading Modes

Los cuatro modos de visualización del viewport, de izquierda a derecha en el selector:

### Wireframe `Alt + Z`

Muestra solo las aristas de la geometría. Útil para:
- Ver topología completa incluyendo caras ocultas
- Seleccionar en modo transparente

### Solid

Vista sólida sin materiales. La más usada durante el modelado.
Permite ver la forma sin la distracción de colores y materiales.

### Material Preview

Renderiza los materiales usando un HDRI de iluminación de preview.
Útil para evaluar materiales y texturas sin hacer render completo.
Usa EEVEE (el motor en tiempo real).

### Rendered

Render en tiempo real completo. Muestra el resultado final con luces,
materiales y efectos. Puede usar EEVEE o Cycles según la configuración.

---

## Checklist de Verificación

- [ ] Entiendo la jerarquía: Scene → Collection → Object → Object Data
- [ ] Puedo cambiar entre Object Mode y Edit Mode
- [ ] En Edit Mode, sé cambiar entre vertex/edge/face select
- [ ] Entiendo qué es el origin y cómo afecta a las transformaciones
- [ ] Entiendo la diferencia entre World Space y Local Space
- [ ] Sé cambiar entre los 4 modos de shading del viewport
