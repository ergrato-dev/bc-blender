# Proyecto Semana 01: Mi Primera Escena BC

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## Descripción

Vas a construir una escena 3D desde cero que demuestre que dominas la interfaz,
la navegación y los atajos de Blender. No importa que sea "linda" — importa que
demuestre que sabes moverte en la herramienta que luego vas a scriptear.

**Tiempo estimado:** 1.5 horas

---

## Contexto

El estudio **BC** necesita incorporar nuevos miembros. La primera tarea siempre
es la misma: demostrar que puedes operar Blender antes de tocar una sola línea de Python.
Este proyecto es tu prueba de acceso.

---

## Instrucciones

### 1. Configura la escena

- Abre Blender con el startup file por defecto
- Elimina el cubo por defecto (`X > Delete`)
- Asegúrate de estar en el workspace **Layout**
- Guarda el archivo como `mi-primera-escena-bc.blend`

### 2. Construye la escena

Usando `Shift + A`, añade al menos estos objetos:

| Objeto | Posición sugerida | Transformación requerida |
|--------|-------------------|--------------------------|
| Cube | Origen (0, 0, 0) | Escala no uniforme (aplanado o alargado) |
| UV Sphere | (3, 0, 1) | Rotación en al menos un eje |
| Cylinder | (-3, 0, 0) | Escala diferente al default |
| Monkey (Suzanne) | (0, -4, 1.5) | Rotación en Z para mirar al frente |

> Puedes añadir más objetos y modificar las posiciones — son sugeridas, no obligatorias.

### 3. Posiciona usando múltiples vistas

Para cada objeto, usa al menos **dos vistas ortogonales distintas** para posicionarlo
con precisión:

- `Numpad 7` (Top) para alinear en X e Y
- `Numpad 1` (Front) para alinear en Z
- `Numpad 3` (Right) para ajuste lateral

### 4. Nombra los objetos

En el Outliner, renombra cada objeto con doble click sobre su nombre:

```
Cube      → BC_Cubo_Base
Sphere    → BC_Esfera_Protagonista
Cylinder  → BC_Cilindro_Soporte
Monkey    → BC_Suzanne_Mascota
```

### 5. Captura las evidencias

Toma 3 capturas de pantalla:

**Captura 1 — Vista superior (Ortho):** `Numpad 7` + `Numpad 5`
Muestra la distribución de todos los objetos desde arriba.

**Captura 2 — Vista perspectiva:**
Vista libre (orbit) que muestre la escena de forma atractiva.

**Captura 3 — Rendered viewport shading:**
Activa el modo Rendered (`Z > Rendered` o el icono en el viewport).
La escena iluminada con la luz por defecto.

### 6. Guarda

`Ctrl + S` para guardar el `.blend` final.

---

## Entregables

```
mi-primera-escena-bc.blend      ← archivo Blender
01-vista-top-ortho.png          ← captura Top + Ortho
02-vista-perspectiva.png        ← captura perspectiva libre
03-vista-rendered.png           ← captura Rendered shading
```

---

## Criterios de Éxito

| Criterio | Requerido |
|----------|:---------:|
| Archivo `.blend` abre sin errores | ✓ |
| Al menos 4 objetos primitivos distintos | ✓ |
| Ningún objeto en exactamente la misma posición | ✓ |
| Al menos un objeto con escala no uniforme | ✓ |
| Al menos un objeto con rotación | ✓ |
| Objetos renombrados con prefijo `BC_` en el Outliner | ✓ |
| Captura Top view en Ortho entregada | ✓ |
| Captura en Rendered viewport shading entregada | ✓ |

---

## Para el TD — Conexión con Python

Cuando completes este proyecto, abre la **Python Console** de Blender
(workspace Scripting → panel inferior) y ejecuta:

```python
import bpy

for obj in bpy.context.scene.objects:
    print(f"{obj.name}: {obj.location}")
```

Verás listados todos tus objetos con sus posiciones en World Space.
Acabas de leer la escena desde Python — eso es exactamente lo que harás
en la Semana 09, pero de forma estructurada y automatizada.

📁 [Ver starter](starter/README.md)
