"""PuttClub library export v2: lightweight GLB (subdiv level<=1) + Cycles preview 800px.
Deletes objects of other scenes before export/render to save memory.
Run: blender -b --python export_library2.py   (env ONLY=substr to filter, SKIP_EXISTING=1)
"""
import bpy, os, json
from mathutils import Vector

SRC_DIR = "/home/user/google_drive"
REPO = "/home/user/puttclub-3d-library"
MODELS = os.path.join(REPO, "public/models")
PREVIEWS = os.path.join(REPO, "public/previews")
os.makedirs(MODELS, exist_ok=True); os.makedirs(PREVIEWS, exist_ok=True)
META_OUT = os.path.join(REPO, "assets_meta.json")

ASSETS = [
    ("panatta-1fo086",            "PUTT_CLUB_PANATTA_1FO086.blend",        "Panatta 1FO086"),
    ("press-incline-2x25kg",      "PUTT_CLUB_PRESS_INCLINE_2x25kg.blend",  "Incline Press"),
    ("press-flat",                "PUTT_CLUB_PRESS_FLAT_v1.blend",         "Flat Press"),
    ("press-seated-flat",         "PUTT_CLUB_PRESS_MACHINES_v2.blend",     "01 |"),
    ("press-seated-incline",      "PUTT_CLUB_PRESS_MACHINES_v2.blend",     "02 |"),
    ("press-seated-decline",      "PUTT_CLUB_PRESS_MACHINES_v2.blend",     "03 |"),
    ("press-lying-flat",          "PUTT_CLUB_PRESS_MACHINES_v2.blend",     "04 |"),
    ("press-lying-incline",       "PUTT_CLUB_PRESS_MACHINES_v2.blend",     "05 |"),
    ("press-decline-power-smith", "PUTT_CLUB_PRESS_MACHINES_v2.blend",     "06 |"),
    ("smith-001-with-bench",      "PUTT_CLUB_SMITH_v1.blend",              "SMITH"),
    ("barbells-collection",       "PUTT_CLUB_BARBELLS_v1.blend",           "Barbells"),
    ("plates-collection",         "PUTT_CLUB_PLATES_v2.blend",             "PLATE COLLECTION"),
]
EXCLUDE_KEYS = ("studio", "seamless", "floor", "podium", "camera", "fill", "rim", "support")

def scene_bbox(scene):
    dg = bpy.context.evaluated_depsgraph_get()
    mins = Vector((1e9,)*3); maxs = Vector((-1e9,)*3); found = False
    for ob in scene.objects:
        if ob.type not in ("MESH", "CURVE", "FONT"): continue
        if any(k in ob.name.lower() for k in EXCLUDE_KEYS): continue
        if ob.hide_render: continue
        ev = ob.evaluated_get(dg)
        for corner in ev.bound_box:
            w = ev.matrix_world @ Vector(corner)
            mins = Vector(map(min, mins, w)); maxs = Vector(map(max, maxs, w)); found = True
    return (mins, maxs) if found else (None, None)

def look_at(cam_ob, target):
    d = Vector(target) - cam_ob.location
    cam_ob.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()

def prepare_scene(scene):
    """Keep only this scene's objects; clamp subdiv levels to <=1; purge orphans."""
    keep = set(scene.objects)
    for ob in list(bpy.data.objects):
        if ob not in keep:
            bpy.data.objects.remove(ob, do_unlink=True)
    for ob in bpy.data.objects:
        if ob.type == "MESH":
            for m in ob.modifiers:
                if m.type == "SUBSURF":
                    m.levels = min(m.levels, 1)
                    m.render_levels = min(m.render_levels, 1)
    try:
        bpy.ops.outliner.orphans_purge(do_recursive=True)
    except Exception:
        pass

only = os.environ.get("ONLY", "")
skip_existing = os.environ.get("SKIP_EXISTING", "") == "1"
results = []
if os.path.exists(META_OUT):
    try:
        with open(META_OUT) as f: results = json.load(f)
    except Exception: results = []
done_ids = {r["id"] for r in results}

for asset_id, blend_name, scene_sub in ASSETS:
    if only and only not in asset_id: continue
    glb_path = os.path.join(MODELS, asset_id + ".glb")
    png_path = os.path.join(PREVIEWS, asset_id + ".png")
    if skip_existing and asset_id in done_ids and os.path.exists(glb_path) and os.path.exists(png_path):
        print(f"SKIP {asset_id}", flush=True); continue
    print(f"\n===== ASSET {asset_id} <- {blend_name} =====", flush=True)
    try:
        bpy.ops.wm.open_mainfile(filepath=os.path.join(SRC_DIR, blend_name))
        scene = next((s for s in bpy.data.scenes if scene_sub.lower() in s.name.lower()), bpy.data.scenes[0])
        bpy.context.window.scene = scene
        print("SCENE:", scene.name, flush=True)
        prepare_scene(scene)
        mins, maxs = scene_bbox(scene)
        if mins:
            size = tuple(round(float(maxs[i]-mins[i]),4) for i in range(3))
            center = tuple(round(float((mins[i]+maxs[i])/2),4) for i in range(3))
        else:
            size = center = None
        print("BBOX_SIZE_M:", size, "CENTER:", center, flush=True)

        bpy.ops.export_scene.gltf(filepath=glb_path, export_format="GLB",
            export_cameras=False, export_lights=False, export_yup=True, export_apply=True)
        print("GLB OK", os.path.getsize(glb_path), flush=True)

        cam = scene.camera
        if cam is None and center:
            cam_data = bpy.data.cameras.new(asset_id+"_cam")
            cam = bpy.data.objects.new(asset_id+"_cam", cam_data)
            scene.collection.objects.link(cam)
            radius = max(size)*0.5 if size else 2.0
            cam.location = Vector(center) + Vector((1.0,-1.0,0.55)).normalized()*radius*2.6
            look_at(cam, center); cam_data.lens = 40; scene.camera = cam
        scene.render.engine = "CYCLES"
        scene.cycles.samples = 16
        scene.cycles.use_denoising = True
        scene.cycles.device = "CPU"
        scene.render.resolution_x = 800; scene.render.resolution_y = 533
        scene.render.resolution_percentage = 100
        scene.render.image_settings.file_format = "PNG"
        scene.render.filepath = png_path
        bpy.ops.render.render(write_still=True)
        print("RENDER OK", os.path.getsize(png_path) if os.path.exists(png_path) else -1, flush=True)

        results = [r for r in results if r["id"] != asset_id] + [{
            "id": asset_id, "blend_file": blend_name, "scene": scene.name,
            "bbox_size_m": size, "bbox_center_m": center,
            "glb_bytes": os.path.getsize(glb_path) if os.path.exists(glb_path) else None,
            "preview_bytes": os.path.getsize(png_path) if os.path.exists(png_path) else None,
        }]
        with open(META_OUT, "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print("ASSET FAIL", asset_id, repr(e), flush=True)

print("DONE_ALL", flush=True)
