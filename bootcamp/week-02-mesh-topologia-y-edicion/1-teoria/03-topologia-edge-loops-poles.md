# Topología, Edge Loops y Poles

## Objetivos

- Entender qué es la topología y por qué importa
- Identificar edge loops, edge rings y poles en cualquier mesh
- Reconocer topología buena y mala en un modelo de producción

---

## ¿Qué es la Topología?

La **topología** es la forma en que están organizados los vértices, aristas y caras
de un mesh — no su forma final, sino su estructura interna.

Dos cubos pueden verse idénticos pero tener topologías completamente distintas.
La diferencia aparece cuando:
- Subdividis el mesh
- Lo animas (deformaciones con armadura)
- Intentas hacer loop cuts para añadir detalle

![Topología: edge loops y poles](../0-assets/02-topologia-loops-poles.svg)

**Regla de oro de la topología:**
> Un mesh tiene buena topología cuando cada transformación o subdivisión produce
> el resultado esperado sin distorsiones.

---

## Edge Loop

Un **edge loop** es una secuencia de aristas conectadas que forman un anillo
cerrado alrededor del mesh.

Los edge loops son los "meridianos" del mesh — permiten:
- Añadir detalle en zonas específicas (más resolución donde se necesita)
- Controlar dónde se produce la deformación en animación
- Definir la forma de la silueta

**Cómo seleccionar un edge loop:**
`Alt + Click` en una arista → Blender selecciona el loop completo.

Un loop se "rompe" cuando encuentra un polo.

---

## Edge Ring

Un **edge ring** es la secuencia de aristas que corren paralelas a lo largo del mesh,
perpendiculares a un edge loop.

Si un edge loop es el "ecuador" del mesh, el edge ring es un "meridiano".

**Cómo seleccionar un edge ring:**
`Ctrl + Alt + Click` en una arista.

---

## Poles (Polos)

Un **pole** es un vértice donde el número de aristas que confluyen es diferente a 4.

| Tipo | Aristas | Nombre | Comportamiento |
|------|:-------:|--------|---------------|
| E-pole | 3 | Tri-pole | Rompe el flow del loop, crea pliegue |
| N-pole | 5 | 5-pole | Común en esquinas de transición |
| N-pole | 6+ | N-pole | Problemático en animación |

Los poles son **inevitables** — en cualquier mesh habrá poles en las esquinas.
Lo importante es:
- Colocarlos en zonas que no se deforman mucho
- Evitarlos en áreas de alta deformación (codos, rodillas, comisuras de la boca)

---

## Manifold vs Non-Manifold

### Manifold (geometría correcta)

Un mesh es **manifold** cuando cada arista pertenece a exactamente **dos caras**.
Un objeto sólido cerrado es siempre manifold.

### Non-Manifold (geometría problemática)

Un mesh es **non-manifold** cuando tiene:
- **Aristas sueltas** — no pertenecen a ninguna cara
- **Aristas de borde** — pertenecen a una sola cara (mesh abierto)
- **Aristas compartidas por 3+ caras** — geométricamente imposible en un sólido
- **Caras internas** — caras que se cruzan con otras

**Cómo detectar geometría non-manifold:**
`Select > Select All by Trait > Non Manifold`
→ Selecciona toda la geometría problemática.

La geometría non-manifold causa problemas en:
- Booleanas
- Modificador Solidify
- Exportación a formatos 3D de impresión (.STL)
- Simulaciones de física

---

## N-gons: cuándo son problemáticos

Los **n-gons** (caras con 5+ vértices) no siempre son malos. Son problemáticos cuando:

1. **Están en superficies curvas** — la subdivisión produce artefactos
2. **Están en zonas de deformación** — la animación produce plegados extraños
3. **Se necesita control de la silhouette** — el n-gon puede crear una cara plana no deseada

Son aceptables cuando:
- Están en superficies planas que no se subdividen
- Están en zonas que nunca se ven de cerca

---

## Checklist de Verificación

- [ ] Puedo seleccionar un edge loop completo con `Alt + Click`
- [ ] Identifico visualmente poles de 3 y 5 aristas en un mesh
- [ ] Sé qué es manifold y cómo detectar geometría non-manifold
- [ ] Entiendo cuándo un n-gon es problemático y cuándo es aceptable
- [ ] Puedo explicar por qué los quads son preferidos para animación
