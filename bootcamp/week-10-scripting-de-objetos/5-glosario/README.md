# Glosario — Semana 10

Términos de scripting de objetos, geometría y colecciones en bpy.

---

| Término | Definición |
|---------|-----------|
| **API Directa** | El enfoque de usar `bpy.data.objects.new()` + `collection.objects.link()` para crear objetos, en lugar de `bpy.ops`. Más rápido, sin contexto, sin historial de undo. |
| **bpy.data.collections** | Colección global de todos los ID blocks de tipo `Collection` del archivo. Independiente de qué colecciones están enlazadas a qué escenas. |
| **bpy.data.meshes.new()** | Crea un nuevo ID block de malla vacío. El objeto no existe todavía; es solo el contenedor de datos de geometría. |
| **bpy.data.objects.new(name, data)** | Crea un nuevo objeto vinculado al data block `data` (mesh, light, camera, etc.). El objeto no está en ninguna colección hasta que se llame a `link()`. |
| **collection.children.link(col)** | Enlaza una colección como hija de otra, creando la jerarquía visible en el Outliner. |
| **collection.objects.link(obj)** | Enlaza un objeto a una colección para que aparezca en el viewport y en el Outliner bajo esa colección. |
| **do_unlink=True** | Parámetro de `bpy.data.objects.remove()` que desvincula el objeto de todas las colecciones antes de eliminarlo. Sin este parámetro, puede quedar referenciado. |
| **from_pydata(verts, edges, faces)** | Método de `bpy.types.Mesh` que construye la geometría a partir de listas Python. `verts` son tuplas (x,y,z); `faces` son tuplas de índices de vértices. |
| **Gimbal Lock** | Problema de las rotaciones Euler donde dos ejes se alinean y se pierde un grado de libertad. Se evita usando Quaternion para animaciones complejas. |
| **Huérfano (ID block)** | Un ID block sin usuarios. Una malla sin ningún objeto que la referencie. Los huérfanos se eliminan al cerrar Blender pero ensucian `bpy.data` mientras existe la sesión. |
| **mathutils.Euler** | Clase de rotación con tres ángulos (x, y, z) en radianes y un orden de aplicación ('XYZ', 'ZYX', etc.). |
| **mathutils.Matrix** | Matriz 3×3 o 4×4. La matriz 4×4 `matrix_world` de un objeto combina posición, rotación y escala en una sola estructura. |
| **mathutils.Vector** | Vector 2D, 3D o 4D. Soporta operaciones aritméticas, producto escalar, vectorial, normalización y distancia. |
| **matrix_parent_inverse** | Propiedad de un objeto hijo que almacena la inversa de la matriz mundo del padre en el momento de establecer la relación. Permite "Keep Transform" al hacer parenting. |
| **matrix_world** | La transformación completa de un objeto en el espacio mundial (global), incluyendo la influencia del padre. Es una `mathutils.Matrix` de 4×4. |
| **mesh.update()** | Recalcula las normales, índices y datos de visualización de una malla después de modificar su geometría. Obligatorio después de `from_pydata()`. |
| **mesh.validate()** | Verifica que la geometría de una malla es consistente (no hay faces inválidas, etc.). Retorna `True` si encontró y corrigió errores. Opcional pero recomendable. |
| **mesh.users** | Número de objetos que referencian esta malla. Si `mesh.users == 0` la malla es huérfana y se puede eliminar de forma segura. |
| **obj.dimensions** | Vector (x, y, z) con las dimensiones del bounding box del objeto en espacio mundial. Útil para verificar la geometría de objetos creados por script. |
| **obj.parent** | El objeto padre de este objeto. Si `obj.parent` es `None`, el objeto no tiene padre y sus coordenadas son en espacio mundial. |
| **obj.users_collection** | Lista de colecciones que contienen este objeto. Un objeto puede pertenecer a múltiples colecciones simultáneamente. |
| **Procedural** | Generado por código a partir de parámetros, en lugar de modelado manualmente. El City Generator es un ejemplo: los edificios se crean a partir de filas, columnas, espaciado y seed. |
| **random.seed()** | Fija el estado del generador de números aleatorios. Con el mismo seed, `random.uniform()` siempre genera la misma secuencia — garantiza reproducibilidad. |
| **scene.collection** | La colección raíz de la escena activa (Master Collection). Todo objeto que se vea en el viewport debe estar en esta colección o en una de sus hijas. |
| **Winding Order** | El orden en que se listan los vértices de una cara determina la dirección de la normal. Orden antihorario visto desde afuera → normal hacia afuera (correcto). |
