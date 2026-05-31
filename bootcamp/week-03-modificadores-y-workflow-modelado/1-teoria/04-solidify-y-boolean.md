# Solidify y Boolean

## Objetivos

- Usar Solidify para dar grosor a superficies planas
- Aplicar Boolean para operaciones de corte y unión
- Entender las limitaciones de Boolean y cómo trabajar alrededor de ellas

---

## Solidify: Grosor a Superficies

Solidify añade **grosor** a una malla plana o de poca profundidad.
Es la forma no-destructiva de darle volumen a un plano.

**Cuándo usarlo:**
- Tablero de mesa modelado como plano → Solidify le da espesor
- Ropa, tela, láminas metálicas
- Paredes de arquitectura (plano → pared)
- Cajas y envases

### Parámetros principales

| Parámetro | Descripción |
|-----------|-------------|
| **Thickness** | Grosor total en unidades de la escena |
| **Offset** | -1 = crece hacia adentro / 0 = centrado / 1 = crece hacia afuera |
| **Fill Rim** | Cierra los bordes del sólido con caras |
| **Even Thickness** | Mantiene grosor uniforme en ángulos (importante en curvas) |
| **Flip Normals** | Invierte los normals del resultado |

Desde bpy:
```python
mod = obj.modifiers.new(name="Solidify", type='SOLIDIFY')
mod.thickness = 0.05        # 5cm de grosor
mod.offset = -1.0           # crece hacia dentro
mod.use_even_offset = True  # grosor uniforme
mod.use_rim = True          # cierra los bordes
```

### Stack típico con Solidify

```
[Mirror]      ← simetría
[Solidify]    ← grosor
[SubSurf]     ← suavizado
[Bevel]       ← bordes del resultado final
```

El orden Solidify → SubSurf hace que los bordes del grosor también se suavicen.

---

## Boolean: Operaciones de Conjunto

Boolean realiza operaciones matemáticas entre dos meshes usando el Modifier Stack.

| Operación | Resultado |
|-----------|-----------|
| **Union** | Fusiona los dos objetos en uno |
| **Difference** | Resta el segundo objeto del primero |
| **Intersect** | Solo mantiene el volumen compartido |

### Flujo de trabajo

1. Crea el objeto base (el que recibirá la operación)
2. Crea el objeto cortador (el que define la forma del corte)
3. Selecciona el objeto base
4. `Properties > Modifier > Add > Boolean`
5. En `Object`, selecciona el objeto cortador
6. Elige la operación (Difference para cortar)
7. El objeto cortador puede ocultarse en el viewport (ojo en el Outliner)

Desde bpy:
```python
# Objeto base: obj | Objeto cortador: cutter
mod = obj.modifiers.new(name="Boolean_Cut", type='BOOLEAN')
mod.operation = 'DIFFERENCE'   # 'UNION', 'DIFFERENCE', 'INTERSECT'
mod.object = cutter
mod.solver = 'EXACT'           # 'FAST' es más rápido, 'EXACT' más preciso
```

### EXACT vs FAST

| Solver | Velocidad | Precisión | Cuándo usar |
|--------|-----------|-----------|-------------|
| **Fast** | Muy rápido | Puede fallar con geometría compleja | Prototipos, bocetos |
| **Exact** | Más lento | Preciso con geometría compleja | Producción |

### Limitaciones de Boolean

Boolean genera n-gons y topología impredecible. Limitaciones clave:

- El mesh resultante puede tener n-gons y triángulos
- SubSurf después de Boolean puede producir artefactos
- No funciona bien con meshes non-manifold
- Si el cortador y el objeto base se solapan parcialmente, el resultado puede ser inesperado

**Regla de producción:** usa Boolean al final del pipeline o aplícalo y limpia la topología
resultante antes de añadir SubSurf.

### Hard-Ops y Flujo Boolean Profesional

En producción de hard-surface modeling, el addon **Hard Ops** (de pago) o
**Bool Tool** (gratuito, incluido en Blender) automatizan el flujo Boolean.

Bool Tool:
`Edit > Preferences > Add-ons > Bool Tool` → actívalo.
Atajo: `Ctrl + Numpad -` para Difference, `Ctrl + Numpad +` para Union.

---

## Checklist de Verificación

- [ ] Puedo añadir Solidify con grosor controlado y offset definido
- [ ] Sé configurar un Boolean Difference con un objeto cortador
- [ ] Entiendo la diferencia entre EXACT y FAST solver
- [ ] Conozco las limitaciones de Boolean con SubSurf
- [ ] Sé desde bpy configurar ambos modificadores con sus parámetros principales
