# Glosario — Semana 03

Términos del modifier stack, modificadores y workflow no-destructivo.

---

| Término | Definición |
|---------|-----------|
| **Apply (Aplicar)** | Convertir un modificador en geometría real y eliminarlo del stack. Operación irreversible sin Undo. En bpy: `bpy.ops.object.modifier_apply(modifier="nombre")`. |
| **Array** | Modificador que duplica un objeto un número definido de veces con un offset fijo, relativo o vinculado a otro objeto. Crea repeticiones paramétricas. |
| **Boolean** | Modificador que realiza operaciones de unión, diferencia o intersección entre dos meshes. Útil para cortes y huecos sin editar geometría manualmente. |
| **Catmull-Clark** | Algoritmo de subdivisión que suaviza y subdivide una malla cuadrangular. Es el algoritmo que usa Subdivision Surface en Blender por defecto. |
| **Crease** | Peso asignado a una arista para que la subdivisión la respete como un borde duro. Alternativa a los supporting loops. Atajo: `Shift + E` en Edit Mode. |
| **Modifier Stack** | La lista ordenada de modificadores aplicados a un objeto. El orden es importante: Blender los ejecuta de arriba a abajo. |
| **Mirror** | Modificador que duplica la geometría reflejada en uno o más ejes, respecto al origen del objeto o un objeto de referencia. |
| **Non-Destructive Workflow** | Flujo de trabajo donde las modificaciones (modificadores, procedurales) se mantienen como parámetros editables en lugar de ser convertidos en geometría permanente. |
| **Realtime** | Nivel de subdivisión visible en el viewport. Separado del nivel de Render para no ralentizar el trabajo. |
| **Render (SubSurf)** | Nivel de subdivisión usado solo al renderizar. Puede ser mayor que el nivel de viewport. |
| **Solidify** | Modificador que añade grosor a una superficie 2D (plano, curva), creando un sólido. Controla grosor, offset y si se cierran los bordes. |
| **Supporting Loops** | Edge loops añadidos cerca de los bordes de un mesh para que el modificador Subdivision Surface no los redondee. Controlan la "dureza" del borde subdividido. |
| **Subdivision Surface (SubSurf)** | Modificador que subdivide y suaviza el mesh aplicando el algoritmo Catmull-Clark. Crea geometría suave a partir de low-poly. |
| **Viewport Shading** | Modo de visualización del viewport. En el contexto de modificadores: el modificador puede mostrarse o no en el viewport independientemente del render. |
| **Weld** | Modificador que fusiona vértices cercanos automáticamente (equivalente paramétrico de Merge by Distance). Útil combinado con Mirror. |
