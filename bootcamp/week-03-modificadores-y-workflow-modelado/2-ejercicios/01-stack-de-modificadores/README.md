# Ejercicio 01: El Modifier Stack — Orden y Dependencias

**Duración estimada:** 40 minutos
**Entregable:** 2 capturas mostrando el efecto del orden

---

## Qué vas a practicar

- Añadir múltiples modificadores a un objeto
- Reordenar el stack y observar el cambio de resultado
- Activar y desactivar modificadores individualmente

---

## Paso 1: Stack con 3 Modificadores (15 min)

Parte de un cubo en el origen. Añade estos tres modificadores en este orden:

1. **Mirror** (eje X, Clipping activado)
2. **Subdivision Surface** (Viewport Level 2)
3. **Solidify** (Thickness 0.05)

Entra en Edit Mode del cubo y desplaza algunos vértices del lado derecho.
Observa cómo Mirror, SubSurf y Solidify trabajan en cadena.

Toma una **captura** del stack con los 3 modificadores y el resultado en viewport.

> **Entregable 1**: stack de 3 modificadores activos.

---

## Paso 2: Reordenar y Observar (15 min)

Mueve **Solidify al principio** del stack (encima de Mirror):

```
Antes:  Mirror → SubSurf → Solidify
Después: Solidify → Mirror → SubSurf
```

Observa el cambio: ahora Solidify añade grosor antes de duplicar, lo que produce
un resultado diferente (especialmente en los bordes del espejo).

Prueba el tercer orden:
```
SubSurf → Mirror → Solidify
```

Toma una **captura** de cualquiera de los órdenes alternativos y su resultado.

> **Entregable 2**: stack reordenado con resultado visiblemente diferente.

---

## Paso 3: Desactivar en Viewport vs Render (10 min)

Con el stack original (Mirror → SubSurf → Solidify):

1. Desactiva SubSurf en el **viewport** (ojo 👁) pero mantenlo activo en render
2. Observa: el viewport muestra la malla sin subdividir pero sin el modificador eliminado
3. Vuelve a activarlo

Prueba desactivar Mirror solo en el viewport:
- El viewport muestra solo la mitad del objeto
- El render seguiría mostrando el objeto completo (si render está activo)

---

## Paso 4: Script de Inspección (10 min extra)

Abre la Python Console (workspace Scripting) y ejecuta:

```python
import bpy

obj = bpy.context.active_object
print(f"Objeto: {obj.name}")
print(f"Modificadores ({len(obj.modifiers)}):")

for i, mod in enumerate(obj.modifiers):
    print(f"  [{i}] {mod.name} ({mod.type})")
    print(f"      Viewport: {mod.show_viewport} | Render: {mod.show_render}")
```

Ahora reordena un modificador desde la interfaz y ejecuta el script de nuevo.
¿Cambió el índice de cada modificador?

---

## Entregables

```
01-stack-tres-modificadores.png
01-stack-reordenado.png
```
