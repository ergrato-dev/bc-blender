# Mirror y Array

## Objetivos

- Usar Mirror para modelar objetos simétricos en la mitad del tiempo
- Configurar Array para crear repeticiones paramétricas
- Combinar ambos modificadores para patrones complejos

---

## Mirror: Modelado Simétrico

Mirror refleja la geometría del objeto en uno o más ejes, creando la copia especular
automáticamente mientras modelas en Edit Mode.

![Mirror y Array: simetría y repetición](../0-assets/03-mirror-array.svg)

### Flujo de trabajo con Mirror

1. Empieza con la mitad del objeto (solo el lado derecho o el lado frontal)
2. Añade el modificador Mirror
3. Modela el lado que tienes — el espejo actualiza en tiempo real
4. El plano de simetría es el **origen del objeto** en el eje seleccionado

**Importante:** el origen del objeto debe estar en el plano de simetría.
Si no es así, usa `Object > Set Origin > Origin to Geometry` o mueve el origen.

### Parámetros de Mirror

| Parámetro | Descripción |
|-----------|-------------|
| **Axis** | X, Y, Z — qué eje(s) se reflejan |
| **Bisect** | Elimina la geometría del otro lado antes de reflejar |
| **Flip** | Invierte la dirección del espejo |
| **Mirror Object** | Usa otro objeto como plano de simetría en lugar del origen |
| **Clipping** | Fusiona los vértices que tocan el plano de simetría |
| **Merge** | Fusiona los vértices duplicados del centro |
| **Merge Threshold** | Distancia mínima para fusionar vértices del centro |

**Clipping activado** es esencial para que los vértices del centro no atraviesen
el plano de simetría mientras los mueves.

Desde bpy:
```python
mod = obj.modifiers.new(name="Mirror", type='MIRROR')
mod.use_axis[0] = True   # eje X
mod.use_bisect_axis[0] = True
mod.use_clip = True
mod.merge_threshold = 0.001
```

### Combinado con Weld

Para garantizar que no quedan vértices duplicados en el centro:
```
[Mirror]
[Weld]     ← fusiona vértices solapados automáticamente
```

---

## Array: Repeticiones Paramétricas

Array duplica el objeto un número N de veces con un offset definido.
El resultado es una fila, columna o patrón de copias.

### Modos de offset

| Modo | Descripción |
|------|-------------|
| **Constant Offset** | Desplazamiento fijo en unidades de la escena |
| **Relative Offset** | Desplazamiento relativo al tamaño del objeto (1.0 = el tamaño exacto del objeto, sin separación) |
| **Object Offset** | Usa la transformación de otro objeto para definir el offset (permite rotación y escala) |

**Relative Offset = 1.0** → las copias quedan pegadas (lado con lado).
**Relative Offset = 1.1** → separación del 10% del tamaño del objeto.

### Count vs Fit Type

| Opción | Descripción |
|--------|-------------|
| **Fixed Count** | Número exacto de copias |
| **Fit Length** | Repite hasta cubrir una longitud específica |
| **Fit Curve** | Repite siguiendo una curva |

### Array con Object Offset (el más potente)

Con un Empty como objeto de offset:
1. `Shift + A > Empty > Plain Axes` — crea un empty
2. En el array: `Object Offset > selecciona el empty`
3. Rota o escala el empty → las copias del array orbitan en espiral

Útil para escaleras de caracol, ruedas con radios, flores, etc.

Desde bpy:
```python
mod = obj.modifiers.new(name="Array", type='ARRAY')
mod.count = 5
mod.use_relative_offset = True
mod.relative_offset_displace[0] = 1.1  # X, con 10% de separación
mod.relative_offset_displace[1] = 0.0
mod.relative_offset_displace[2] = 0.0
```

### Arrays en múltiples ejes (grilla)

Para crear una rejilla 2D o 3D, apila múltiples modificadores Array:
```
[Array X]    ← 5 copias en X
[Array Y]    ← 5 copias en Y del resultado anterior
→ Resultado: rejilla 5×5 = 25 instancias
```

---

## Mirror + Array Combinados

Un patrón común de producción:
```
Mesh original (1/4 del objeto)
[Mirror X]     → duplica en X → 2 piezas
[Mirror Y]     → duplica en Y → 4 piezas (o segundo Array)
[SubSurf]      → suaviza el conjunto
```

---

## Checklist de Verificación

- [ ] Puedo añadir Mirror en el eje X y modelar la mitad del objeto
- [ ] Sé activar Clipping para que los vértices del centro no se crucen
- [ ] Puedo crear un Array con Relative Offset para una fila de objetos
- [ ] Entiendo la diferencia entre Constant, Relative y Object Offset
- [ ] Sé combinar Mirror + SubSurf en el stack correcto
