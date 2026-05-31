# Interfaz y Áreas del Viewport

## Objetivos

- Identificar cada área de la interfaz de Blender 5
- Entender qué editor vive en cada área por defecto
- Aprender a redimensionar y dividir áreas

---

## La Filosofía de la Interfaz de Blender

Blender tiene una interfaz completamente modular: **toda la ventana es un mosaico de áreas**,
y cada área puede mostrar cualquier editor. No hay paneles flotantes ni ventanas separadas
(salvo excepciones como los renders). Todo convive en una sola ventana.

Esto es importante para un TD: cuando scriptes interfaces o automatices layouts, vas a
trabajar con este modelo de áreas y editores.

![Áreas de la interfaz de Blender](../0-assets/01-areas-interfaz.svg)

---

## Áreas Principales en el Workspace por Defecto

Cuando abres Blender por primera vez con el workspace **Layout**, ves estas áreas:

### 3D Viewport (centro, la más grande)

El corazón de Blender. Aquí vives el 90% del tiempo trabajando con la escena 3D.
Tiene su propio header en la parte superior con:

- **Selector de modo** — Object Mode, Edit Mode, Sculpt Mode, etc.
- **Menús de objeto** — Object, Mesh, Select, Add (varían según el modo)
- **Opciones de viewport** — overlays, shading, gizmos

En los laterales del viewport:

| Panel | Atajo | Contenido |
|-------|:-----:|-----------|
| Toolbar | `T` | Herramientas activas (Select, Move, Rotate, Scale, Transform...) |
| Sidebar / Properties Panel | `N` | Propiedades numéricas del objeto, opciones de vista, add-ons |

En la esquina superior derecha del viewport hay tres iconos:
- **Gizmo de ejes** — muestra orientación y permite hacer clic para cambiar vista
- **Opciones de viewport** — overlays, X-Ray
- **Selector de shading** — Wireframe / Solid / Material Preview / Rendered

### Outliner (esquina superior derecha)

Lista jerárquica de todo lo que existe en la escena: objetos, colecciones, materiales,
luces, cámaras. Es la "tabla de contenidos" de la escena.

Un artista lo usa constantemente para:
- Seleccionar objetos por nombre
- Organizar objetos en colecciones (carpetas)
- Controlar visibilidad (ojo, cámara, render)

### Properties (derecha, debajo del Outliner)

Panel con pestañas verticales de iconos. Cada pestaña muestra propiedades de un
aspecto distinto de la escena o el objeto seleccionado:

| Icono | Pestaña | Contenido |
|-------|---------|-----------|
| Render | Render Properties | Configuración del render (motor, resolución, FPS) |
| Output | Output Properties | Rutas de salida, formato de imagen/video |
| View Layer | View Layer Properties | Capas de render, passes |
| Scene | Scene Properties | Unidades, gravedad, configuración de escena |
| World | World Properties | Fondo, iluminación global (HDRI) |
| Object | Object Properties | Transformaciones, visibilidad, relaciones |
| Modifier | Modifier Properties | Stack de modificadores del objeto activo |
| Particles | Particle Properties | Sistemas de partículas |
| Physics | Physics Properties | Simulaciones (cloth, rigid body, fluid) |
| Object Data | Object Data Properties | Datos del mesh, curva, armadura (cambia según el tipo de objeto) |
| Material | Material Properties | Materiales y shaders del objeto activo |

### Timeline (inferior)

Barra de tiempo para animación. Muestra el frame actual, los keyframes del objeto
activo y los controles de reproducción.

---

## Cómo Manipular las Áreas

### Redimensionar un área

Arrastra el borde entre dos áreas.

### Dividir un área

Hover sobre la esquina de un área (el cursor cambia a una cruz) → arrastra hacia adentro
del área para dividirla horizontal o verticalmente.

### Unir dos áreas

Hover sobre la esquina → arrastra hacia el área vecina que quieres eliminar.

### Cambiar el editor de un área

Click en el **selector de editor** (icono en la esquina superior izquierda del header
de cada área) → elige el editor que quieres mostrar.

---

## La Barra Superior (Topbar)

En la parte más alta de la ventana de Blender hay una barra global con:

- **Menú Blender** — preferencias, configuración de tema
- **File, Edit, Render, Window, Help** — menús globales
- **Tabs de Workspace** — los workspaces activos (Layout, Modeling, Sculpting...)
- **Scene selector y Layer selector** (derecha)

---

## La Barra de Estado (Status Bar)

En la parte más baja de la ventana hay información contextual:

- **Izquierda**: atajos disponibles para el mouse en el contexto actual
- **Centro**: estadísticas de la escena (vértices, triángulos, objetos, memoria)
- **Derecha**: versión de Blender

---

## Checklist de Verificación

Antes de continuar, asegúrate de poder:

- [ ] Identificar el 3D Viewport, Outliner, Properties y Timeline sin ayuda
- [ ] Abrir y cerrar el Toolbar (`T`) y el Sidebar (`N`)
- [ ] Identificar la pestaña de Material Properties y Object Properties
- [ ] Dividir el viewport en dos áreas y unirlas de nuevo
- [ ] Cambiar el editor de un área de Timeline a Shader Editor
