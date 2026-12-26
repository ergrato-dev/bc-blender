# Proyecto — Semana 09: Scene Inspector

> **Fase 2** — bpy Core: Python en Blender
> Tiempo estimado: **1.5 horas**

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## Descripción

Un script Python reutilizable que genera un reporte completo de cualquier escena Blender.
El script debe funcionar en cualquier escena (no asume nombres específicos) y usa
`bpy.context.scene` como punto de entrada para descubrir todos los objetos.

El objetivo no es el reporte en sí mismo — es demostrar que entiendes la diferencia
entre `bpy.data`, `bpy.context` y el acceso directo a propiedades, y que sabes
cuándo usar cada uno.

---

## Funcionalidades Requeridas

El script debe implementar tres funciones:

### `get_object_stats(scene)`

Retorna un diccionario clasificando los objetos de la escena por tipo:

```
{
    "MESH":   [(nombre, n_vertices, n_materiales), ...],
    "LIGHT":  [(nombre, tipo_luz, energía), ...],
    "CAMERA": [(nombre, focal_length), ...],
    "OTHER":  [nombre, ...],
}
```

### `check_missing_materials(scene)`

Retorna una lista con los nombres de los objetos tipo MESH que no tienen ningún
material asignado (ni siquiera un slot vacío).

### `print_report(stats, missing)`

Imprime el reporte en la consola de forma legible. Debe incluir:
- Conteo total de objetos por tipo
- Tabla de meshes con su nombre, número de vértices y número de materiales
- Tabla de luces con su nombre, tipo y energía
- Advertencia si hay meshes sin material

---

## Escena de Prueba

Antes de ejecutar, crea o carga una escena con:
- Al menos 3 meshes con nombres descriptivos
- Al menos 1 luz (cualquier tipo)
- Al menos 1 cámara
- 1 mesh sin material asignado

---

## Output Esperado

```
============================================================
  SCENE INSPECTOR — bpy.data · bpy.context
============================================================
  Escena:  Scene  |  Total objetos: 7

  --- MESHES (3) ---
  Nombre                Vértices  Materiales
  Cube                         8           1
  Sphere                     482           2
  Cylinder                    64           0

  --- LUCES (2) ---
  Nombre                Tipo        Energía
  light_key             SUN           3.50
  light_fill            AREA         25.00

  --- CÁMARAS (1) ---
  Nombre                Focal (mm)
  Camera                     50.0

  --- OTROS (1) ---
  Empty

  ⚠ ADVERTENCIA: 1 mesh(es) sin material:
    - Cylinder
============================================================
```

---

## Pistas de Implementación

Para `get_object_stats`:
- Usa `bpy.context.scene.objects` para iterar (no `bpy.data.objects`)
- Clasifica con `obj.type`: `'MESH'`, `'LIGHT'`, `'CAMERA'`
- Para MESH: `len(obj.data.vertices)`, `len(obj.data.materials)`
- Para LIGHT: `obj.data.type`, `obj.data.energy`
- Para CAMERA: `obj.data.lens`

Para `check_missing_materials`:
- Un mesh "sin material" es aquel donde `len(obj.data.materials) == 0`

Para `print_report`:
- Usa f-strings con alineación: `f"{nombre:<20s}{n_verts:>10d}"`
- Imprime un separador al principio y al final

---

## Criterios de Éxito

| Criterio | Descripción |
|----------|-------------|
| Sin errores | El script se ejecuta en cualquier escena sin RuntimeError |
| Clasificación correcta | Todos los tipos de objeto son clasificados correctamente |
| Missing materials | Los meshes sin material aparecen en la advertencia |
| Formato legible | El reporte tiene columnas alineadas y separadores claros |
| Usa scene como entrada | El script no hardcodea nombres de objetos |
