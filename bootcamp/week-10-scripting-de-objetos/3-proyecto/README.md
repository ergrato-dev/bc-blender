# Proyecto — Semana 10: City Generator

> **Fase 2** — bpy Core: Python en Blender
> Tiempo estimado: **1.5 horas**

---

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## Descripción

Un script que genera una cuadrícula de edificios procedurales usando la API directa
de Blender. Cada edificio es un objeto `Object`+`Mesh` creado con `from_pydata()`,
sin usar `bpy.ops`. Los edificios se organizan en sub-colecciones por fila dentro
de una colección raíz `"City"`, y cada re-ejecución limpia y regenera desde cero.

---

## Especificaciones

### Función `create_building(name, location, width, depth, height, collection)`

- Crea un `Mesh` con `from_pydata()` a partir de las dimensiones dadas
- Crea un `Object`, lo vincula a `collection`
- Establece `obj.location`
- Retorna el objeto creado

### Función `reset_collection(name, parent)`

- Si la colección `name` ya existe: elimina todos sus objetos (y mallas huérfanas) y sus hijos, luego la elimina de `bpy.data`
- Crea una colección nueva, la enlaza a `parent`
- Retorna la nueva colección

### Función `create_city(rows, cols, spacing, min_height, max_height, seed)`

- Llama a `reset_collection("City", scene.collection)` para arrancar limpio
- Por cada fila: crea una sub-colección `"Row_{row+1:02d}"` dentro de `"City"`
- Por cada columna: calcula posición `(col * spacing, row * spacing, 0)`, genera altura aleatoria con `random.uniform(min_height, max_height)` (con `random.seed(seed)`)
- Llama a `create_building()` con nombre `f"Building_R{row+1:02d}_C{col+1:02d}"` y la sub-colección de la fila
- Retorna la colección `"City"`

---

## Ejemplo de Uso

```python
city = create_city(rows=4, cols=4, spacing=3.0,
                   min_height=1.0, max_height=6.0, seed=42)
```

Genera 16 edificios organizados en 4 colecciones `"Row_01"` … `"Row_04"` dentro de `"City"`.
La segunda ejecución limpia los 16 anteriores y genera 16 nuevos.

---

## Output Esperado en Consola

```
Ciudad regenerada: 16 edificios
  Row_01: Building_R01_C01 (h=4.2), Building_R01_C02 (h=2.1), ...
  Row_02: Building_R02_C01 (h=5.8), Building_R02_C02 (h=1.3), ...
  ...
```

---

## Estructura del Outliner Esperada

```
Scene Collection
└── City
    ├── Row_01
    │   ├── Building_R01_C01
    │   ├── Building_R01_C02
    │   ├── Building_R01_C03
    │   └── Building_R01_C04
    ├── Row_02
    │   └── ...
    ├── Row_03
    │   └── ...
    └── Row_04
        └── ...
```

---

## Pistas

- La geometría de cada edificio es una caja: `w=2.0`, `d=2.0`, `h=height` (variable)
- La base del edificio está en Z=0 (la caja crece hacia arriba)
- `random.seed(seed)` antes del bucle garantiza reproducibilidad
- Recuerda llamar `mesh.update()` después de `from_pydata()`
- Para la limpieza, ten cuidado con el orden: primero eliminar objetos, luego mallas huérfanas, luego colecciones hijas, finalmente la colección raíz

---

## Desafío Extra (opcional)

Añade anchura y profundidad también aleatorias dentro de un rango:

```python
width = random.uniform(1.5, 2.5)
depth = random.uniform(1.5, 2.5)
```

Y un material de color aleatorio asignado a cada edificio (usando `bpy.data.materials.new()`).

---

## Criterios de Éxito

| Criterio | Descripción |
|----------|-------------|
| API directa | Todos los edificios creados con `from_pydata`, sin `bpy.ops` |
| Nombres correctos | `Building_R{row:02d}_C{col:02d}` (con cero inicial) |
| Colecciones anidadas | Estructura `City > Row_NN > Buildings` visible en Outliner |
| Re-ejecución limpia | Segunda ejecución no duplica objetos |
| Heights reproducibles | Mismos parámetros → mismas alturas siempre |
