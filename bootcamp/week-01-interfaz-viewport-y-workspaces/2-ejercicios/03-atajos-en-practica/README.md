# Ejercicio 03: Atajos Rápidos en Práctica

**Duración estimada:** 55 minutos  
**Entregable:** 1 captura final de la escena + archivo `.blend`

---

## Qué vas a practicar

- Selección: click, `A`, `B`, `C`, `Ctrl+I`
- Transformaciones: `G`, `R`, `S` con restricción de ejes y valores numéricos
- Añadir objetos: `Shift + A`
- Ocultar/mostrar: `H`, `Alt+H`
- Cambio de modo: `Tab`
- Buscar operaciones: `F3`

---

## Preparación

Abre el archivo `starter/escena-atajos.blend`.

> Si no tienes el archivo, consulta `starter/README.md`.

Deberías ver una escena con el cubo por defecto, una luz y una cámara.

---

## Paso 1: Selección (10 min)

**Click simple:**
- Haz click en el cubo → queda seleccionado (contorno naranja)
- Haz click en un área vacía → se deselecciona
- Con el cubo seleccionado, presiona `A` → selecciona todo (cubo + luz + cámara)
- Presiona `Alt + A` → deselecciona todo
- Presiona `A` → selecciona todo de nuevo

**Box select:**
- Presiona `Alt + A` para deseleccionar
- Presiona `B` → el cursor se convierte en una cruz
- Arrastra para dibujar un rectángulo sobre el cubo y la luz → quedan seleccionados
- Presiona `Escape` o `Click derecho` para cancelar el box select sin seleccionar

**Invertir selección:**
- Selecciona solo el cubo (click sobre él)
- Presiona `Ctrl + I` → ahora están seleccionados la luz y la cámara (todo excepto el cubo)
- Presiona `Alt + A` para deseleccionar

---

## Paso 2: Transformaciones con G, R, S (20 min)

Con el **cubo seleccionado**:

### Mover (G)

```
G → mueve libremente con el mouse → Click para confirmar
G Z → mueve solo en Z → escribe 2 → Enter    (sube 2 unidades)
G X → mueve en X → escribe -3 → Enter         (mueve -3 en X)
Alt + G                                         (resetea al origen)
```

Practica:
1. `G Z 2 Enter` — sube el cubo 2 unidades
2. `G X -3 Enter` — mueve 3 unidades a la izquierda
3. `Alt + G` — vuelve al origen

### Rotar (R)

```
R → rota libremente → Click para confirmar
R Z → rota en Z → escribe 45 → Enter    (45 grados)
R X → rota en X → escribe 30 → Enter
Alt + R                                   (resetea la rotación)
```

Practica:
1. `R Z 45 Enter` — rota 45° en Z
2. `R X 30 Enter` — rota 30° en X
3. Observa el resultado (cubo inclinado)
4. `Alt + R` — resetea la rotación

### Escalar (S)

```
S → escala uniformemente → Click para confirmar
S 2 → Enter                (escala x2 en todos los ejes)
S X 0.5 → Enter            (escala a la mitad solo en X)
Alt + S                     (resetea escala a 1)
```

Practica:
1. `S 2 Enter` — doble tamaño
2. `S X 0.5 Enter` — aplana en X (queda como losa)
3. `Alt + S` — vuelve a tamaño original

---

## Paso 3: Añadir Objetos (10 min)

**El cursor 3D determina dónde aparece el nuevo objeto.**

1. Asegúrate de que el cursor 3D esté en el origen: `Shift + C`
2. `Shift + A > Mesh > UV Sphere` — añade una esfera en el origen
3. `G X 4 Enter` — muévela 4 unidades a la derecha
4. `Shift + A > Mesh > Cylinder` — añade un cilindro en el cursor
5. `G X -4 Enter` — muévelo 4 unidades a la izquierda
6. `Shift + A > Mesh > Monkey` — añade Suzanne
7. `G Y 4 Enter`, `G Z 1 Enter` — posiciónala detrás y arriba

Ahora tienes 4 objetos de malla + luz + cámara.

**Eliminar un objeto:**
1. Selecciona el cilindro (click sobre él)
2. Presiona `X` → aparece un menú de confirmación → click en **Delete**
3. El cilindro desaparece

---

## Paso 4: Ocultar y Mostrar (5 min)

1. Selecciona la esfera
2. `H` → la esfera desaparece (oculta, pero sigue existiendo)
3. Selecciona el cubo
4. `Shift + H` → oculta todo **excepto** el cubo (solo el cubo es visible)
5. `Alt + H` → muestra todo lo oculto

---

## Paso 5: Cambiar Modos (5 min)

1. Selecciona el cubo
2. `Tab` → entras en **Edit Mode** (el cubo se vuelve naranja/negro)
3. En Edit Mode, presiona `1` → Vertex select (puntos)
4. Presiona `2` → Edge select (líneas)
5. Presiona `3` → Face select (caras)
6. Presiona `A` para seleccionar todos los vértices/aristas/caras
7. `Tab` → vuelves a Object Mode

---

## Paso 6: Buscar con F3 (5 min)

`F3` abre el buscador de comandos. Practica encontrar operaciones:

1. Presiona `F3` → escribe `shade smooth` → selecciona **Shade Smooth**
   (aplica smooth shading al cubo seleccionado)
2. `F3` → escribe `origin` → selecciona **Set Origin to Geometry**
3. `F3` → escribe `duplicate` → observa las opciones disponibles
4. `Escape` para cerrar sin ejecutar

> **Para el TD:** el Info Editor (o la consola de Python de Blender) muestra el
> operador `bpy.ops.*` de cada operación ejecutada. Después de usar `Shade Smooth`,
> busca en el Info Editor — verás `bpy.ops.object.shade_smooth()`.

---

## Armado Final: Composición Libre (5 min)

Usando todos los atajos aprendidos, organiza la escena a tu gusto:

- Al menos 3 objetos primitivos distintos en la escena
- Ningún objeto en el mismo punto (posicionados intencionalmente)
- Al menos uno con rotación aplicada
- Al menos uno con escala no uniforme (aplastado o alargado)

Toma una **captura de pantalla** de la vista perspectiva y guarda el archivo `.blend`.

---

## Entregables

```
03-escena-final.png         ← Captura de la escena terminada (vista perspectiva)
03-escena-final.blend       ← Archivo Blender con la escena
```

---

## Reflexión

- ¿Puedes transformar objetos sin usar el mouse sobre las flechas del gizmo?
- ¿Cuál es la diferencia entre `Shift+D` y `Alt+D`? (pista: pruébalos)
- ¿Para qué sirve el cursor 3D cuando añades objetos?
