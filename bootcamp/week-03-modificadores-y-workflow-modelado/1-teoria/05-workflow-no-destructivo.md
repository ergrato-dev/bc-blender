# Workflow No-Destructivo en Producción

## Objetivos

- Interiorizar el principio de no-destructividad en el modelado 3D
- Aplicar patrones de workflow usados en estudios reales
- Entender cuándo romper el workflow no-destructivo (y por qué)
- Conectar los modificadores con el trabajo del TD desde Python

---

## El Principio

> **Un modelo no-destructivo puede ser modificado en cualquier punto del pipeline
> sin empezar desde cero.**

En un estudio, los modelos cambian constantemente:
- El director de arte pide "más bordes redondeados"
- El cliente quiere "la mesa más alta"
- El rigger necesita "topología diferente en las articulaciones"

Si el modelo fue construido con modificadores, estos cambios toman segundos.
Si fue construido de forma destructiva, pueden requerir horas.

---

## Patrones de Workflow por Tipo de Objeto

### Objeto Simétrico Orgánico (personaje, criatura)

```
Low-poly mitad derecha (en Edit Mode)
    ↓
[Mirror X]          ← simetría
    ↓
[Subdivision 2]     ← suavizado
    ↓
Resultado: personaje suave y simétrico
```

### Objeto Hard-Surface (mecánico, vehículo)

```
Forma base low-poly
    ↓
[Bevel mod]         ← bordes controlados
    ↓
[Boolean]           ← cortes y detalles
    ↓
[Subdivision 1-2]   ← suavizado mínimo
    ↓
Resultado: superficie dura con detalles
```

### Objeto Arquitectónico (edificio, mueble)

```
Plano de planta
    ↓
[Solidify]          ← da volumen a la planta
    ↓
[Mirror]            ← simetría arquitectónica
    ↓
[Array]             ← repetición de elementos (ventanas, columnas)
    ↓
Resultado: estructura repetitiva y editable
```

---

## El Modifier Stack como Interfaz del TD

Para el TD, el modifier stack es una API de parámetros expuesta:

```python
import bpy

# Leer todos los parámetros de todos los modificadores de un objeto
obj = bpy.context.active_object
for mod in obj.modifiers:
    print(f"\n{mod.name} ({mod.type}):")
    if mod.type == 'SUBSURF':
        print(f"  Viewport levels: {mod.levels}")
        print(f"  Render levels:   {mod.render_levels}")
    elif mod.type == 'MIRROR':
        print(f"  Axes: X={mod.use_axis[0]} Y={mod.use_axis[1]} Z={mod.use_axis[2]}")
    elif mod.type == 'ARRAY':
        print(f"  Count: {mod.count}")
        print(f"  Offset: {mod.relative_offset_displace[:]}")
```

Esto permite scripts de producción que ajustan parámetros en batch:
```python
# Bajar SubSurf a nivel 1 en todos los objetos para render rápido de preview
for obj in bpy.data.objects:
    for mod in obj.modifiers:
        if mod.type == 'SUBSURF':
            mod.levels = 1
```

---

## Cuándo Aplicar Modificadores

### Aplicar: razones válidas

| Razón | Descripción |
|-------|-------------|
| Exportar | FBX/OBJ/glTF necesita la malla real aplicada |
| Esculpir después | Para esculpir el resultado de SubSurf |
| Operaciones posteriores | Boolean sobre el resultado de SubSurf |
| Finalización del asset | El modelo está aprobado y cerrado |

### No aplicar: razones válidas

| Razón | Descripción |
|-------|-------------|
| Modelo en desarrollo | El modelo puede cambiar |
| Revisión del cliente | El cliente puede pedir cambios |
| Reutilización | El mismo modelo se usará con diferentes parámetros |

---

## Linked Duplicates y Modificadores

Al duplicar con `Alt + D` (Linked Duplicate), las copias comparten el mismo mesh
pero cada una puede tener su propio modifier stack.

Esto permite:
- 10 copias del mismo personaje base
- Cada copia con diferente nivel de SubSurf según su distancia a la cámara (LOD)
- Modificado el mesh base → todas las copias se actualizan

Desde bpy:
```python
# Crear linked duplicate
import bpy
bpy.ops.object.duplicate(linked=True)

# Las copias comparten obj.data pero tienen obj.modifiers independiente
```

---

## Geometry Nodes: El Siguiente Nivel

En Blender 4+, **Geometry Nodes** lleva el workflow no-destructivo al extremo:
todo el objeto puede ser generado proceduralmente con nodos.

Este tema se cubrirá en profundidad en las **Semanas 19 y 20** (Fase 3).
Por ahora, entiende que el modifier stack es el escalón hacia esa filosofía.

---

## Checklist de Verificación

- [ ] Puedo construir un objeto con 3+ modificadores sin aplicar ninguno
- [ ] Sé identificar el patrón correcto (orgánico / hard-surface / arquitectónico)
- [ ] Puedo leer todos los parámetros del modifier stack desde bpy
- [ ] Entiendo cuándo aplicar y cuándo mantener los modificadores
- [ ] Sé hacer linked duplicates con modifier stacks independientes
