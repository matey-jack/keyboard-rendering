"""Smoke test for the Blender pipeline: builds three keycaps and renders them.

Run headless with:
    blender --background --factory-startup --python smoke_test.py

Scene units are keycap units (1.0 = 19.05 mm), so a 1u cap is 1.0 wide.
"""

import math
import os

import bpy
from mathutils import Vector

CAP_SIZE = 0.93  # a 1u cap is slightly smaller than its 1u cell, leaving a gap
CAP_HEIGHT = 0.5

# (label colour as KLE hex, width in units) for one row of keys
KEYS = [("#c6b07c", 1.5), ("#faf5eb", 1.0), ("#729bac", 1.0)]

OUT_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "render", "smoke_test.png")


def srgb_to_linear(c):
    """KLE gives sRGB hex; Blender colour sockets want linear values."""
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def hex_to_rgba(value):
    value = value.lstrip("#")
    r, g, b = (int(value[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return (srgb_to_linear(r), srgb_to_linear(g), srgb_to_linear(b), 1.0)


def clear_scene():
    for obj in list(bpy.data.objects):
        bpy.data.objects.remove(obj, do_unlink=True)


def make_material(name, hex_colour):
    mat = bpy.data.materials.new(name)
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = hex_to_rgba(hex_colour)
    bsdf.inputs["Roughness"].default_value = 0.55
    return mat


def add_keycap(x, width, hex_colour):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=(x, 0.0, CAP_HEIGHT / 2))
    cap = bpy.context.object
    cap.scale = (width - (1.0 - CAP_SIZE), CAP_SIZE, CAP_HEIGHT)
    bpy.ops.object.transform_apply(scale=True)

    bevel = cap.modifiers.new("Bevel", "BEVEL")
    bevel.width = 0.06
    bevel.segments = 4

    cap.data.materials.append(make_material(f"cap_{hex_colour}", hex_colour))
    return cap


def add_camera(target):
    cam_data = bpy.data.cameras.new("Camera")
    cam_data.lens = 50
    cam = bpy.data.objects.new("Camera", cam_data)
    bpy.context.collection.objects.link(cam)
    cam.location = Vector((target.x - 1.5, -4.0, 3.0))
    cam.rotation_euler = (cam.location - target).to_track_quat("Z", "Y").to_euler()
    bpy.context.scene.camera = cam


def add_lights():
    sun_data = bpy.data.lights.new("Sun", "SUN")
    sun_data.energy = 4.0
    sun = bpy.data.objects.new("Sun", sun_data)
    bpy.context.collection.objects.link(sun)
    sun.rotation_euler = (math.radians(50), 0.0, math.radians(35))

    bpy.context.scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.6


def configure_render():
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 64
    scene.render.resolution_x = 960
    scene.render.resolution_y = 540
    scene.render.film_transparent = False
    scene.render.filepath = OUT_PATH


def main():
    clear_scene()

    x = 0.0
    for hex_colour, width in KEYS:
        add_keycap(x + width / 2, width, hex_colour)
        x += width

    bpy.ops.mesh.primitive_plane_add(size=40, location=(0, 0, 0))
    bpy.context.object.data.materials.append(make_material("desk", "#1a1a1a"))

    add_camera(Vector((x / 2, 0.0, 0.0)))
    add_lights()
    configure_render()

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    bpy.ops.render.render(write_still=True)
    print(f"[smoke_test] wrote {OUT_PATH}")


main()
