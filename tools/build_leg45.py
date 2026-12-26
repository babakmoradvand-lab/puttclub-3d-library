"""PuttClub Leg Press 45 v2 — built with the REAL PuttClub construction method:
- Mechanism/frame geometry harvested from PC-PANATTA-1FO086 file (same BEVEL+WEIGHTED_NORMAL system)
- Rematerialed with EXACT PuttClub master materials from the PRESS_INCLINE template
- Seat/backrest = actual PC-BENCH-001 contoured pads (leather/deboss/piping/stitch), transformed
- Plates = actual PC-PLATE-2500 / PC-PLATE-2000 objects from PLATES blend, instanced on horns
Run: blender -b --factory-startup --python build_leg45_v2.py
"""
import bpy, os, json, math
from mathutils import Vector, Matrix

TEMPLATE = "/home/user/google_drive/PUTT_CLUB_PRESS_INCLINE_2x25kg.blend"
PANATTA = "/home/user/google_drive/PUTT_CLUB_PANATTA_1FO086.blend"
SMITH = "/home/user/google_drive/PUTT_CLUB_SMITH_v1.blend"
PLATES = "/home/user/google_drive/PUTT_CLUB_PLATES_v2.blend"
OUT_BLEND = "/home/user/puttclub-3d-library/assets/source/PUTT_CLUB_LEG_PRESS_45_v2.blend"
OUT_GLB = "/tmp/leg45v2-raw.glb"
OUT_PNG = "/home/user/puttclub-3d-library/public/previews/leg-press-45.png"
META = "/tmp/leg45v2_meta.json"
R = math.radians

# ---------- template with exact master materials ----------
bpy.ops.wm.open_mainfile(filepath=TEMPLATE)
for ob in list(bpy.data.objects):
    bpy.data.objects.remove(ob, do_unlink=True)
tpl = bpy.data.scenes[0]; tpl.name = "Scene"
for s in list(bpy.data.scenes):
    if s is not tpl: bpy.data.scenes.remove(s)
for coll_block in (bpy.data.meshes, bpy.data.curves, bpy.data.armatures, bpy.data.cameras,
                   bpy.data.lights, bpy.data.actions, bpy.data.collections):
    for block in list(coll_block):
        if block.users == 0: coll_block.remove(block)
scene = tpl
scene.name = "PuttClub | Leg Press 45°"
scene.unit_settings.system = 'METRIC'; scene.unit_settings.length_unit = 'METERS'
M = lambda n: bpy.data.materials.get(n)
print("TEMPLATE materials:", len(bpy.data.materials), flush=True)

ASSET = "PC-LEG45-001"
def make_coll(name, parent=None):
    c = bpy.data.collections.new(name)
    (parent.children if parent else scene.collection.children).link(c)
    return c
ASSET_COLL = make_coll(f"PC_ASSET__{ASSET}")
GEO = make_coll(f"{ASSET}__GEOMETRY", ASSET_COLL)
HARD = make_coll(f"{ASSET}__HARDWARE", ASSET_COLL)
MECH = make_coll(f"{ASSET}__MECHANISM", ASSET_COLL)
MOV = make_coll(f"{ASSET}__MOVING_PARTS", ASSET_COLL)
CTRL = make_coll(f"{ASSET}__CONTROLS", ASSET_COLL)
BRAND = make_coll(f"{ASSET}__BRANDING", ASSET_COLL)
STUDIO = make_coll("PC_STUDIO__LEG45")

def link_to(ob, coll):
    for cc in list(ob.users_collection): cc.objects.unlink(ob)
    coll.objects.link(ob)
    return ob

def append_objects(path, predicate):
    before = set(bpy.data.objects)
    with bpy.data.libraries.load(path) as (df, dt):
        dt.objects = [n for n in df.objects if predicate(n)]
    new = [o for o in bpy.data.objects if o not in before]
    print(f"APPENDED {len(new)} objects from {os.path.basename(path)}", flush=True)
    return new

def unparent_keep(ob):
    mw = ob.matrix_world.copy()
    ob.parent = None
    ob.matrix_world = mw

def world_bbox(ob):
    dg = bpy.context.evaluated_depsgraph_get()
    if ob.type not in ("MESH", "CURVE", "FONT"): return None
    ev = ob.evaluated_get(dg)
    pts = [ev.matrix_world @ Vector(c) for c in ev.bound_box]
    mn = Vector(min(p[i] for p in pts) for i in range(3))
    mx = Vector(max(p[i] for p in pts) for i in range(3))
    return mn, mx

def remat(ob, mapping):
    if ob.type != 'MESH': return
    if ob.data.users > 1: ob.data = ob.data.copy()
    for i, slot in enumerate(ob.material_slots):
        if not slot.material: continue
        new = mapping(slot.material.name, ob.name)
        if new and M(new): ob.data.materials[i] = M(new)

def base_name(n):
    return n[:-4] if n.endswith(tuple(f".{i:03d}" for i in range(1000))) and n[-4] == '.' else n

# ================= 1) PANATTA mechanism/frame geometry -> PuttClub materials =================
EXCLUDE = ("SEAT_CUSHION", "SEAT_DENSITY", "BACKREST_PAD", "BACKREST_DENSITY",
           "MODEL_LABEL", "PROJECT_LABEL", "MODEL_PLATE", "STUDIO")
pan = append_objects(PANATTA, lambda n: (n.startswith("PC_PANATTA_") and not any(x in n for x in EXCLUDE))
                     or n in ("PC_ROOT__PC-PANATTA-1FO086", "PC_CONTROLS__PC-PANATTA-1FO086"))

def pan_map(mat_name, ob_name):
    if mat_name == "PC_MAT__PANATTA_GRAPHITE": return "PC_MAT__FOREST_METAL"
    if mat_name == "PC_MAT__PANATTA_STEEL":
        return "PC_MAT__GOLD_HARDWARE" if "LINEAR_RAIL" in ob_name else "PC_MAT__BAR_CHROME"
    if mat_name == "PC_MAT__PANATTA_DARK_STEEL": return "PC_MAT__FRAME"
    if mat_name == "PC_MAT__PANATTA_TEXTURED_BLACK": return "PC_MAT__RUBBER"
    if mat_name == "PC_MAT__PANATTA_SAFETY_RED":
        return "PC_MAT__RUBBER" if ("GRIP" in ob_name or "SAFETY_STOP_BLOCK" in ob_name) else "PC_MAT__GOLD_HARDWARE"
    if mat_name in ("PC_MAT__PANATTA_UPHOLSTERY", "PC_MAT__PANATTA_VARIABLE_DENSITY"): return "PC_MAT__LEATHER"
    return None

for ob in pan:
    remat(ob, pan_map)
    # sort into PC-LEG45 collections by role keywords
    nm = ob.name
    if any(k in nm for k in ("SLED", "CARRIAGE", "FOOTPLATE", "WHEEL")): tgt = MOV
    elif any(k in nm for k in ("HORN", "COLLARS", "COLLAR", "PIN", "BOLT", "BEARING", "DETENT", "LOCKPIN", "GRIP")): tgt = HARD
    elif any(k in nm for k in ("RAIL", "SAFETY_STOP", "LATCH", "START")): tgt = MECH
    elif ob.type == 'EMPTY': tgt = CTRL
    else: tgt = GEO
    link_to(ob, tgt)
    if "HORN" in nm:
        bb = world_bbox(ob)
        if bb: print("HORN BBOX:", nm, tuple(round(v,2) for v in bb[0]), tuple(round(v,2) for v in bb[1]), flush=True)

# ================= 2) Real PC-BENCH-001 contoured pads -> leg-press seat =================
bench = append_objects(SMITH, lambda n: n.startswith("SEAT |") or n.startswith("BACK |") or n in ("SEAT_PIVOT", "BACKREST_PIVOT"))
for ob in bench:
    link_to(ob, BRAND if ob.type == 'CURVE' else GEO)
bpy.context.view_layer.update()
for ob in bench:
    if ob.type != 'EMPTY': unparent_keep(ob)
    remat(ob, lambda mn, _nm: base_name(mn) if M(base_name(mn)) and base_name(mn) != mn else None)
bpy.context.view_layer.update()
# transform: source bench (length +Y back, width X) -> Panatta seat (back +X, width Y)
_seat = next(o for o in bench if o.type == 'MESH' and o.name.startswith("SEAT | tapered"))
_sbb = world_bbox(_seat)
pivot_src = Vector(((_sbb[0].x + _sbb[1].x) / 2, (_sbb[0].y + _sbb[1].y) / 2, _sbb[0].z))
print("SEAT PIVOT SRC:", tuple(round(v, 2) for v in pivot_src), flush=True)
pivot_tgt = Vector((0.80, 0, 0.585))
Mbench = (Matrix.Translation(pivot_tgt) @ Matrix.Rotation(R(-90), 4, 'Z')
          @ Matrix.Diagonal((1.7, 0.85, 1.0, 1.0)) @ Matrix.Translation(-pivot_src))
for ob in bench:
    ob.matrix_world = Mbench @ ob.matrix_world
bpy.context.view_layer.update()
bb = [world_bbox(o) for o in bench if o.type == 'MESH']
if bb:
    mn = Vector((min(b[0].x for b in bb), min(b[0].y for b in bb), min(b[0].z for b in bb))); print("BENCH PADS placed bbox min:", tuple(round(v,2) for v in mn), flush=True)

# remove source working horns/collars (misplaced bars); add correct horns on sled cheeks
for ob in list(bpy.data.objects):
    if ob.name.startswith("PC_PANATTA_WORKING_HORN") or ob.name.startswith("PC_PANATTA_WORKING_COLLAR"):
        bpy.data.objects.remove(ob, do_unlink=True)
for sy in (-1, 1):
    bpy.ops.mesh.primitive_cylinder_add(radius=0.024, depth=0.52, location=(0.39, sy*0.72, 0.465), rotation=(R(90), 0, 0), vertices=24)
    _h = bpy.context.active_object; _h.name = f"{ASSET} | working horn {'L' if sy < 0 else 'R'}"
    _h.data.materials.append(M("PC_MAT__BAR_CHROME")); link_to(_h, HARD)
    bpy.ops.mesh.primitive_torus_add(major_radius=0.036, minor_radius=0.008, location=(0.39, sy*0.83, 0.465), rotation=(R(90), 0, 0), major_segments=28, minor_segments=8)
    _t = bpy.context.active_object; _t.name = f"{ASSET} | horn collar {'L' if sy < 0 else 'R'}"
    _t.data.materials.append(M("PC_MAT__GOLD_HARDWARE")); link_to(_t, BRAND)

# ================= 3) Real plate objects instanced on horns =================
plates_all = append_objects(PLATES, lambda n: n.startswith("PLATE |") or n.startswith("PC_ROOT__PC-PLATE-"))
for _ob in plates_all: link_to(_ob, GEO)
bpy.context.view_layer.update()
def plate_group(center_pred):
    grp = []
    for ob in plates_all:
        if ob.type != 'MESH': continue
        bb = world_bbox(ob)
        if not bb: continue
        c = (bb[0] + bb[1]) / 2
        if center_pred(c): grp.append(ob)
    return grp
g25 = plate_group(lambda c: -0.26 < c.x < 0.26 and 0.18 < c.z < 0.73 and 0.10 < c.y < 0.35)
g20 = plate_group(lambda c: 0.22 < c.x < 0.76 and 0.18 < c.z < 0.73 and 0.10 < c.y < 0.35)
keep = set(g25) | set(g20)
for ob in plates_all:
    if ob not in keep and ob.users > 0:
        bpy.data.objects.remove(ob, do_unlink=True)
print(f"PLATE GROUPS: 2500={len(g25)} objs, 2000={len(g20)} objs", flush=True)

def group_center(grp):
    bbs = [world_bbox(o) for o in grp]
    mn = Vector(min(b[0][i] for b in bbs) for i in range(3))
    mx = Vector(max(b[1][i] for b in bbs) for i in range(3))
    return (mn + mx) / 2

def place_plate_group(grp, target, first=False):
    C = group_center(grp)
    delta = Vector(target) - C
    objs = []
    src = grp if first else []
    for ob in grp:
        if first:
            o = ob
        else:
            o = ob.copy(); scene.collection.objects.link(o)
        _mw = ob.matrix_world.copy()
        o.parent = None
        remat(o, lambda mn, _nm: base_name(mn) if M(base_name(mn)) and base_name(mn) != mn else None)
        link_to(o, GEO)
        o.matrix_world = Matrix.Translation(delta) @ _mw
        objs.append(o)
    bpy.context.view_layer.update()
    return objs

targets25 = [(0.39, -0.665, 0.465), (0.39, -0.75, 0.465), (0.39, 0.665, 0.465), (0.39, 0.75, 0.465)]
for i, t in enumerate(targets25):
    place_plate_group(g25, t, first=(i == 0))
targets20 = [(-1.12, -0.89, 0.725), (-1.12, -0.49, 0.725)]
for i, t in enumerate(targets20):
    place_plate_group(g20, t, first=(i == 0))

# ================= 4) PuttClub branding on frame =================
def text_obj(name, body, loc, rot, size, mat_name):
    bpy.ops.object.text_add(location=loc, rotation=rot)
    ob = bpy.context.active_object; ob.name = name
    ob.data.body = body; ob.data.size = size
    ob.data.align_x = 'CENTER'; ob.data.align_y = 'CENTER'; ob.data.extrude = 0.0015
    if M(mat_name): ob.data.materials.append(M(mat_name))
    link_to(ob, BRAND)
    return ob
text_obj(f"{ASSET} | wordmark beam -Y", "PuttClub", (0.10, -0.858, 0.105), (R(90), 0, 0), 0.11, "PC_MAT__GOLD_WORDMARK")
text_obj(f"{ASSET} | wordmark beam +Y", "PuttClub", (0.10, 0.858, 0.105), (R(90), 0, R(180)), 0.11, "PC_MAT__GOLD_WORDMARK")
text_obj(f"{ASSET} | rear model text", "LEG PRESS 45°", (1.235, 0, 0.13), (R(90), 0, R(90)), 0.09, "PC_MAT__GOLD_WORDMARK")

# root empty + parent top-level equipment objects
ROOT = bpy.data.objects.new(f"PC_ROOT__{ASSET}", None)
ASSET_COLL.objects.link(ROOT)
ROOT["asset_id"] = ASSET; ROOT["brand"] = "PuttClub"; ROOT["sled_angle_deg"] = 45
ROOT["stroke_m"] = 0.65; ROOT["force_per_kg_N"] = 3.46717; ROOT["tare_kg"] = 80
for ob in list(bpy.data.objects):
    if ob is ROOT or ob.parent is not None: continue
    if ob.users_collection and ob.users_collection[0] is ASSET_COLL: continue
    if ob.users_collection and any(c in (GEO, HARD, MECH, MOV, CTRL, BRAND) for c in ob.users_collection):
        mw = ob.matrix_world.copy(); ob.parent = ROOT; ob.matrix_world = mw

# ---------- studio ----------
studio_mat = M("PC_STUDIO_CHARCOAL") or bpy.data.materials.new("PC_STUDIO__LEG45")
if not studio_mat.use_nodes:
    studio_mat.use_nodes = True
    bs = studio_mat.node_tree.nodes.get("Principled BSDF")
    if bs: bs.inputs["Base Color"].default_value = (0.035, 0.045, 0.04, 1); bs.inputs["Roughness"].default_value = 0.9
bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, 0))
floor = bpy.context.active_object; floor.name = "STUDIO | seamless floor"
if not floor.data.materials: floor.data.materials.append(studio_mat)
link_to(floor, STUDIO)

def area_light(name, loc, energy, size, target=(0, 0, 0.8)):
    ld = bpy.data.lights.new(name, 'AREA'); ld.energy = energy; ld.shape = 'RECTANGLE'
    ld.size = size; ld.size_y = size * 0.6
    ob = bpy.data.objects.new(name, ld); ob.location = loc; STUDIO.objects.link(ob)
    d = Vector(target) - Vector(loc)
    ob.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
area_light("STUDIO key", (-4.0, -4.5, 5.0), 1000, 3)
area_light("STUDIO fill", (4.5, -3.0, 2.5), 400, 3)
area_light("STUDIO rim", (2.0, 5.0, 4.0), 800, 2.5)

cam_data = bpy.data.cameras.new("LEG45_CAM"); cam_data.lens = 38
cam = bpy.data.objects.new("PC_LEG45_CAMERA", cam_data)
cam.location = (4.6, -3.9, 2.4)
STUDIO.objects.link(cam)
d = Vector((0.05, 0, 0.80)) - cam.location
cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
scene.camera = cam

# ---------- measured bbox (meshes, equipment only) ----------
bpy.context.view_layer.update()
dg = bpy.context.evaluated_depsgraph_get()
mins = Vector((1e9,)*3); maxs = Vector((-1e9,)*3)
_vl2 = set(bpy.context.view_layer.objects)
for ob in bpy.data.objects:
    if ob.type != 'MESH': continue
    if ob not in _vl2: continue
    if ob.users_collection and ob.users_collection[0] is STUDIO: continue
    ev = ob.evaluated_get(dg)
    for corner in ev.bound_box:
        w = ev.matrix_world @ Vector(corner)
        mins = Vector(map(min, mins, w)); maxs = Vector(map(max, maxs, w))
size = tuple(round(float(maxs[i]-mins[i]), 4) for i in range(3))
print("MEASURED_SIZE_M:", size, "MIN:", tuple(round(v,2) for v in mins), "MAX:", tuple(round(v,2) for v in maxs), flush=True)

os.makedirs(os.path.dirname(OUT_BLEND), exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
print("BLEND SAVED", os.path.getsize(OUT_BLEND), flush=True)

bpy.ops.object.select_all(action='DESELECT')
_vl = set(bpy.context.view_layer.objects)
for ob in bpy.data.objects:
    if ob.type in ('LIGHT', 'CAMERA'): continue
    if ob not in _vl: continue
    if ob.users_collection and ob.users_collection[0] is STUDIO: continue
    ob.select_set(True)
bpy.ops.export_scene.gltf(filepath=OUT_GLB, export_format="GLB", use_selection=True,
                          export_cameras=False, export_lights=False, export_yup=True, export_apply=True)
print("GLB RAW", os.path.getsize(OUT_GLB), flush=True)

scene.render.engine = "CYCLES"
scene.cycles.samples = 24; scene.cycles.use_denoising = True; scene.cycles.device = "CPU"
scene.render.resolution_x = 960; scene.render.resolution_y = 640
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = OUT_PNG
bpy.ops.render.render(write_still=True)
print("RENDER DONE", os.path.getsize(OUT_PNG) if os.path.exists(OUT_PNG) else -1, flush=True)
cam.location = (-4.6, -3.9, 2.4)
d2 = Vector((0.05, 0, 0.80)) - cam.location
cam.rotation_euler = d2.to_track_quat('-Z', 'Y').to_euler()
scene.render.filepath = "/tmp/leg45_alt.png"
bpy.ops.render.render(write_still=True)
print("ALT RENDER DONE", flush=True)

with open(META, "w", encoding="utf-8") as f:
    json.dump({"id": "leg-press-45", "bbox_size_m": size, "bbox_min": list(mins), "bbox_max": list(maxs),
               "blend_file": os.path.basename(OUT_BLEND), "glb_raw_bytes": os.path.getsize(OUT_GLB)}, f, indent=2)
print("DONE_BUILD_V2")
