# Glosario — Semana 09

Términos fundamentales de la API de Python de Blender.

---

| Término | Definición |
|---------|-----------|
| **Autocompletar (Tab)** | En la consola Python de Blender, `Tab` lista todos los atributos disponibles del objeto actual. Herramienta principal para explorar la API. |
| **bpy** | El módulo Python de Blender. Toda la API se accede a través de `import bpy`. No está disponible fuera del intérprete de Blender. |
| **bpy.context** | Namespace que refleja el estado actual de la UI de Blender: objeto activo, selección, modo, escena activa. Cambia dinámicamente con la interacción del usuario. |
| **bpy.data** | Namespace global con acceso a todos los ID blocks del archivo .blend: objetos, mallas, materiales, escenas, imágenes, etc. Independiente del estado de la UI. |
| **bpy.ops** | Namespace de operadores: las funciones Python equivalentes a cada botón y atajo de teclado de la UI de Blender. |
| **bpy.types** | Namespace con las definiciones de todas las clases de Blender (Object, Mesh, Material, etc.). Se usa para type hints y para definir clases propias en semanas 13+. |
| **Developer Extras** | Opción en `Preferences > Interface` que activa los Python tooltips en la UI de Blender, mostrando el código Python de cada elemento al hacer hover. |
| **dir()** | Función Python que retorna una lista de todos los atributos de un objeto. Esencial para explorar objetos `bpy` desconocidos. |
| **ID Block** | La unidad fundamental de datos de Blender. Cada ID block tiene un nombre único dentro de su tipo y puede ser referenciado desde múltiples lugares. Tipos: Object, Mesh, Material, Scene, Image, etc. |
| **Info Editor** | Editor de Blender que registra todas las operaciones recientes como código Python. La herramienta más directa para aprender la correspondencia UI → Python. |
| **Namespace plano** | `bpy.data` es plano porque todas las colecciones de datos están al mismo nivel (`bpy.data.objects`, `bpy.data.meshes`, etc.), aunque los datos entre sí formen jerarquías. |
| **obj.data** | En un `bpy.types.Object`, `.data` apunta al ID block que contiene los datos específicos del tipo: `Mesh` si `obj.type == 'MESH'`, `Light` si `obj.type == 'LIGHT'`, etc. |
| **obj.select_get()** | Método de `bpy.types.Object` que retorna `True` si el objeto está seleccionado en el viewport activo. Par con `obj.select_set(bool)`. |
| **Operador** | En Blender, una operación atómica registrada en el historial de undo. Cada operador tiene un `bl_idname` y se llama via `bpy.ops.<modulo>.<nombre>()`. |
| **REPL** | Read-Eval-Print Loop. El patrón de la consola interactiva: leer una expresión, evaluarla, imprimir el resultado, repetir. La consola Python de Blender es un REPL. |
| **RuntimeError (ops)** | Error que lanza un operador cuando el contexto no es el correcto (sin objeto activo, modo incorrecto, etc.). Se previene con `context.temp_override()`. |
| **Script Editor** | El editor de texto de Blender que permite escribir y ejecutar scripts `.py`. Los scripts se guardan dentro del `.blend` o se vinculan externamente. |
| **temp_override()** | Context manager de `bpy.context` (Blender 4.0+) que sobreescribe propiedades del contexto temporalmente para el bloque `with`. Reemplaza el dict override de APIs anteriores. |
| **view_layer.objects.active** | La propiedad correcta para cambiar el objeto activo desde un script: `bpy.context.view_layer.objects.active = obj`. `bpy.context.active_object` es read-only. |
| **{'FINISHED'}** | Valor de retorno de un operador que indica éxito. Los operadores también pueden retornar `{'CANCELLED'}`, `{'RUNNING_MODAL'}` o `{'PASS_THROUGH'}`. |
