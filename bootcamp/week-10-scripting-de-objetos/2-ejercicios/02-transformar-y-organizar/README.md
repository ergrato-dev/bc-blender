# Ejercicio 02: Transformar y Organizar Objetos

**Duración estimada:** 45 minutos
**Entregable:** captura del viewport mostrando los objetos con las transformaciones aplicadas

---

## Qué vas a practicar

- Leer y escribir `obj.location`, `obj.rotation_euler` y `obj.scale` directamente
- Usar `math.radians()` para convertir grados a radianes
- Crear una serie de objetos con transformaciones calculadas proceduralmente
- Establecer relaciones padre-hijo entre objetos
- Verificar las transformaciones leyendo los valores tras asignarlos

---

## Escena de Prueba

Crea 5 cubos vacíos antes de ejecutar (o el script los crea solo en el Paso 1).

---

## Paso 1 — Crear objetos con posiciones calculadas (12 min)

Descomenta el bloque que crea una fila de cubos con posiciones separadas por 3 unidades.
Observa que `from_pydata` da control total sobre las dimensiones.

---

## Paso 2 — Aplicar rotaciones con math.radians (10 min)

Descomenta el bloque que rota cada cubo progresivamente (0°, 15°, 30°, 45°...) en el eje Z.
Verifica en el viewport que la rotación es correcta.

---

## Paso 3 — Escalar objetos por script (8 min)

Descomenta el bloque que aplica escala creciente (1.0, 1.2, 1.4, 1.6...) a cada objeto.

---

## Paso 4 — Parenting (10 min)

Descomenta el bloque que hace el primer objeto padre del resto.
Verifica en el Outliner que aparece la jerarquía.
Mueve el padre y observa que los hijos se mueven con él.

---

## Paso 5 — Verificar transformaciones por script (5 min)

Descomenta el bloque que imprime todas las transformaciones actuales de los objetos.

---

## Output Esperado

```
=== OBJETOS CREADOS ===
  Transform_00 en (0.0,  0.0, 0.0)
  Transform_01 en (3.0,  0.0, 0.0)
  Transform_02 en (6.0,  0.0, 0.0)
  Transform_03 en (9.0,  0.0, 0.0)
  Transform_04 en (12.0, 0.0, 0.0)

=== VERIFICACIÓN FINAL ===
  Transform_00 | loc:(0.0,0.0,0.0) | rot_z:  0° | scale:(1.0,1.0,1.0)
  Transform_01 | loc:(3.0,0.0,0.0) | rot_z: 15° | scale:(1.2,1.2,1.2)
  Transform_02 | loc:(6.0,0.0,0.0) | rot_z: 30° | scale:(1.4,1.4,1.4)
  Transform_03 | loc:(9.0,0.0,0.0) | rot_z: 45° | scale:(1.6,1.6,1.6)
  Transform_04 | loc:(12.0,0.0,0.0)| rot_z: 60° | scale:(1.8,1.8,1.8)
```

---

## Entregables

```
ejercicio-02-viewport.png    ← 5 cubos en fila con diferentes rotaciones y escalas
```
