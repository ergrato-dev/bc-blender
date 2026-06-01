# Retopología

## Objetivos

- Entender por qué la malla high-poly no es usable directamente en producción
- Distinguir buena de mala topología para animación y game engines
- Ejecutar el flujo de retopología manual con snap to surface
- Conocer el rol del Shrinkwrap modifier en el workflow

---

## ¿Por Qué Retopologizar?

Un sculpt de alta resolución puede tener millones de polígonos y topología
completamente irregular (resultado de Dyntopo o subdivisión uniforme).
Ese mesh **no sirve para producción** por tres razones:

| Problema | Consecuencia |
|----------|-------------|
| Demasiados polígonos | Imposible animar, renderizar o exportar a game engine |
| Sin edge loops definidos | La deformación con bones rompe la geometría |
| UVs impracticables | Imposible texturizar correctamente |

La **retopología** consiste en dibujar una nueva malla limpia *sobre* el sculpt,
con la topología correcta para el uso final.

![Pipeline de retopología: high-poly vs low-poly](../0-assets/02-retopo-workflow.svg)

---

## High-poly vs Low-poly

| | High-poly | Low-poly |
|-|:---------:|:--------:|
| Polígonos | 100,000–10M | 300–10,000 |
| Tipo | Cualquiera (tris, ngons) | Quads únicamente |
| Para qué | Capturar detalle | Animación, real-time, UV |
| Origen | Sculpt / scan | Retopología manual o automática |

---

## Principios de Buena Topología

### Quads únicamente

Los cuadriláteros (4 vértices) se subdividen limpiamente y se deforman
predeciblemente al animar. Los triángulos y n-gons crean artefactos visuales
en zonas de curvatura y con subdivision surface.

### Edge loops que siguen las formas

Los edge loops deben rodear las características importantes del modelo:

```
Cara humana:           Personaje de juego:
○ Loop alrededor       ○ Loops en rodillas,
  de cada ojo            codos, muñecas
○ Loop alrededor       ○ Flujo radial en
  de la boca             articulaciones
○ Loops de tensión     ○ Quads uniformes
  en mejillas            en zonas planas
```

### Densidad variable

Más polígonos donde hay más detalle o movimiento; menos donde la superficie
es plana y estática.

---

## Herramientas de Retopología en Blender

### Configuración inicial

1. **Objeto de referencia** (el sculpt): permanece en su capa, no se edita
2. **Objeto nuevo vacío** (la retopo): `Shift+A > Mesh > Plane` → elimina la cara
   en Edit Mode → queda solo el objeto contenedor

Para ver el sculpt a través de la retopo:
- Sculpt: `Object Properties > Viewport Display > Display As > Wire`
  o activa **In Front** para verlo siempre visible

### Snap to Surface

El snap hace que los nuevos vértices se peguen automáticamente a la superficie del sculpt:

1. Header del viewport → magnet icon → actívalo (`Shift+Tab`)
2. Snap Element: **Face Project**
3. Snap Target: **Closest**
4. Activa **Project Individual Elements** (snap continuo al mover)

Con esto, cada vértice que coloques o muevas se adhiere al sculpt.

### Añadir vértices manualmente

En Edit Mode del objeto de retopo, con el snap activo:

| Acción | Método |
|--------|--------|
| Crear vértice | `Ctrl+Click` en la superficie |
| Crear arista | Selecciona 2 vértices → `F` |
| Crear cara | Selecciona 4 vértices → `F` |
| Extrudir desde arista | Selecciona arista → `E` |
| Fill entre aristas | Selecciona aristas opuestas → `F` |

### Atajos clave en retopología

| Atajo | Acción |
|-------|--------|
| `Ctrl+R` | Loop cut (añade edge loop) |
| `Alt+Click arista` | Seleccionar edge loop completo |
| `G G` | Edge slide (deslizar arista) |
| `Ctrl+B` | Bevel (no es muy útil en retopo, pero disponible) |
| `I` | Inset face (subdividir cara hacia adentro) |
| `W` | Menú de herramientas (merge, bridge, etc.) |

---

## Shrinkwrap Modifier

Una alternativa más rápida al snap manual: aplica **Shrinkwrap** al objeto
de retopo para que *toda* la malla se proyecte sobre el sculpt automáticamente.

```
Properties > Modifier > Add > Shrinkwrap
  Target: [el sculpt]
  Wrap Method: Project
  Direction: Both
```

**Ventaja**: cada vez que mueves un vértice en Edit Mode, se reposiciona
automáticamente sobre el sculpt.

**Nota**: aplica el modifier al final, no antes. Mientras trabajas, lo mantienes
como modifier activo (no aplicado) para poder seguir ajustando la retopo.

---

## Retopología Automática

Blender tiene opciones automáticas cuando la retopo manual completa no es necesaria:

### Remesh Voxel

Genera una malla uniforme de quads basada en voxels:
```
Sculpt Mode header → Remesh → Voxel Size: 0.05m → Ctrl+R
```
Resultado: malla limpia pero sin edge loops dirigidos. Bueno para iteración rápida.

### Quad Remesher (add-on externo)

Add-on de terceros que genera retopo de alta calidad automáticamente.
No incluido en Blender, pero ampliamente usado en producción.

### RetopoFlow (add-on)

Add-on open-source específico para retopología manual asistida.
Incluye herramientas como Contours, Patches y Strokes para agilizar el proceso.

---

## Verificar la Topología

Usa el **Overlay > Statistics** (en el header del viewport) para ver el conteo:
- **Verts / Edges / Faces / Tris** del objeto activo

Para detectar problemas:

| Problema | Cómo detectarlo |
|----------|----------------|
| N-gons | `Select > All by Trait > Faces by Sides > Greater than 4` |
| Vértices sueltos | `Select > All by Trait > Non Manifold` |
| Normales invertidas | `Overlay > Face Orientation` (rojo = invertida) |

---

## Checklist de Verificación

- [ ] Entiendo por qué el sculpt high-poly necesita retopología
- [ ] Sé configurar Snap to Surface (Face Project) para retopo manual
- [ ] Puedo crear vértices, aristas y caras pegados al sculpt con `Ctrl+Click` y `F`
- [ ] Conozco el Shrinkwrap modifier y cuándo usarlo
- [ ] Sé detectar n-gons y vértices problemáticos con los filtros de selección
