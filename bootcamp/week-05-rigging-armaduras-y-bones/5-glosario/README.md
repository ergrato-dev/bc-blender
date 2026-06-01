# Glosario — Semana 05

Términos de rigging, armaduras y cinemática para artistas 3D.

---

| Término | Definición |
|---------|-----------|
| **Action** | Bloque de datos que almacena las animaciones (keyframes) de una armadura. Una acción puede reutilizarse en múltiples personajes con el mismo rig. |
| **Armature** | Objeto de Blender que contiene todos los bones de un rig. Equivale al "esqueleto" del personaje. En bpy: `bpy.data.armatures`. |
| **Bone** | Elemento individual de una armadura. Tiene un head (inicio) y un tail (fin) y puede tener children (huesos hijos). |
| **Bone Chain** | Secuencia de bones conectados donde el tail de cada bone es el head del siguiente. |
| **Bone Roll** | Rotación del bone alrededor de su eje longitudinal (eje Y local). Afecta a la orientación del eje X e Z del bone. |
| **Connected** | Propiedad de un bone que hace que su head esté unido al tail de su parent. Modifica el parent implica mover el child. |
| **Control Bone** | Bone no-deformante cuyo propósito es controlar a otros bones mediante constraints. No deforma el mesh directamente. |
| **Copy Rotation** | Bone constraint que copia la rotación de otro bone (el target). El bone seguirá la rotación del target. |
| **Deform Bone** | Bone que deforma el mesh cuando se mueve. Los deform bones activan la opción "Deform" en sus propiedades. |
| **Edit Mode (armadura)** | Modo de edición de la armadura donde se edita la forma y jerarquía de los bones (posición de head/tail). |
| **Envelope** | Zona de influencia esférica de un bone sobre los vértices del mesh. Alternativa al weight painting. |
| **FK (Forward Kinematics)** | Sistema donde cada bone se rota individualmente desde la raíz hasta la punta. Intuitivo pero lento para poses complejas. |
| **Head** | El punto de inicio de un bone (el extremo más delgado en la representación octaédrica). |
| **IK (Inverse Kinematics)** | Sistema donde se mueve el extremo de la cadena y los bones intermedios se calculan automáticamente. |
| **IK Chain** | Número de bones que participan en la resolución IK desde el bone objetivo hasta la raíz. |
| **IK Target** | Objeto o bone vacío que actúa como destino de la cadena IK. La cadena se estira hacia él. |
| **Limit Rotation** | Bone constraint que restringe la rotación del bone a rangos definidos en cada eje. |
| **Pole Target** | Objeto o bone que indica la dirección hacia la que apuntan las articulaciones intermedias en una cadena IK (el codo, la rodilla). |
| **Pose Mode** | Modo donde se mueven y rotan los bones para crear poses. Los movimientos son relativos a la rest pose. |
| **Rest Pose** | La pose por defecto de la armadura, definida en Edit Mode. Es la base sobre la que se calculan todas las transformaciones. |
| **Root Bone** | El bone más alto en la jerarquía de la armadura. Moverlo mueve todo el rig. |
| **Tail** | El punto de fin de un bone (el extremo más ancho en la representación octaédrica). |
| **Track To** | Bone constraint que hace que el bone apunte siempre hacia un objeto o bone target. |
| **Weight Painting** | Proceso de asignar la influencia de cada bone sobre los vértices del mesh con un pincel en modo Weight Paint. |
