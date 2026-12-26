# Proyecto Semana 03: La Mesa BC

<!-- uso-ia:inicio -->
> [!IMPORTANT]
> **Declara el uso de IA.** Tu entrega incluye un archivo `USO-IA.md`, también si no usaste IA. Sin él
> no se evalúa. Copia la [plantilla](../../../docs/plantillas/USO-IA.md) y lee la [política de uso de IA](../../../docs/uso-de-ia.md).
<!-- uso-ia:fin -->

## Descripción

Modela una mesa de madera usando exclusivamente modificadores — sin aplicar ninguno.
El objetivo no es un modelo hiper-detallado sino demostrar el dominio del workflow
no-destructivo: cada elemento debe poder ajustarse cambiando parámetros del stack.

**Tiempo estimado:** 1.5 horas

---

## Especificaciones

La mesa debe tener:

| Elemento | Cómo modelarlo |
|----------|---------------|
| Tablero | Plano + **Solidify** (grosor) |
| 4 patas | Una pata + **Mirror** (X e Y) |
| Travesaños | Cilindro/cubo + **Array** |
| Bordes suaves | **Subdivision Surface** + supporting loops |

---

## Instrucciones

### 1. El tablero

1. `Shift + A > Mesh > Plane`
2. Escala: `S X 1.5 Enter`, `S Y 1 Enter`
3. Añade **Solidify** (Thickness: 0.05, Offset: -1)
4. Añade **SubSurf** (Viewport: 1, supporting loops en el borde largo)

### 2. Las patas

1. `Shift + A > Mesh > Cylinder` (vertices: 8)
2. Edit Mode: escala a proporciones de pata (alargada en Z)
3. Posiciona en una esquina del tablero (X positivo, Y positivo)
4. Object Mode: añade **Mirror** en X e Y → 4 patas automáticas
5. Añade **SubSurf** (Viewport: 1)

### 3. Los travesaños

1. `Shift + A > Mesh > Cube`
2. Edit Mode: alarga en X (`S X 1.2 Enter`), estrecha en Y y Z
3. Posiciona entre las patas frontales
4. Añade **Array** (Count: 2, Constant Offset Z = -0.4) para el travesaño trasero

### 4. Verificación no-destructiva

El modelo debe poder modificarse sin tocar la geometría:
- Cambiar el grosor del tablero → solo ajustar Solidify.thickness
- Añadir más patas → cambiar Array.count
- Suavizar más → subir SubSurf.levels

---

## Snippet de Verificación

```python
import bpy

print("=== Inventario de modificadores en la escena ===\n")
for obj in bpy.context.scene.objects:
    if obj.type == 'MESH' and obj.modifiers:
        applied = []  # no podemos detectar si fue aplicado aquí, solo los activos
        print(f"{obj.name}:")
        for mod in obj.modifiers:
            print(f"  {mod.type:20s} | viewport={'ON' if mod.show_viewport else 'OFF'}")
        print()
```

---

## Entregables

```
mesa-bc.blend                  ← todos los modificadores activos, ninguno aplicado
mesa-perspectiva.png           ← vista perspectiva en Material Preview
mesa-wireframe.png             ← vista wireframe mostrando el mesh base low-poly
```
