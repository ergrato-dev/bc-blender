# Sculpt Mode y Brushes

## Objetivos

- Entrar y salir del Sculpt Mode y entender en qué se diferencia del Edit Mode
- Controlar radio, fuerza y dirección de cualquier brush
- Conocer los 8 brushes más usados y cuándo aplicar cada uno
- Configurar Multiresolution y Dyntopo para escultura en alta resolución

---

## ¿Qué es el Sculpt Mode?

El Sculpt Mode trata la malla como **arcilla digital**: en lugar de seleccionar
vértices y moverlos uno a uno, deformas la superficie con pinceles (brushes)
que afectan a múltiples vértices a la vez.

![Brushes fundamentales: tipos, efectos y atajos](../0-assets/01-sculpt-brushes.svg)

| Modo | Trabaja con | Para qué |
|------|------------|---------|
| Edit Mode | Vértices, aristas, caras individuales | Topología, modelado técnico |
| Sculpt Mode | Superficie como volumen continuo | Formas orgánicas, detalles |

Para entrar: `Tab` (alterna) o el selector de modo en la cabecera.

---

## Control de Brushes

Todos los brushes comparten los mismos controles básicos:

| Control | Atajo | Descripción |
|---------|:-----:|-------------|
| Radio | `F` + arrastrar | Tamaño del área de influencia |
| Fuerza (Strength) | `Shift+F` + arrastrar | Intensidad del efecto por pasada |
| Suavizar | `Shift` + pintar | Activa Smooth temporalmente con cualquier brush |
| Invertir | `Ctrl` + pintar | Efecto contrario (hundir en vez de elevar) |
| Tamaño exacto | `F` → escribe número | Radio en píxeles |
| Ángulo de brush | `Ctrl+F` | Rota la textura del brush |

### Presión de tableta

Si usas tableta gráfica: activa **Pressure Sensitivity** en el header del Sculpt Mode
para que la presión del lápiz controle automáticamente el radio o la fuerza.

---

## Los 8 Brushes Fundamentales

### Clay Strips *(el más usado)*

Añade capas de arcilla con forma rectangular. Construye volumen rápidamente.
`Ctrl` → quita material.

**Cuándo usarlo:** fase inicial de construcción de formas, dar volumen a una zona.

---

### Smooth

Promedia las posiciones de los vértices vecinos. Suaviza irregularidades.

**Cuándo usarlo:** limpiar una zona después de añadir detalle. Atajo rápido: `Shift` con cualquier brush.

---

### Grab

Mueve un grupo de vértices como si agarraras la superficie con los dedos.
No deforma la forma, la *desplaza*.

**Cuándo usarlo:** ajustar la silueta general, mover una protuberancia entera.

---

### Inflate / Deflate

Expande la superficie hacia fuera a lo largo de las normales locales.
`Ctrl` → deflate (aplana hacia adentro).

**Cuándo usarlo:** hinchar zonas (labios, párpados), crear burbujas o bultos suaves.

---

### Crease

Crea aristas afiladas y surcos profundos. Similar a hundir con presión concentrada.
`Ctrl` → arruga invertida (cresta en lugar de surco).

**Cuándo usarlo:** arrugas, pliegues de ropa, cortes en roca.

---

### Flatten / Contrast

Aplana la superficie hacia un plano implícito calculado de los vértices vecinos.
`Ctrl` → Contrast (amplifica la diferencia, hace más pronunciado lo que ya existe).

**Cuándo usarlo:** aplanar un lado de una forma, crear superficies facetadas.

---

### Draw Sharp

Dibuja surcos finos con bordes afilados. Más preciso que Crease para líneas finas.

**Cuándo usarlo:** venas, nervaduras, grietas detalladas en roca.

---

### Mask

No modifica la geometría: *pinta* una máscara. Las zonas enmascaradas quedan
protegidas del resto de brushes.

| Acción | Atajo |
|--------|:-----:|
| Pintar máscara | `M` (brush) → arrastra |
| Invertir máscara | `Ctrl+I` |
| Borrar máscara | `Alt+M` |
| Suavizar máscara | `Shift` con Mask brush |
| Box Mask | `B` |

**Cuándo usarlo:** proteger una zona mientras trabajas otra (ej: esculpir la nariz
sin afectar los ojos).

---

## Simetría

El Sculpt Mode tiene simetría integrada. En el header del Sculpt Mode:

- **X Mirror**: refleja todo lo que haces en el eje X (útil para caras, cuerpos)
- **Y / Z**: otros ejes
- **Radial**: simetría rotacional (columnas, flores)

La simetría solo funciona si el origen del objeto está en el centro de simetría.

---

## Multiresolution Modifier

El **Multiresolution** es el workflow recomendado para sculpting profesional.
Permite tener distintos niveles de detalle en el mismo objeto:

```
Nivel 0 → 500 polígonos    (base mesh, para editar topología)
Nivel 1 → 2,000 polígonos  (formas grandes)
Nivel 2 → 8,000 polígonos  (formas medias)
Nivel 3 → 32,000 polígonos (detalles)
Nivel 4 → 128,000 polígonos (detalles finos)
```

### Configurar Multiresolution

1. En Edit Mode, asegúrate de tener una base mesh limpia (quads)
2. Agrega el modifier: `Properties > Modifier > Add > Multiresolution`
3. Click en **Subdivide** tantas veces como niveles quieras
4. Entra en Sculpt Mode
5. Usa el slider **Sculpt** para elegir en qué nivel trabajas

```
Sculpt:  ████████░░  nivel 3 de 4   ← nivel donde pintas los brushes
Preview: ████████████ nivel 4       ← nivel que se ve en viewport
Render:  ████████████ nivel 4       ← nivel en el render
```

**Consejo**: trabaja de mayor a menor resolución. Formas grandes en nivel 1,
detalles finos en nivel 3–4.

---

## Dyntopo (Dynamic Topology)

Dyntopo es una alternativa al Multiresolution: en lugar de subdividir uniformemente,
**añade polígonos donde los necesita** mientras esculpes.

Activar: en el header del Sculpt Mode → **Dyntopo** checkbox.

| Parámetro | Descripción |
|-----------|-------------|
| **Detail Size** | Tamaño de los polígonos nuevos (px relativos o mm) |
| **Relative Detail** | El detalle es relativo al zoom del viewport |
| **Constant Detail** | Tamaño fijo en unidades de la escena |
| **Brush Detail** | Solo subdivide bajo el brush activo |
| **Refine Method: Subdivide** | Solo añade polígonos, no elimina |
| **Refine Method: Collapse** | Solo elimina polígonos en zonas planas |
| **Refine Method: Subdivide Collapse** | Añade y elimina según necesidad |

### Dyntopo vs Multiresolution

| | Multiresolution | Dyntopo |
|-|:---:|:---:|
| Distribución de polígonos | Uniforme | Adaptativa |
| Compatible con Baking | ✅ | ⚠️ (necesita retopo) |
| Editar topología después | ✅ (nivel 0) | ❌ |
| Velocidad de sculpt | Predecible | Variable |
| Workflow recomendado para | Assets finales | Exploración rápida |

> **Para el pipeline high-to-low de esta semana**, usa **Multiresolution**.
> Dyntopo complica el baking directo.

---

## Remesh

Si la malla tiene topología irregular (Dyntopo, importada, escaneada),
usa **Remesh** para homogenizarla antes de subir de resolución:

En el header del Sculpt Mode → **Remesh** → ajusta **Voxel Size** → `Ctrl+R`

O desde el panel de propiedades: `Object Data > Remesh`.

---

## Checklist de Verificación

- [ ] Sé entrar al Sculpt Mode y controlar radio y fuerza de cualquier brush
- [ ] Conozco Clay Strips, Smooth, Grab, Inflate, Crease, Flatten, Draw Sharp y Mask
- [ ] Sé usar simetría X para esculpir objetos simétricos
- [ ] Puedo configurar Multiresolution con varios niveles y esculpir en cada uno
- [ ] Entiendo cuándo usar Multiresolution vs Dyntopo
