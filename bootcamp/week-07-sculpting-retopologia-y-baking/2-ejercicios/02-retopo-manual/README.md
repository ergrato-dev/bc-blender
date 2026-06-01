# Ejercicio 02: Retopología Manual

**Duración estimada:** 50 minutos
**Entregable:** captura del viewport con Wireframe Overlay mostrando la malla retopologizada sobre el sculpt

---

## Qué vas a practicar

- Configurar el entorno de retopología (snap, overlay, visibilidad)
- Construir una malla de quads partiendo de cero sobre el sculpt
- Usar `Ctrl+Click` y `F` para colocar y conectar vértices pegados a la superficie
- Verificar que la malla resultante no tiene n-gons ni vértices sueltos

---

## El Objetivo

Una malla low-poly de **300–500 quads** que siga la silueta de la roca del ejercicio anterior. No necesita capturar las grietas (eso lo hace el normal map en el ejercicio 03) — necesita capturar la **silueta y los planos principales**.

---

## Paso 1: Preparar el Entorno (5 min)

### Visibilidad del sculpt

Selecciona el sculpt (`roca-sculpt.blend`):
1. `Object Properties > Viewport Display > Display As > Wire`
   O activa **In Front** para verlo siempre por encima de todo

Alternativamente, en las propiedades del objeto:
- `Object Properties > Viewport Display > Show In Front` ✅

### Nuevo objeto de retopo

1. `Shift+A > Mesh > Plane`
2. Nombre: `roca_lowpoly`
3. Entra en **Edit Mode** (`Tab`)
4. Selecciona todo (`A`) → `X > Faces` — elimina la cara, deja solo el objeto vacío

Ahora tienes un objeto contenedor listo para construir la retopo.

---

## Paso 2: Activar Snap to Surface (3 min)

En el header del viewport:

1. Activa el **Magnet** (`Shift+Tab`)
2. Snap Element: **Face Project**
3. Activa **Project Individual Elements** (icono de puntos con flechas)

Verifica el snap: en Edit Mode del objeto `roca_lowpoly`, coloca el cursor sobre
el sculpt y haz `Ctrl+Click` — debe aparecer un vértice pegado a la superficie.

---

## Paso 3: Construir los Loops Principales (20 min)

La estrategia es construir **bandas horizontales** (como los paralelos de un globo
terráqueo) que rodeen la roca de arriba a abajo. Luego se conectan con aristas verticales.

### Loop base (ecuador)

1. `Ctrl+Click` en la zona media de la roca — coloca un vértice
2. `Ctrl+Click` en otro punto del ecuador → arista entre ambos con `F`
3. Continúa añadiendo vértices alrededor del ecuador:
   - Selecciona el vértice anterior → `Ctrl+Click` en el siguiente punto → `F`
4. Cuando tengas ~10–12 vértices rodeando la roca, cierra el loop:
   - Selecciona el último y el primero → `F`

> Cantidad de vértices por loop: suficientes para seguir la silueta sin loops
> rectos donde debería haber curva. 8–14 vértices por loop es razonable.

### Loops superior e inferior

Repite el proceso para un loop por encima del ecuador y uno por debajo.
Colócalos donde la silueta cambia de dirección (donde empieza a estrechar hacia arriba o hacia la base).

### Cerrar la parte superior

Para el "polo norte" de la roca (la protuberancia más alta):
- 4–6 vértices en el punto más alto
- Conectados con el loop superior mediante caras (`F` con 4 vértices seleccionados)

### Cerrar la base

La base de la roca es relativamente plana. Ciérrala con una cara simple o con un grid fill:
- Selecciona el loop inferior completo → `Alt+F` (fill) → luego `I` (inset) para subdividir

---

## Paso 4: Rellenar con Caras (15 min)

Entre los loops construidos en el paso anterior, rellena con quads:

### Crear caras entre dos loops

1. Selecciona 4 vértices: 2 del loop superior + 2 del loop inferior, adyacentes
2. `F` → crea una cara
3. Repite para toda la banda entre los dos loops

### Bridge Edge Loops (más rápido)

Si los dos loops tienen el mismo número de vértices:
1. Selecciona el loop superior completo (`Alt+Click` en una arista del loop)
2. `Shift` + selecciona el loop inferior
3. `Ctrl+B` no — usar: `Edge > Bridge Edge Loops` (menú Edge en el header)
   O `W > Bridge Edge Loops`

Resultado: toda la banda entre loops se rellena de golpe con quads.

---

## Paso 5: Ajustar y Limpiar (7 min)

### Revisar caras problemáticas

1. Activa `Overlay > Statistics` — verifica el conteo de polígonos (objetivo: 300–500)
2. Detecta n-gons: `Select > All by Trait > Faces by Sides > Greater than 4`
   - Si hay selección → subdividir esas caras con `Ctrl+T` (triangulate) o añadir vértices manualmente

### Revisar adherencia al sculpt

1. Activa `Overlay > Wireframe` en el viewport (ver ambas mallas)
2. Gira el viewport lentamente — la retopo no debe flotar separada del sculpt
3. Si hay zonas separadas: selecciona los vértices problemáticos → `G G` (edge slide) para reposicionarlos
   (con snap activo, se pegarán automáticamente)

### Normales

1. `Overlay > Face Orientation` — todas las caras deben ser azules (normales hacia afuera)
2. Si hay caras rojas: selecciónalas → `Mesh > Normals > Flip`

---

## Verificar con bpy

```python
import bpy
import bmesh

obj = bpy.data.objects.get("roca_lowpoly")
if not obj:
    print("ERROR: No se encuentra 'roca_lowpoly'")
else:
    bm = bmesh.new()
    bm.from_mesh(obj.data)

    total_faces = len(bm.faces)
    tris = sum(1 for f in bm.faces if len(f.verts) == 3)
    quads = sum(1 for f in bm.faces if len(f.verts) == 4)
    ngons = sum(1 for f in bm.faces if len(f.verts) > 4)

    print(f"Objeto: {obj.name}")
    print(f"Total caras: {total_faces}")
    print(f"  Triángulos: {tris}  {'⚠️' if tris > 0 else '✅'}")
    print(f"  Quads:      {quads}  ✅")
    print(f"  N-gons:     {ngons}  {'❌' if ngons > 0 else '✅'}")
    print(f"  Vértices:   {len(bm.verts)}")

    bm.free()
```

---

## Entregables

```
02-retopo-wireframe.png     ← viewport con Wireframe Overlay activo mostrando ambas mallas
02-retopo-solid.png         ← viewport en Solid mostrando solo el low-poly (sculpt oculto)
```
