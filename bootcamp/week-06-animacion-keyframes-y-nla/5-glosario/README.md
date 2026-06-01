# Glosario — Semana 06

Términos del sistema de animación de Blender.

---

| Término | Definición |
|---------|-----------|
| **Action** | Bloque de datos que almacena un conjunto de FCurves (animación). Un objeto puede tener múltiples actions y cambiar entre ellas. En bpy: `obj.animation_data.action`. |
| **Bézier** | Modo de interpolación de FCurves que usa handles para crear curvas suaves. La interpolación más usada en animación orgánica. |
| **Constant** | Modo de interpolación donde el valor no cambia entre keyframes — salta instantáneamente. Útil para switches on/off, visibilidad. |
| **Dope Sheet** | Editor que muestra todos los keyframes de la escena o el objeto activo como diamantes en una línea de tiempo. Permite mover y escalar keyframes. |
| **Driver** | Sistema que controla el valor de una propiedad mediante una expresión Python o la transformación de otro objeto. Permite animación procedural. |
| **F-Modifier** | Modificador de FCurve que afecta a toda la curva: Cycles (loop infinito), Noise (variación aleatoria), Stepped (pasos discretos). |
| **FCurve** | Función Curva — la curva de animación de una propiedad específica. Cada eje de rotación, posición o escala tiene su propia FCurve. En bpy: `action.fcurves`. |
| **Frame** | Unidad básica del tiempo en animación. En Blender se trabaja normalmente a 24fps (cine) o 30fps (TV/web). |
| **FPS (Frames Per Second)** | Velocidad de reproducción. 24fps = cine estándar, 30fps = TV/web, 60fps = juegos fluidos. |
| **Graph Editor** | Editor donde se visualizan y editan las FCurves como gráficas. Permite ajustar handles Bézier para controlar la velocidad de la animación. |
| **Handle** | Los puntos de control de la curva Bézier en el Graph Editor. Controlan la suavidad y dirección de la transición entre keyframes. |
| **Interpolation** | Cómo calcula Blender los valores entre dos keyframes. Las opciones son: Bézier, Linear, Constant y otras. |
| **Keyframe** | Un fotograma donde se guarda el valor de una propiedad. Blender interpola automáticamente entre keyframes. |
| **Linear** | Modo de interpolación donde el valor cambia a velocidad constante entre keyframes. Sin aceleración ni desaceleración. |
| **NLA Editor** | Non-Linear Animation Editor — permite combinar, mezclar y reordenar Actions como capas de audio. |
| **NLA Strip** | Una Action colocada en el NLA Editor como un bloque. Puede escalarse, repetirse y mezclarse con otros strips. |
| **Pivot Point (animación)** | El frame respecto al cual se escalan keyframes en el Dope Sheet o Graph Editor. |
| **Pose** | La posición de todos los bones de una armadura en un frame específico. Se almacena en la Action como keyframes de bones. |
| **Sampling** | Proceso de convertir una animación en keyframes a intervalos regulares. Útil para exportar o simplificar animaciones complejas. |
| **Timing** | El ritmo de la animación — cuándo ocurren los movimientos. Fundamental para que la animación se sienta natural. |
| **Track** | Capa en el NLA Editor donde se colocan NLA Strips. Un objeto puede tener múltiples tracks. |
| **Variable (driver)** | Una fuente de datos para el driver: la transformación de un objeto, el valor de una propiedad, etc. |
