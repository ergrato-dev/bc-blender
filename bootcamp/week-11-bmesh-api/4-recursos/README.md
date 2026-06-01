# Recursos — Semana 11

## Documentación Oficial de Blender

- **bmesh — módulo principal**
  `https://docs.blender.org/api/current/bmesh.html`

- **bmesh.types — BMesh, BMVert, BMEdge, BMFace, BMLoop**
  `https://docs.blender.org/api/current/bmesh.types.html`

- **bmesh.ops — todas las operaciones**
  `https://docs.blender.org/api/current/bmesh.ops.html`

- **bmesh.utils — utilidades adicionales**
  `https://docs.blender.org/api/current/bmesh.utils.html`

---

## Atajos BMesh de la Semana

```python
import bpy, bmesh, math, mathutils

# ── Flujo A completo (Object Mode) ──────────────────────────
def with_bmesh_object(obj: bpy.types.Object):
    bm = bmesh.new()
    try:
        bm.from_mesh(obj.data)
        yield bm
        bm.to_mesh(obj.data)
        obj.data.update()
    finally:
        bm.free()
# (se usaría como context manager con 'with', aquí como referencia de patrón)


# ── Flujo B completo (Edit Mode) ─────────────────────────────
def edit_mode_bmesh(obj: bpy.types.Object) -> bmesh.types.BMesh:
    """Solo llama en Edit Mode."""
    bm = bmesh.from_edit_mesh(obj.data)
    # ... editar bm ...
    bmesh.update_edit_mesh(obj.data)
    bm.free()
    return bm


# ── Estadísticas rápidas ────────────────────────────────────
def mesh_stats(obj: bpy.types.Object) -> dict:
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    stats = {
        "verts": len(bm.verts),
        "edges": len(bm.edges),
        "faces": len(bm.faces),
        "quads": sum(1 for f in bm.faces if len(f.verts) == 4),
        "tris":  sum(1 for f in bm.faces if len(f.verts) == 3),
        "ngons": sum(1 for f in bm.faces if len(f.verts) > 4),
        "manifold": all(e.is_manifold for e in bm.edges),
        "z_min": min((v.co.z for v in bm.verts), default=0),
        "z_max": max((v.co.z for v in bm.verts), default=0),
    }
    bm.free()
    return stats


# ── Crear grid con desplazamiento ────────────────────────────
def make_sine_terrain(name: str, n: int, freq: float, amp: float):
    bm = bmesh.new()
    try:
        bmesh.ops.create_grid(bm, x_segments=n, y_segments=n, size=1.0)
        uv = bm.loops.layers.uv.verify()
        for vert in bm.verts:
            vert.co.z = math.sin(vert.co.x * freq) * math.cos(vert.co.y * freq) * amp
        for face in bm.faces:
            for loop in face.loops:
                loop[uv].uv = (loop.vert.co.x * 0.5 + 0.5, loop.vert.co.y * 0.5 + 0.5)
        bm.normal_update()
        mesh = bpy.data.meshes.new(name + "_mesh")
        bm.to_mesh(mesh)
        mesh.update()
    finally:
        bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    return obj


# ── Extrude helper ───────────────────────────────────────────
def extrude_faces_up(bm: bmesh.types.BMesh,
                     faces: list,
                     amount: float) -> list:
    """Extruye faces y las mueve amount en Z. Retorna los nuevos verts."""
    ret = bmesh.ops.extrude_face_region(bm, geom=faces)
    new_verts = [g for g in ret["geom"] if isinstance(g, bmesh.types.BMVert)]
    bmesh.ops.translate(bm, verts=new_verts,
                        vec=mathutils.Vector((0, 0, amount)))
    return new_verts
```

---

## Lecturas Complementarias

- **Blender Python API — Working with bmesh** `https://docs.blender.org/api/current/info_tips_and_tricks.html`
- **CG Python** (YouTube) — tutoriales de BMesh procedural
- **Blender StackExchange** — búsqueda `bmesh.ops` para casos específicos
