# Drivers

## Objetivos

- Entender qué es un driver y en qué se diferencia de un keyframe
- Crear drivers con expresiones Python y con variables
- Vincular la rotación de un objeto a una custom property
- Usar drivers para crear rigs procedurales

---

## ¿Qué es un Driver?

Un **driver** es un sistema que controla el valor de una propiedad mediante:
- Una **expresión Python** evaluada en cada frame
- El valor de **otra propiedad** del mismo u otro objeto

La diferencia con un keyframe:
- Keyframe: "en el frame 24, el valor es X"
- Driver: "el valor siempre es función de Y"

Los drivers permiten **animación procedural**: propiedades que se calculan
automáticamente sin necesitar keyframes.

---

## Añadir un Driver desde la interfaz

1. Hover sobre cualquier campo numérico
2. Click derecho → **Add Driver**
3. Se abre el editor de drivers (o el Graph Editor en modo Drivers)

---

## Tipos de Driver

| Tipo | Descripción |
|------|-------------|
| **Averaged Value** | Promedia el valor de las variables |
| **Sum of Values** | Suma todas las variables |
| **Minimum Value** | El mínimo entre las variables |
| **Maximum Value** | El máximo entre las variables |
| **Scripted Expression** | Expresión Python personalizada |

**Scripted Expression** es el más poderoso — puedes escribir cualquier expresión Python:

```python
# Ejemplos de expresiones:
sin(frame * 0.1)          # oscilación sinusoidal
var * 0.017453            # grados a radianes (var en grados)
max(0, var)               # limitar a valores positivos
var1 + var2 * 0.5         # combinación de dos variables
```

---

## Variables en Drivers

Una variable es la fuente de datos para la expresión.
Los tipos más usados:

| Tipo | Obtiene |
|------|---------|
| **Single Property** | El valor de cualquier propiedad de cualquier objeto |
| **Transform Channel** | La posición, rotación o escala de un objeto |
| **Rotational Difference** | El ángulo entre dos objetos/bones |
| **Distance** | La distancia entre dos objetos |

---

## Ejemplo: Pelota que sigue el eje X

```python
import bpy

ball = bpy.data.objects["Ball"]
target = bpy.data.objects["Target"]

# El ball.location.y sigue a target.location.x * 0.5
ball.driver_add("location", 1)  # índice 1 = Y
driver = ball.animation_data.drivers[-1].driver

driver.type = 'SCRIPTED'
driver.expression = "var * 0.5"

var = driver.variables.new()
var.name = "var"
var.type = 'TRANSFORMS'
var.targets[0].id = target
var.targets[0].transform_type = 'LOC_X'
var.targets[0].transform_space = 'WORLD_SPACE'
```

---

## Custom Properties como controles

Los drivers se usan frecuentemente con **Custom Properties** como "perillas" de control.

```python
import bpy, math

obj = bpy.data.objects["Pendulum"]

# Añadir custom property "amplitude"
obj["amplitude"] = 45.0  # grados

# Configurar el rango de la propiedad
obj.id_properties_ui("amplitude").update(
    min=0.0,
    max=90.0,
    description="Amplitud del péndulo en grados"
)

# Añadir driver en rotation.z
obj.driver_add("rotation_euler", 2)
drv = obj.animation_data.drivers[-1].driver

drv.type = 'SCRIPTED'
drv.expression = "amplitude * sin(frame * speed) * 0.017453"

# Variable: amplitude
v_amp = drv.variables.new()
v_amp.name = "amplitude"
v_amp.targets[0].id = obj
v_amp.targets[0].data_path = '["amplitude"]'

# Variable: speed  
v_spd = drv.variables.new()
v_spd.name = "speed"
v_spd.targets[0].id = obj
v_spd.targets[0].data_path = '["speed"]'
```

Ahora, cambiar el valor de `amplitude` en el panel N del objeto cambia la amplitud
del movimiento **sin tocar keyframes ni el Graph Editor**.

---

## Drivers en el Graph Editor

El Graph Editor en modo "Drivers" muestra las FCurves generadas por los drivers.
En este modo puedes ver la curva que el driver produce (en función del frame)
pero no editarla manualmente — está controlada por la expresión.

---

## Casos de Uso en Producción

| Uso | Driver |
|-----|--------|
| Ojo que sigue al cursor | Transform Channel → LOC_X/Y del cursor |
| Dedos que se cierran al apretar | Custom Property "grip" → rotación de todos los dedos |
| Velocidad de ciclo de caminar | Distancia recorrida → velocidad del NLA strip |
| Labios que se sincronizan | Shape key controlado por audio amplitude |

---

## Checklist de Verificación

- [ ] Entiendo la diferencia entre driver y keyframe
- [ ] Sé añadir un driver con click derecho → Add Driver
- [ ] Puedo escribir una expresión Python en un driver Scripted
- [ ] Sé añadir una variable de tipo Transform Channel
- [ ] Puedo crear un driver con custom property desde bpy
