Crea el scaffolding completo para la semana indicada en el bootcamp Blender 5.

## Uso

```
/nueva-semana <número> <slug>
```

**Ejemplo:** `/nueva-semana 09 bpy-data-context-ops`

## Lo que debes hacer

1. Determina el tema de la semana consultando el curriculum en `CLAUDE.md`.
   El número de semana define exactamente qué se enseña.

2. Crea la siguiente estructura en `bootcamp/`:

```
bootcamp/week-<NN>-<slug>/
├── README.md
├── rubrica-evaluacion.md
├── 0-assets/
│   └── .gitkeep
├── 1-teoria/
│   └── .gitkeep
├── 2-ejercicios/
│   └── .gitkeep
├── 3-proyecto/
│   ├── README.md
│   └── starter/
│       └── .gitkeep
├── 4-recursos/
│   └── README.md
└── 5-glosario/
    └── README.md
```

3. Genera el `README.md` de la semana con esta estructura completa:
   - Título y descripción del tema
   - Objetivos de aprendizaje (al menos 4, concretos y medibles)
   - Requisitos previos (qué semanas anteriores son necesarias)
   - Estructura de la semana (árbol de carpetas)
   - Tabla de contenidos de teoría (# | Tema | Duración | Archivo)
   - Tabla de ejercicios guiados (# | Ejercicio | Duración | Carpeta)
   - Descripción del proyecto semanal
   - Distribución del tiempo (tabla: Actividad | Horas | % — total 6h)
   - Entregables
   - Criterios de evaluación (tabla con los 3 tipos)
   - Navegación ← semana anterior | inicio | semana siguiente →

4. Genera la `rubrica-evaluacion.md` con:
   - Conocimiento (30%) — criterios para el quiz
   - Desempeño (40%) — criterios para los ejercicios
   - Producto (30%) — criterios para el proyecto

5. Genera el `5-glosario/README.md` con los términos clave de la semana (al menos 6),
   ordenados alfabéticamente, con definición breve y ejemplo de código si aplica.

6. Genera el `4-recursos/README.md` con:
   - Links a documentación oficial de Blender/bpy relevante al tema
   - Referencias a Blender Developer Docs
   - Recursos de aprendizaje complementarios

7. Genera el `3-proyecto/README.md` con:
   - Nombre y descripción del proyecto
   - Objetivo de aprendizaje del proyecto
   - Descripción del `starter/` (qué contiene, qué debe implementar el estudiante)
   - Criterios de éxito (cómo saber si el proyecto está completo)
   - TODOs principales

## Reglas importantes

- **Fase 1 (semanas 1–8)**: Los ejercicios son de Blender UI. Los starters son `.blend` files.
  Describe el contenido esperado del `.blend` pero no lo generes (es binario).
  Crea en su lugar un `starter/README.md` que describe el archivo que el instructor debe proveer.

- **Fases 2–4 (semanas 9–36)**: Los ejercicios son scripts `.py` con código comentado
  para descomentar. Genera el contenido del `starter/script.py`.

- **No crear `week-NN-header.svg`** — solo SVGs de contenido educativo (diagramas de teoría).

- No generes la semana completa de una sola vez.
  Entrega en este orden y espera confirmación:
  1. Estructura + README + rubrica + glosario + recursos
  2. Archivos de 1-teoria/ (uno por uno)
  3. Carpetas de 2-ejercicios/ (una por una)
  4. Proyecto en 3-proyecto/ + SVGs de 0-assets/

- Consulta siempre el `CLAUDE.md` del proyecto para verificar el tema exacto de la semana.
