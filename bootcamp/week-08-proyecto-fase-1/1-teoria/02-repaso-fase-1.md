# Repaso Fase 1 — Referencia Rápida

Hoja de consulta condensada de las semanas 01–07. Úsala si necesitas recordar
un concepto o atajo antes de ejecutar el proyecto.

---

## Semana 01 — Interfaz y Viewport

| Tarea | Cómo |
|-------|------|
| Cambiar modo del viewport | `Z` → wheel menu |
| Enfocar objeto seleccionado | `.` (numpad) |
| Render settings | `Properties > Render > Engine: EEVEE` |
| Resolución | `Properties > Output > Resolution: 1920×1080` |
| Sun Lamp rotation | `Properties > Object > Transform > Rotation` |
| Sky Texture | `Properties > World > Surface > Background > Sky Texture` |

---

## Semana 02 — Mesh y Edit Mode

| Tarea | Cómo |
|-------|------|
| Entrar/salir Edit Mode | `Tab` |
| Seleccionar todo / nada | `A` / `Alt+A` |
| Extrudir | `E` |
| Loop Cut | `Ctrl+R` → número de cortes → click |
| Verificar manifold | `Select > All by Trait > Non Manifold` |
| Normales orientación | `Overlay > Face Orientation` |

**Gotcha frecuente**: malla no-manifold (normales invertidas o faces dobles) impide baking correcto. Verificar siempre antes de subir a Sculpt Mode.

---

## Semana 03 — Modificadores

| Modifier | Uso principal |
|----------|--------------|
| **Bevel** | Redondeado de aristas. Weight > 0 en aristas seleccionadas → solo biselarlas |
| **Subdivision Surface** | Suavizado y añade detalle. Nivel 2 para producción |
| **Array** | Repetición lineal o radial. Offset > Object para curvas |
| **Mirror** | Simetría. Aplica antes de sculpt |
| **Shrinkwrap** | Proyectar vértices sobre otra superficie (retopología) |

**Orden de aplicación importa**: Bevel antes de Subdivision para mantener aristas afiladas.

---

## Semana 04 — UV, Materiales y Shader Nodes

### UV Unwrap rápido

```
Edit Mode → aristas de seam → Ctrl+E > Mark Seam
A (seleccionar todo) → U > Unwrap
UV Editor → UV > Pack Islands (Margin: 0.01)
```

**Verificar**: sin overlaps, islas dentro del cuadrado 0–1.

### Shader Nodes clave

| Nodo | Función |
|------|---------|
| **Principled BSDF** | Shader PBR todo-en-uno |
| **Image Texture** | Cargar textura externa. Color Space: Non-Color para datos |
| **Normal Map** | Conectar entre Image Texture y Principled BSDF: Normal |
| **Noise Texture** | Variación procedural para Roughness o Color |
| **ColorRamp** | Remapear valores (Noise → Roughness range) |

**Gotcha frecuente**: un Normal Map conectado sin el nodo intermediario `Normal Map`
da resultados incorrectos aunque visualmente parezca funcionar.

---

## Semana 07 — Sculpt, Retopo y Baking

### Pipeline en orden

```
1. Base mesh limpia (quads, manifold)
2. Add Modifier > Multiresolution → Subdivide × 3–4
3. Sculpt Mode → nivel 3 para formas, nivel 4 para detalle
4. Nuevo objeto para retopo → Snap Face Project → Ctrl+Click
5. UV Unwrap de la retopo SIN overlaps
6. Shader Editor: Image Texture node (sin conectar) → New → 1024×1024, Float
7. Render > Engine: Cycles
8. Bake > Normal > Tangent > Selected to Active > Extrusion 0.05
9. Image Editor > Save As → fragment_normal.png
10. Material: Image Texture (Non-Color) → Normal Map node → Principled: Normal
```

### Baking — errores comunes

| Síntoma | Solución |
|---------|---------|
| Manchas negras | Aumentar Extrusion a 0.1–0.15 |
| Normal map liso sin detalle | Verificar que highpoly es el objeto activo (contorno naranja) |
| Error "No active image found" | Seleccionar el nodo Image Texture en el Shader Editor |
| Normal map con colores extraños | Color Space = Non-Color en el nodo Image Texture |

---

## Atajos Críticos de Esta Semana

| Contexto | Atajo | Acción |
|----------|:-----:|--------|
| Cualquier modo | `Shift+A` | Añadir objeto |
| Object Mode | `Ctrl+A` | Aplicar transformaciones |
| Sculpt Mode | `F` | Ajustar radio del brush |
| Sculpt Mode | `Shift` | Smooth temporal |
| Edit Mode (retopo) | `Ctrl+Click` | Vértice pegado a superficie (snap activo) |
| Shader Editor | `Shift+A` | Añadir nodo |
| Render Properties | Bake button | Ejecutar bake (engine debe ser Cycles) |
