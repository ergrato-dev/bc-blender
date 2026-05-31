# Ejercicio 01: Explorando la Interfaz de Blender

**Duración estimada:** 45 minutos  
**Entregable:** 3 capturas de pantalla anotadas

---

## Qué vas a practicar

- Identificar todas las áreas de la interfaz de Blender 5
- Interactuar con headers, toolbar y sidebar
- Explorar las pestañas de Properties
- Dividir áreas y cambiar editores

---

## Preparación

Abre Blender. Cuando aparezca el splash screen, haz click fuera de él para cerrarlo.
Asegúrate de estar en el workspace **Layout** (primer tab de la Topbar).

---

## Paso 1: Identifica las Áreas Principales (10 min)

Observa la pantalla de Blender y localiza estas áreas:

1. **3D Viewport** — el área grande del centro
2. **Outliner** — esquina superior derecha
3. **Properties** — panel derecho con iconos verticales
4. **Timeline** — barra inferior

Toma una **captura de pantalla** (`Print Screen` o herramienta de tu OS) y anótala
(con cualquier editor de imagen o de notas) marcando cada área con su nombre.

> Esta captura es tu **Entregable 1**.

---

## Paso 2: Explora el 3D Viewport (10 min)

Con el mouse sobre el 3D Viewport, realiza estas acciones una por una:

**En el header del viewport (barra superior):**
- Localiza el **selector de modo** (dice "Object Mode") — no lo cambies aún
- Encuentra los menús: Object, View, Select, Add
- Identifica los 4 iconos de shading (wireframe, solid, material preview, rendered)
- Haz click en cada icono de shading y observa cómo cambia la vista
- Vuelve a **Solid** (el tercero de izquierda a derecha)

**Toolbar y Sidebar:**
- Presiona `T` — el Toolbar aparece/desaparece a la izquierda
- Presiona `N` — el Sidebar aparece/desaparece a la derecha
- Deja ambos visibles

**En el Sidebar (panel N), pestaña "Item":**
- Observa los campos X, Y, Z de Location del cubo por defecto
- Son las coordenadas en World Space del origen del cubo

---

## Paso 3: Explora el Panel Properties (10 min)

Haz click en el objeto **cubo** en la escena (si no está seleccionado, haz click sobre él).

Ahora en el panel Properties (derecha), recorre las pestañas haciendo click en cada icono:

| Icono | Nombre | Qué ves |
|-------|--------|---------|
| Primer icono (cámara) | Render Properties | Motor de render, resolución |
| Icono de objeto | Object Properties | Posición, rotación, escala del cubo |
| Icono de llave inglesa | Modifier Properties | Lista vacía (sin modificadores) |
| Icono de material | Material Properties | Material por defecto del cubo |

Haz click en **Object Properties** (icono naranja de cuadrado con flecha).
Verás la sección **Transform** con los valores de Location, Rotation y Scale del cubo.

> Estos son exactamente los valores que leerás con `obj.location`, `obj.rotation_euler`
> y `obj.scale` cuando scripts con bpy.

---

## Paso 4: Divide un Área (15 min)

Vas a dividir el 3D Viewport en dos partes:

1. Mueve el mouse a la **esquina superior derecha** del 3D Viewport (justo donde termina
   el viewport y empieza el Outliner)
2. El cursor cambiará a una **cruz** `✛`
3. Haz click y arrastra hacia la **izquierda** — el viewport se divide en dos

Ahora tienes dos viewports. En el viewport de la derecha:

4. Haz click en el **selector de editor** (el ícono en la esquina del header, que muestra
   la cuadrícula del viewport)
5. Selecciona **Timeline** — el viewport derecho se convierte en Timeline

Toma una **captura de pantalla** de la interfaz dividida con el Timeline en el panel derecho.

> Esta captura es tu **Entregable 2**.

**Para unir las dos áreas de vuelta:**

6. Mueve el mouse a la misma esquina de división
7. El cursor vuelve a ser `✛`
8. Arrastra hacia la **derecha** (hacia el Timeline) — las áreas se unen

---

## Paso 5: Explora los Workspaces (5 min)

En la Topbar (barra superior), haz click en los tabs de workspace:

- **Modeling** → observa que el viewport ocupa más espacio
- **Shading** → observa el Shader Editor en la parte inferior
- **Scripting** → observa el Text Editor y la Python Console

Vuelve a **Layout** haciendo click en su tab.

Toma una **captura de pantalla** del workspace **Scripting** antes de volver.

> Esta captura es tu **Entregable 3**.

---

## Entregables

Guarda las 3 capturas con estos nombres:

```
01-ejercicio-areas-interfaz.png         ← Paso 1: áreas anotadas
02-ejercicio-interfaz-dividida.png      ← Paso 4: viewport dividido
03-ejercicio-workspace-scripting.png    ← Paso 5: workspace Scripting
```

---

## Reflexión

Antes de continuar, pregúntate:

- ¿Puedes identificar cada área sin consultar la teoría?
- ¿Sabes qué editor mostrar en cada área?
- ¿Qué pestaña de Properties usarías para cambiar el material de un objeto?
- ¿Qué pestaña usarías para añadir un modificador?
