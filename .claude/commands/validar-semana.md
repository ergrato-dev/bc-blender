Valida que la semana indicada tenga la estructura y contenido mínimo requerido.

## Uso

```
/validar-semana <número>
```

**Ejemplo:** `/validar-semana 09`

## Lo que debes verificar

### 1. Estructura de carpetas

Busca la carpeta `bootcamp/week-<NN>-*/` y verifica que existan:

- [ ] `README.md`
- [ ] `rubrica-evaluacion.md`
- [ ] `0-assets/` (puede estar vacía o con .gitkeep)
- [ ] `1-teoria/` con al menos 1 archivo `.md`
- [ ] `2-ejercicios/` con al menos 1 subdirectorio
- [ ] `3-proyecto/README.md`
- [ ] `3-proyecto/starter/` (con al menos 1 archivo)
- [ ] `4-recursos/README.md`
- [ ] `5-glosario/README.md`

### 2. README.md de la semana

Verifica que contenga estas secciones (busca por encabezados `##`):

- [ ] Objetivos de Aprendizaje
- [ ] Requisitos Previos
- [ ] Estructura de la Semana
- [ ] Contenidos (tabla de teoría)
- [ ] Ejercicios Guiados
- [ ] Proyecto Semanal
- [ ] Distribución del Tiempo
- [ ] Entregables
- [ ] Criterios de Evaluación
- [ ] Navegación

### 3. Contenido mínimo

- [ ] `1-teoria/` tiene al menos 3 archivos `.md`
- [ ] `2-ejercicios/` tiene al menos 2 subdirectorios
- [ ] Cada ejercicio tiene `README.md` y carpeta `starter/`
- [ ] `5-glosario/README.md` tiene al menos 5 términos

### 4. Assets

- [ ] Todo SVG en `0-assets/` está vinculado en al menos un archivo de teoría
- [ ] No hay SVGs huérfanos (existentes pero no referenciados)

### 5. Consistencia del curriculum

- [ ] El tema de la semana coincide con el definido en `CLAUDE.md`
- [ ] La navegación apunta correctamente a la semana anterior y siguiente

## Formato de reporte

Presenta el resultado como:

```
## Validación — Semana NN: [Título]

### ✅ Aprobado
- [lista de items que pasan]

### ❌ Faltante o incorrecto
- [lista de items que fallan, con ruta exacta]

### ⚠️ Advertencias
- [items opcionales pero recomendados]

### Resultado: APROBADO / RECHAZADO
```

Si hay items faltantes, pregunta si quieres que los cree automáticamente.
