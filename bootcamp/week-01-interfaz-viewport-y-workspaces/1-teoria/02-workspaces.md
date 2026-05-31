# Workspaces de Blender 5

## Objetivos

- Entender qué es un workspace y por qué existen
- Conocer cada workspace por defecto y para qué lo usa un artista
- Saber cambiar entre workspaces y crear uno personalizado

---

## ¿Qué es un Workspace?

Un workspace es una **disposición guardada de áreas y editores** optimizada para una
tarea específica. Blender incluye workspaces por defecto, pero cada uno es completamente
personalizable.

Los workspaces se muestran como **tabs en la Topbar** (barra superior). Puedes tener
tantos como necesites y cada proyecto puede tener los suyos.

![Workspaces de Blender 5](../0-assets/02-workspaces.svg)

---

## Workspaces por Defecto

Blender 5 incluye estos workspaces por defecto:

### Layout

**El workspace de inicio.** Vista general de la escena con el 3D Viewport principal,
Outliner, Properties y Timeline.

Lo usa el artista para:
- Mover, rotar y escalar objetos en la escena
- Organizar la jerarquía de la escena
- Hacer composición general de la escena

### Modeling

Orientado a **modelado de malla** (mesh modeling). El 3D Viewport ocupa casi toda la
pantalla y viene con el modo Edit activado por defecto.

Lo usa el artista para:
- Crear y editar la geometría 3D
- Trabajar con vértices, aristas y caras

### Sculpting

Viewport grande en **Sculpt Mode**. Incluye la paleta de pinceles y herramientas de
escultura. Suele usarse con una tableta gráfica.

Lo usa el artista para:
- Dar forma orgánica a personajes y superficies
- Añadir detalles de alta frecuencia (poros, arrugas)

### UV Editing

Vista dividida: 3D Viewport a la derecha, **UV Editor** a la izquierda. Permite ver
simultáneamente la malla 3D y sus coordenadas UV desplegadas.

Lo usa el artista para:
- Desplegar la malla en 2D (UV unwrapping)
- Editar las coordenadas UV antes de pintar texturas

### Texture Paint

Permite pintar texturas directamente sobre la malla 3D en el viewport. Incluye paleta
de colores, pinceles y ajustes de pintura.

Lo usa el artista para:
- Pintar colores y detalles directamente sobre el modelo
- Crear texturas de forma manual

### Shading

Vista dividida: 3D Viewport arriba (Material Preview), **Shader Editor** abajo.
Permite ver los materiales aplicados mientras se editan los nodos del shader.

Lo usa el artista para:
- Crear y editar materiales complejos con nodos
- Configurar PBR (Physically Based Rendering)

### Animation

Vista con Timeline ampliada, **Dope Sheet** y **Graph Editor**. Orientada a trabajo
con keyframes y curvas de animación.

Lo usa el artista para:
- Animar objetos y personajes
- Ajustar el timing de las animaciones

### Rendering

Viewport en modo **Rendered** para ver el resultado final en tiempo real.
Permite evaluar luces, materiales y composición antes del render definitivo.

### Compositing

**Node Editor** de composición. Permite combinar passes de render, aplicar corrección
de color y efectos en post-producción.

Lo usa el artista para:
- Combinar capas de render
- Color grading
- Añadir efectos visuales en 2D

### Geometry Nodes

Workspace dedicado al editor de **Geometry Nodes**, el sistema procedural de Blender
para modificar geometría con nodos visuales.

Lo usa el artista (o el TD) para:
- Crear efectos y modificadores procedurales
- Generar variaciones de assets automáticamente

### Scripting

El workspace del **Technical Director**. Incluye el **Text Editor** (donde se escribe
Python) y la **Python Console** (REPL interactiva).

Lo usarás intensivamente desde la Semana 09 en adelante.

---

## Cambiar Entre Workspaces

| Método | Cómo |
|--------|------|
| Click | Click en el tab del workspace en la Topbar |
| Atajo | `Ctrl + PageUp` / `Ctrl + PageDown` |

---

## Personalizar Workspaces

### Renombrar un workspace

Doble click en el tab del workspace → escribe el nuevo nombre → `Enter`.

### Crear un workspace nuevo

Click en el `+` al final de los tabs → elige "New Workspace" (en blanco) o
duplica uno existente.

### Eliminar un workspace

Click derecho en el tab → "Delete Workspace".

### Guardar workspaces

Los workspaces se guardan con el archivo `.blend`. Si quieres que sean el default
en todos tus proyectos, guárdalos en el **Startup File**:
`File > Defaults > Save Startup File`.

---

## Para el TD: Workspaces por Script

Desde `bpy`, los workspaces son accesibles como:

```python
# Listar todos los workspaces
for ws in bpy.data.workspaces:
    print(ws.name)

# Cambiar al workspace de Scripting
bpy.context.window.workspace = bpy.data.workspaces['Scripting']
```

Esto lo verás en profundidad en la Fase 2. Por ahora, solo ten presente que los
workspaces son datos accesibles desde Python.

---

## Checklist de Verificación

- [ ] Puedo navegar entre los 10+ workspaces por defecto sin perderte
- [ ] Identifico qué workspace usaría un artista para modelar, animar, crear materiales
- [ ] Sé crear un workspace nuevo y renombrarlo
- [ ] Entiendo que el workspace "Scripting" es donde voy a trabajar desde la Semana 09
