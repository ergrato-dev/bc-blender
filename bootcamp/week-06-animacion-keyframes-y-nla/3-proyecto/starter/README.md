# Starter — Proyecto Semana 06: El Péndulo BC

## Punto de Partida

Este proyecto se construye desde una **escena en blanco** en Blender.

Crea un nuevo archivo (`Ctrl+N > General`) y guárdalo como `pendulo-bc.blend`
antes de empezar.

---

## Checklist de Construcción

Sigue el orden del `README.md` del proyecto:

- [ ] **Paso 1** — Escena: pivot (Empty), brazo (Cylinder), peso (Sphere), soporte
- [ ] **Paso 2** — 5 keyframes de rotación en `Pendulum.Pivot` (frames 1, 13, 25, 37, 49)
- [ ] **Paso 3** — FCurve ajustada: Vector en extremos, Auto en centros
- [ ] **Paso 4** — Action `pendulum_swing` con Fake User + NLA Strip (Repeat 2.5)
- [ ] **Paso 5** — Custom property `amplitude` + Driver expression `amplitude * 0.5236`
- [ ] **Paso 6** — Video renderizado (120 frames, 24fps)

---

## Referencia Rápida de Atajos

| Acción | Atajo |
|--------|-------|
| Insertar keyframe | `I > Rotation` |
| Ir a frame específico | Clic en Timeline + escribe el número |
| Abrir Graph Editor | Tab en la barra de workspaces → Animation |
| Cambiar tipo de handle | `V` en Graph Editor |
| Push Down (NLA) | Botón ▼ junto al nombre de Action |
| Añadir custom property | Object Properties → Custom Properties → New |
| Añadir driver | Click derecho sobre el campo → Add Driver |
| Render animación | `Ctrl+F12` |
| Preview render (OpenGL) | `Ctrl+Shift+F12` |

---

## Verificar con bpy

Abre la consola Python y pega este snippet para verificar que el péndulo
está configurado correctamente:

```python
import bpy

pivot = bpy.data.objects.get("Pendulum.Pivot")

if not pivot:
    print("ERROR: No se encuentra 'Pendulum.Pivot'")
else:
    anim = pivot.animation_data
    print(f"Objeto: {pivot.name}")

    # Keyframes
    if anim and anim.action:
        fc_list = [fc for fc in anim.action.fcurves
                   if fc.data_path == "rotation_euler" and fc.array_index == 1]
        if fc_list:
            fc = fc_list[0]
            print(f"FCurve Rotation Y: {len(fc.keyframe_points)} keyframes")
            for kp in fc.keyframe_points:
                import math
                print(f"  Frame {kp.co.x:.0f}: {math.degrees(kp.co.y):.1f}°")
        else:
            print("WARNING: No hay FCurve de Rotation Y")
    else:
        print("WARNING: Sin animation data / action")

    # NLA Strips
    if anim and anim.nla_tracks:
        print(f"\nNLA Tracks: {len(anim.nla_tracks)}")
        for track in anim.nla_tracks:
            for strip in track.strips:
                print(f"  Strip: {strip.name} | Repeat: {strip.repeat}")
    else:
        print("WARNING: Sin NLA tracks")

    # Driver
    if anim and anim.drivers:
        print(f"\nDrivers: {len(anim.drivers)}")
        for drv in anim.drivers:
            print(f"  {drv.data_path} → expr: '{drv.driver.expression}'")
    else:
        print("WARNING: Sin drivers")

    # Custom property
    if "amplitude" in pivot:
        print(f"\nCustom property 'amplitude': {pivot['amplitude']:.2f}")
    else:
        print("WARNING: Custom property 'amplitude' no encontrada")
```
