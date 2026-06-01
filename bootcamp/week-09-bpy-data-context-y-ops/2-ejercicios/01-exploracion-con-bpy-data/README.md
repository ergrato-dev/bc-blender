# Ejercicio 01: Exploración de la Escena con bpy.data

**Duración estimada:** 50 minutos
**Entregable:** captura del output de la consola mostrando el reporte completo de la escena

---

## Qué vas a practicar

- Acceder a `bpy.data.objects`, `bpy.data.meshes` y `bpy.data.materials`
- Recorrer colecciones con `for` y filtrar por tipo
- Leer propiedades de objetos: `.name`, `.type`, `.location`, `.hide_viewport`
- Acceder a la malla de un objeto con `.data` y contar vértices y caras
- Usar `.get()` para acceso seguro a datos que pueden no existir

---

## Escena de Prueba

Antes de ejecutar el script, crea esta escena en Blender (o usa la escena de la semana 08):

```
- Un cubo:       "Cube"      en (0, 0, 0)
- Una esfera:    "Sphere"    en (3, 0, 0)
- Un cilindro:   "Cylinder"  en (-3, 0, 0)
- Una luz:       "Light"     en (0, 0, 5)
- Una cámara:    "Camera"    en (-5, -5, 3)
```

Asigna un material a "Cube" y a "Sphere", deja "Cylinder" sin material.

---

## Paso 1 — Listar todos los objetos (8 min)

Abre el Script Editor, crea un nuevo texto (`Text > New`), guarda como `ejercicio_01.py`.
Descomenta los bloques de código en orden, ejecuta con `Alt+P` después de cada bloque.

El script inicial está en `starter/script.py`. Cópialo al Script Editor.

---

## Paso 2 — Filtrar por tipo (8 min)

Tras ver todos los objetos, descomenta el bloque de filtrado para ver solo
los objetos de tipo `'MESH'`.

---

## Paso 3 — Leer propiedades de malla (12 min)

Para cada objeto tipo MESH, accede a su `.data` y lee el número de vértices y polígonos.

---

## Paso 4 — Verificar materiales (10 min)

Descomenta el bloque que itera los materiales de cada malla y detecta los que no tienen.

---

## Paso 5 — Acceso por nombre y acceso seguro (12 min)

Practica la diferencia entre `bpy.data.objects["Nombre"]` (KeyError si no existe)
y `bpy.data.objects.get("Nombre")` (None si no existe).

---

## Output Esperado

El script completo debe producir algo como:

```
=== OBJETOS EN LA ESCENA ===
  Camera          | CAMERA   | loc: (-5.0, -5.0, 3.0)
  Cube            | MESH     | loc: (0.0, 0.0, 0.0)
  Cylinder        | MESH     | loc: (-3.0, 0.0, 0.0)
  Light           | LIGHT    | loc: (0.0, 0.0, 5.0)
  Sphere          | MESH     | loc: (3.0, 0.0, 0.0)

=== ESTADÍSTICAS DE MALLAS ===
  Cube      | vértices:   8 | caras:   6 | materiales: 1
  Cylinder  | vértices:  64 | caras:  34 | materiales: 0  ⚠ sin material
  Sphere    | vértices: 482 | caras: 480 | materiales: 1

=== ACCESO SEGURO ===
  Objeto 'Cube' encontrado: Cube
  Objeto 'NoExiste' → None (no se lanzó KeyError)
```

---

## Entregables

```
ejercicio-01-output.png    ← captura de pantalla de la consola con el output completo
```
