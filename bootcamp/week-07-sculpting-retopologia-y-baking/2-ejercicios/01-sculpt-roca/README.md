# Ejercicio 01: Sculpt de una Roca

**Duración estimada:** 45 minutos
**Entregable:** captura del viewport con el sculpt terminado (silueta reconocible de roca)

---

## Qué vas a practicar

- Configurar Multiresolution para escultura en varios niveles
- Usar Clay Strips, Grab, Crease, Flatten y Smooth para construir forma orgánica
- Romper la simetría controladamente para que la roca no parezca artificial
- Usar la máscara para proteger zonas mientras trabajas otras

---

## El Objetivo

Una roca estilizada con estas características:

- Silueta irregular y asimétrica (no parece una esfera ni un cubo)
- Planos grandes con Clay Strips + zonas planas con Flatten
- Al menos 3 grietas o aristas definidas con Crease o Draw Sharp
- Base relativamente plana (la roca descansa en el suelo)

---

## Paso 1: La Base Mesh y Multiresolution (5 min)

1. Nuevo archivo → borra el cubo de default
2. `Shift+A > Mesh > UV Sphere`
   - Segments: 12, Rings: 8
   - Escala inicial: 1.0 (la ajustaremos después)
3. Añade el **Multiresolution modifier**:
   - `Properties > Modifier > Add > Multiresolution`
   - Click en **Subdivide** → 3 veces (quedas en nivel 3)
4. Entra en **Sculpt Mode** (`Tab`)
5. Verifica en el header que el nivel Sculpt esté en **3**

> El nivel 3 da ~8,000 polígonos — suficiente para las formas de esta roca.
> No subas a nivel 4 todavía; las formas grandes se construyen con baja resolución.

---

## Paso 2: Silueta Principal con Grab (10 min)

El primer paso es **romper la esfera** y darle una silueta de roca.
El brush **Grab** mueve grupos de vértices sin añadir ni quitar volumen.

Configura:
- Brush: **Grab**
- Radio: grande (~30% del tamaño del objeto en pantalla)
- Strength: 0.5

Operaciones:
1. Aplasta ligeramente el lado inferior → la roca tiene base plana
2. Empuja hacia afuera 2–3 protuberancias principales (como esquinas de roca)
3. Hunde ligeramente 1–2 zonas (concavidades)
4. Gira el viewport cada pocos movimientos — la silueta debe ser buena desde todos los ángulos

**Resultado esperado**: ya no parece una esfera. Tiene 3–4 protuberancias y una base.

---

## Paso 3: Volumen y Superficie con Clay Strips (15 min)

El **Clay Strips** añade capas de material como si fuera arcilla en bandas.
`Ctrl` + arrastrar lo quita.

Configura:
- Brush: **Clay Strips**
- Radio: mediano (~15% del objeto)
- Strength: 0.5

Operaciones:
1. **Añadir volumen** en las protuberancias: pasa el brush varias veces por encima
2. **Quitar material** (`Ctrl`) en las zonas de concavidad para profundizarlas
3. Crea 2–3 planos grandes y ligeramente curvados con pasadas largas y uniformes
4. Usa **Flatten** (brush `Flatten`) para aplanar algunas zonas y crear facetas:
   - Brush: Flatten, Radio: grande, Strength: 0.4
   - Pasa por zonas donde quieras una superficie más plana y angulada

> Las rocas reales tienen una mezcla de superficies curvas y planos angulados.
> Alterna Clay Strips (para forma) con Flatten (para facetas).

---

## Paso 4: Grietas y Aristas con Crease (8 min)

Las grietas dan carácter a la roca y son lo que distingue un sculpt bueno de uno genérico.

Configura:
- Brush: **Draw Sharp** (para líneas finas) o **Crease** (para surcos más anchos)
- Radio: pequeño (~5% del objeto)
- Strength: 0.6–0.8

Operaciones:
1. Dibuja 2–3 grietas principales que crucen las protuberancias — no deben ser perfectamente rectas
2. Añade algunas grietas secundarias más cortas y finas partiendo de las principales
3. Usa `Ctrl` + Crease para crear **aristas** (crestas en lugar de surcos) en los bordes entre planos

**Tip**: gira el objeto para ver si las grietas son coherentes en 3D — una grieta que
parece buena de frente puede verse extraña desde arriba.

---

## Paso 5: Refinado con Smooth (5 min)

- Brush: **Smooth** (o `Shift` con cualquier brush)
- Radio: mediano, Strength: 0.5–0.7

Operaciones:
1. Suaviza las transiciones bruscas que no son grietas intencionadas
2. Suaviza la base de la roca para que la transición al suelo sea natural
3. Deja las grietas y aristas tal como están — no las suavices

**No sobresuavices**: una roca demasiado lisa no parece roca.

---

## Paso 6: Subir a Nivel 4 para Micro-detalle (opcional, 5 min)

Si quieres añadir rugosidad de superficie:

1. Sube a nivel 4 en el header del Sculpt Mode
2. Brush: **Clay Strips** con radio muy pequeño y Strength baja (0.2)
3. Pasadas cortas y erráticas por las superficies principales
4. No añadas micro-detalle en las grietas — ya tienen definición suficiente

---

## Verificar con bpy

Con la roca seleccionada y en Object Mode, pega en la consola Python:

```python
import bpy

obj = bpy.context.active_object
print(f"Objeto: {obj.name}")
print(f"Tipo: {obj.type}")

# Verificar Multiresolution
multires = next((m for m in obj.modifiers if m.type == 'MULTIRES'), None)
if multires:
    print(f"Multiresolution: nivel render={multires.render_levels}, sculpt={multires.sculpt_levels}")
else:
    print("WARNING: Sin Multiresolution modifier")

# Contar polígonos en nivel actual
mesh = obj.data
print(f"Polígonos en mesh (nivel aplicado): {len(mesh.polygons):,}")
print(f"Vértices: {len(mesh.vertices):,}")
```

---

## Entregables

```
01-sculpt-viewport-front.png    ← vista frontal del sculpt
01-sculpt-viewport-top.png      ← vista superior (para verificar silueta)
```

La roca debe ser reconocible como tal desde ambas vistas.
