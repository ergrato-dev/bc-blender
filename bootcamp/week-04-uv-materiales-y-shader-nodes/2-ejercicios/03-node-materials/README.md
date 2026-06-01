# Ejercicio 03: Node Materials — Material Procedural

**Duración estimada:** 55 minutos
**Entregable:** captura del node tree + resultado en viewport

---

## Qué vas a practicar

- Construir un material con múltiples nodos
- Usar Noise Texture + ColorRamp para variación procedural
- Añadir bump para simular relieve

---

## El Objetivo

Un material de **roca procedural** sin ninguna textura externa:
colores variables, superficie irregular simulada con bump.

---

## Paso 1: Base del Material (10 min)

1. Cubo o esfera en la escena (con SubSurf Level 3 para ver el bump bien)
2. Material Properties → New → "BC_Roca"
3. Shader Editor: observa el Principled BSDF y Material Output

---

## Paso 2: Color Procedural (15 min)

`Shift+A` para añadir estos nodos y conectarlos:

```
[Texture Coordinate] UV
         ↓
[Mapping] (Scale: 3, 3, 3)
         ↓
[Noise Texture] (Scale: 8, Detail: 12, Roughness: 0.7)
         ↓ Fac
[ColorRamp]
  Stop 0 → (0.18, 0.15, 0.12)  — marrón oscuro
  Stop 1 → (0.55, 0.50, 0.45)  — gris beige
         ↓ Color
[Principled BSDF] → Base Color
```

Ajusta la escala del Noise hasta que el patrón parezca roca (no demasiado grande, no demasiado pequeño).

---

## Paso 3: Roughness Variable (10 min)

La roca no tiene roughness uniforme — es más rugosa en unas zonas que en otras.

```
[Noise Texture] (diferente, Scale: 5)
         ↓ Fac
[ColorRamp] (ajusta para valores 0.7 → 0.95)
         ↓ Color
[Principled BSDF] → Roughness
```

---

## Paso 4: Bump para Relieve (10 min)

```
[Noise Texture] (Scale: 15, para micro-detalle)
         ↓ Fac
[Bump] (Strength: 0.5, Distance: 0.1)
         ↓ Normal
[Principled BSDF] → Normal
```

El bump simula irregularidades de la superficie sin añadir geometría.

---

## Paso 5: Node Frame para Organización (5 min)

Selecciona los nodos del color → `Ctrl+J` → Frame "Color Base".
Selecciona los del bump → `Ctrl+J` → Frame "Micro Detalle".

Toma **captura del node tree** completo organizado.

---

## Paso 6: Crear desde bpy (5 min)

```python
import bpy

obj = bpy.context.active_object
mat = obj.data.materials[0]
nodes = mat.node_tree.nodes

# Listar todos los nodos y sus tipos
for node in nodes:
    print(f"{node.name:30s} → {node.type}")
```

---

## Entregables

```
03-node-tree-roca.png     ← captura del Shader Editor
03-roca-resultado.png     ← captura del objeto en Material Preview
```
