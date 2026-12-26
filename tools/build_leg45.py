"""Build PuttClub Leg Press 45deg (PC-LEG45-001) with EXACT PuttClub master materials
appended from the existing verified blends. Saves .blend, renders preview, exports GLB.
Run: blender -b --factory-startup --python build_leg45.py
"""
import bpy, os, json, math
from mathutils import Vector

OUT_BLEND = "/home/user/puttclub-3d-library/assets/source/PUTT_CLUB_LEG_PRESS_45_v1.blend"
OUT_GLB_RAW = "/tmp/leg-press-45-raw.glb"
OUT_PNG = "/home/user/puttclub-3d-library/public/previews/leg-press-45.png"
META = "/tmp/leg45_meta.json"
SMITH = "/home/user/google_drive/PUTT_CLUB_SMITH_v1.blend"
PLATES = "/home/user/google_drive/PUTT_CLUB_PLATES_v2.blend"

# ---------- template: build INSIDE a verified PuttClub file so ALL master
# materials (node groups, packed textures) survive EXACTLY as in the originals ----------
TEMPLATE = "/home/user/google_drive/PUTT_CLUB_PRESS_INCLINE_2x25kg.blend"
bpy.ops.wm.open_mainfile(filepath=TEMPLATE)
for ob in list(bpy.data.objects):
    bpy.data.objects.remove(ob, do_unlink=True)
tpl_scene = bpy.data.scenes[0]
tpl_scene.name = "Scene"
for s in list(bpy.data.scenes):
    if s is not tpl_scene:
        bpy.data.scenes.remove(s)
for coll_block in (bpy.data.meshes, bpy.data.curves, bpy.data.armatures, bpy.data.cameras,
                   bpy.data.lights, bpy.data.actions, bpy.data.collections):
    for block in list(coll_block):
        if block.users == 0:
            coll_block.remove(block)
print("TEMPLATE LOADED:", TEMPLATE, "| materials kept:", len(bpy.data.materials), flush=True)

M = lambda n: bpy.data.materials.get(n)

# ---------- clean default scene ----------
bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete()
for s in list(bpy.data.scenes):
    if s.name != "Scene": bpy.data.scenes.remove(s)
scene = bpy.context.scene
scene.name = "PuttClub | Leg Press 45°"
scene.unit_settings.system = 'METRIC'
scene.unit_settings.length_unit = 'METERS'

ASSET = "PC-LEG45-001"
colls = {}
def coll(name):
    c = bpy.data.collections.new(name)
    scene.collection.children.link(c)
    colls[name] = c
    return c
GEO = coll(f"{ASSET}__GEOMETRY"); HARD = coll(f"{ASSET}__HARDWARE")
MECH = coll(f"{ASSET}__MECHANISM"); MOV = coll(f"{ASSET}__MOVING_PARTS")
CTRL = coll(f"{ASSET}__CONTROLS"); BRAND = coll(f"{ASSET}__BRANDING")
ASSET_COLL = coll(f"PC_ASSET__{ASSET}")
for c in [GEO, HARD, MECH, MOV, CTRL, BRAND]:
    try: ASSET_COLL.children.link(c)
    except Exception: pass

def move_to(ob, c):
    for cc in list(ob.users_collection):
        cc.objects.unlink(ob)
    c.objects.link(ob)
    return ob

def bevel(ob, w=0.006, seg=2):
    if ob.type == 'MESH' and w > 0:
        mod = ob.modifiers.new("bev", 'BEVEL'); mod.width = w; mod.segments = seg
    return ob

def box(name, loc, dims, mat, rot=(0,0,0), c=GEO, bev=0.005, parent=None):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=rot)
    ob = bpy.context.active_object; ob.name = name
    ob.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if mat: ob.data.materials.append(mat)
    bevel(ob, bev)
    move_to(ob, c)
    if parent: ob.parent = parent
    return ob

def cyl(name, loc, r, depth, mat, rot=(0,0,0), c=HARD, verts=28, parent=None):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, location=loc, rotation=rot, vertices=verts)
    ob = bpy.context.active_object; ob.name = name
    if mat: ob.data.materials.append(mat)
    move_to(ob, c)
    if parent: ob.parent = parent
    return ob

def torus(name, loc, maj, minr, mat, rot=(0,0,0), c=BRAND, parent=None):
    bpy.ops.mesh.primitive_torus_add(major_radius=maj, minor_radius=minr, location=loc, rotation=rot,
                                     major_segments=36, minor_segments=10)
    ob = bpy.context.active_object; ob.name = name
    if mat: ob.data.materials.append(mat)
    move_to(ob, c)
    if parent: ob.parent = parent
    return ob

def empty(name, loc=(0,0,0), c=CTRL, parent=None):
    ob = bpy.data.objects.new(name, None)
    ob.location = loc
    c.objects.link(ob)
    if parent: ob.parent = parent
    return ob

def text_obj(name, body, loc, rot, size, mat, c=BRAND, parent=None):
    bpy.ops.object.text_add(location=loc, rotation=rot)
    ob = bpy.context.active_object; ob.name = name
    ob.data.body = body; ob.data.size = size
    ob.data.align_x = 'CENTER'; ob.data.align_y = 'CENTER'
    ob.data.extrude = 0.0015
    if mat: ob.data.materials.append(mat)
    move_to(ob, c)
    if parent: ob.parent = parent
    return ob

def rect_piping(name, center, x_axis, u_axis, n_axis, hw, hh, offset, mat, c=BRAND, parent=None):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'
    cu.bevel_depth = 0.0038; cu.bevel_resolution = 2
    sp = cu.splines.new('POLY'); sp.points.add(3)
    C = Vector(center)
    pts = []
    for sx, su in [(-1,-1),(1,-1),(1,1),(-1,1)]:
        p = C + x_axis*sx*hw + u_axis*su*hh + n_axis*offset
        pts.append(p)
    for i, p in enumerate(pts):
        sp.points[i].co = (*p, 1.0)
    sp.use_cyclic_u = True
    ob = bpy.data.objects.new(name, cu)
    c.objects.link(ob)
    if mat: cu.materials.append(mat)
    if parent: ob.parent = parent
    return ob

R = math.radians
ROOT = empty(f"PC_ROOT__{ASSET}", c=ASSET_COLL)
SLED = empty(f"{ASSET}__SLED_MOVING", c=MOV, parent=ROOT)
SEAT = empty(f"{ASSET}__SEAT_ASSEMBLY", c=GEO, parent=ROOT)
for o in (GEO, HARD, MECH, MOV, CTRL, BRAND):
    pass

LEATHER = M("PC_MAT__LEATHER"); DEBOSS = M("PC_MAT__LEATHER_DEBOSS")
GOLDW = M("PC_MAT__GOLD_WORDMARK"); PIPE = M("PC_MAT__GOLD_PIPING")
GOLDH = M("PC_MAT__GOLD_HARDWARE"); FOREST = M("PC_MAT__FOREST_METAL")
FRAME = M("PC_MAT__FRAME"); RUBBER = M("PC_MAT__RUBBER")
STITCH = M("PC_MAT__STITCH"); FAST = M("PC_MAT__FASTENERS")
PLATE25 = M("PC_MAT__PLATE_2500_METAL") or FOREST
PLATE20 = M("PC_MAT__PLATE_2000_METAL") or PLATE25

def bolt(name, loc, rot=(0,0,0), parent=ROOT):
    return cyl(name, loc, 0.021, 0.022, FAST, rot=rot, c=HARD, verts=6, parent=parent)

# ================= BASE FRAME (1.65 x 2.60 footprint) =================
for sx in (-1, 1):
    box(f"{ASSET} | base side beam {'L' if sx<0 else 'R'}", (sx*0.62, 0, 0.11), (0.14, 2.60, 0.15), FOREST, c=GEO, bev=0.008, parent=ROOT)
    box(f"{ASSET} | base end cap {'L' if sx<0 else 'R'}", (sx*0.62, -1.32, 0.11), (0.16, 0.06, 0.17), RUBBER, c=HARD, bev=0.01, parent=ROOT)
for yy, nm in [(-1.22, "front"), (1.22, "rear")]:
    box(f"{ASSET} | base cross beam {nm}", (0, yy, 0.11), (1.38, 0.14, 0.15), FOREST, c=GEO, bev=0.008, parent=ROOT)
for sx in (-1, 1):
    for yy in (-1.15, 1.15):
        box(f"{ASSET} | rubber foot {sx} {yy}", (sx*0.62, yy, 0.025), (0.20, 0.26, 0.05), RUBBER, c=HARD, bev=0.012, parent=ROOT)
# rear uprights + top beam
for sx in (-1, 1):
    box(f"{ASSET} | rear upright {'L' if sx<0 else 'R'}", (sx*0.62, 0.55, 0.98), (0.13, 0.13, 1.80), FOREST, c=GEO, bev=0.008, parent=ROOT)
    box(f"{ASSET} | upright foot gusset {sx}", (sx*0.62, 0.55, 0.22), (0.20, 0.34, 0.10), FRAME, c=GEO, bev=0.006, parent=ROOT)
    bolt(f"{ASSET} | upright base bolt {sx} a", (sx*0.62, 0.42, 0.20), rot=(R(90),0,0), parent=ROOT)
    bolt(f"{ASSET} | upright base bolt {sx} b", (sx*0.62, 0.68, 0.20), rot=(R(90),0,0), parent=ROOT)
box(f"{ASSET} | top cross beam", (0, 0.55, 1.80), (1.38, 0.13, 0.13), FOREST, c=GEO, bev=0.008, parent=ROOT)
text_obj(f"{ASSET} | wordmark front beam", "PuttClub", (0, -1.305, 0.11), (R(90), 0, 0), 0.105, GOLDW, parent=ROOT)

# ================= INCLINED RAILS 45deg =================
A = Vector((0, -0.95, 0.35)); B = Vector((0, 0.50, 1.80))  # dy=dz=1.45 -> 45deg, len 2.05
rail_len = (B - A).length
rail_mid = (A + B) / 2
for sx in (-1, 1):
    box(f"{ASSET} | sled rail {'L' if sx<0 else 'R'}", (sx*0.50, rail_mid.y, rail_mid.z), (0.10, rail_len, 0.15), FRAME,
        rot=(R(45), 0, 0), c=MECH, bev=0.004, parent=ROOT)
    # chrome wear strip on rail top
    n = Vector((0, -math.sin(R(45)), math.cos(R(45))))
    top = rail_mid + n * 0.082 + Vector((sx*0.50, 0, 0))
    box(f"{ASSET} | rail wear strip {sx}", (sx*0.50, top.y, top.z), (0.045, rail_len*0.96, 0.012), GOLDH,
        rot=(R(45), 0, 0), c=MECH, bev=0.002, parent=ROOT)
    # safety stops on rails (rubber blocks)
    for t, sg in [(0.10, "lower"), (0.90, "upper")]:
        p = A + (B - A) * t + n * 0.02
        box(f"{ASSET} | safety stop {sg} {sx}", (sx*0.50, p.y, p.z), (0.16, 0.10, 0.10), RUBBER,
            rot=(R(45), 0, 0), c=MECH, bev=0.01, parent=ROOT)
# rail support struts front-low
for sx in (-1, 1):
    box(f"{ASSET} | rail front strut {sx}", (sx*0.50, -0.92, 0.22), (0.09, 0.09, 0.34), FOREST, c=GEO, bev=0.006, parent=ROOT)

# ================= SLED (moving) =================
n45 = Vector((0, -math.sin(R(45)), math.cos(R(45))))
u45 = Vector((0, math.cos(R(45)), math.sin(R(45))))  # up-slope
sled_c = A + (B - A) * 0.48           # mid-stroke position
plate_c = sled_c + n45 * 0.16
box(f"{ASSET} | sled footplate frame", (plate_c.x, plate_c.y, plate_c.z), (1.18, 0.60, 0.055), FRAME,
    rot=(R(45), 0, 0), c=MOV, bev=0.008, parent=SLED)
# anti-slip ribs on footplate
for i in range(6):
    off = u45 * (-0.24 + i * 0.096) + n45 * 0.038
    p = plate_c + off
    box(f"{ASSET} | footplate rib {i}", (p.x, p.y, p.z), (1.06, 0.035, 0.018), RUBBER,
        rot=(R(45), 0, 0), c=MOV, bev=0.003, parent=SLED)
# footplate gold edge pipes (top/bottom edges)
for sgn, nm in [(-1, "lower"), (1, "upper")]:
    p = plate_c + u45 * (sgn * 0.30) + n45 * 0.030
    box(f"{ASSET} | footplate gold edge {nm}", (p.x, p.y, p.z), (1.18, 0.028, 0.028), GOLDH,
        rot=(R(45), 0, 0), c=MOV, bev=0.006, parent=SLED)
# sled side cheeks + cross shaft
for sx in (-1, 1):
    p = sled_c + Vector((sx*0.50, 0, 0))
    box(f"{ASSET} | sled cheek {sx}", (p.x, p.y, p.z), (0.07, 0.52, 0.34), FOREST,
        rot=(R(45), 0, 0), c=MOV, bev=0.008, parent=SLED)
cyl(f"{ASSET} | sled cross shaft", (sled_c.x, sled_c.y - 0.05, sled_c.z + 0.02), 0.032, 1.06,
    GOLDH, rot=(0, R(90), 0), c=MECH, parent=SLED)

def plate(name, center, radius, thick, mat, parent):
    sgn = 1 if center[0] > 0 else -1
    cyl(name + " black rim", (center[0] - sgn*0.006, center[1], center[2]), radius + 0.004, thick*0.96,
        FRAME, rot=(0, R(90), 0), c=MOV, verts=40, parent=parent)
    o = cyl(name, center, radius, thick, mat, rot=(0, R(90), 0), c=MOV, verts=40, parent=parent)
    torus(name + " gold ring", (center[0] + (0.030 if center[0] > 0 else -0.030), center[1], center[2]),
          radius * 0.78, 0.006, GOLDH, rot=(0, R(90), 0), parent=parent)
    cyl(name + " hub", center, 0.055, thick + 0.02, GOLDH, rot=(0, R(90), 0), c=HARD, verts=24, parent=parent)
    return o

# weight horns + plates on sled (2 x 25kg per side look)
for sx in (-1, 1):
    hy = sled_c.y + u45.y * 0.05; hz = sled_c.z + u45.z * 0.05
    cyl(f"{ASSET} | weight horn {sx}", (sx*0.66, hy, hz), 0.033, 0.44, GOLDH,
        rot=(0, R(90), 0), c=MECH, parent=SLED)
    cyl(f"{ASSET} | horn rubber cap {sx}", (sx*0.895, hy, hz), 0.045, 0.035, RUBBER,
        rot=(0, R(90), 0), c=HARD, parent=SLED)
    plate(f"{ASSET} | plate 25kg inner {sx}", (sx*0.60, hy, hz), 0.225, 0.055, PLATE25, SLED)
    plate(f"{ASSET} | plate 25kg outer {sx}", (sx*0.675, hy, hz), 0.225, 0.055, PLATE25, SLED)
# sled pull handle (gold) under footplate
hp = plate_c + n45 * -0.10
cyl(f"{ASSET} | sled pull handle", (hp.x, hp.y, hp.z), 0.018, 0.70, GOLDH, rot=(0, R(90), 0), c=HARD, parent=SLED)

# ================= SEAT ASSEMBLY (leather, deboss logo, piping) =================
for sx in (-1, 1):
    box(f"{ASSET} | seat post {sx}", (sx*0.21, -0.80, 0.27), (0.08, 0.08, 0.40), FRAME, c=GEO, bev=0.005, parent=SEAT)
box(f"{ASSET} | seat support plate", (0, -0.80, 0.46), (0.52, 0.44, 0.05), FRAME, c=GEO, bev=0.005, parent=SEAT)
seat_tilt = R(-4)
seat = box(f"{ASSET} | seat pad leather", (0, -0.80, 0.53), (0.54, 0.46, 0.10), LEATHER,
           rot=(seat_tilt, 0, 0), c=GEO, bev=0.035, parent=SEAT)
# seat piping loop (gold) on top face perimeter
sx_axis = Vector((1,0,0))
su = Vector((0, math.cos(seat_tilt), math.sin(seat_tilt)))
sn = Vector((0, -math.sin(seat_tilt), math.cos(seat_tilt)))
rect_piping(f"{ASSET} | seat gold piping", (0,-0.80,0.53), sx_axis, su, sn, 0.235, 0.195, 0.052, PIPE, parent=SEAT)
rect_piping(f"{ASSET} | seat stitch", (0,-0.80,0.53), sx_axis, su, sn, 0.205, 0.165, 0.053, STITCH, parent=SEAT)

back_tilt = R(12)
box(f"{ASSET} | backrest support", (0, -1.10, 0.82), (0.34, 0.05, 0.66), FRAME,
    rot=(back_tilt, 0, 0), c=GEO, bev=0.006, parent=SEAT)
back = box(f"{ASSET} | backrest pad leather contoured", (0, -1.03, 0.84), (0.54, 0.10, 0.66), LEATHER,
           rot=(back_tilt, 0, 0), c=GEO, bev=0.040, parent=SEAT)
# backrest piping + stitch on front (+Y) face
bu = Vector((0, -math.sin(back_tilt), math.cos(back_tilt)))
bn = Vector((0, math.cos(back_tilt), math.sin(back_tilt)))
rect_piping(f"{ASSET} | backrest gold piping", (0,-1.03,0.84), sx_axis, bu, bn, 0.235, 0.285, 0.052, PIPE, parent=SEAT)
rect_piping(f"{ASSET} | backrest stitch", (0,-1.03,0.84), sx_axis, bu, bn, 0.205, 0.255, 0.053, STITCH, parent=SEAT)
# DEBOSSED logo on backrest front face (exact master deboss material)
dpos = Vector((0,-1.03,0.84)) + bu*0.13 + bn*0.051
tt = text_obj(f"{ASSET} | deboss logo on backrest", "PuttClub", (dpos.x, dpos.y, dpos.z),
              (R(90)-back_tilt, 0, R(180)), 0.082, DEBOSS, parent=SEAT)
# headrest pad
box(f"{ASSET} | headrest leather", (0, -1.12, 1.24), (0.36, 0.09, 0.20), LEATHER,
    rot=(back_tilt, 0, 0), c=GEO, bev=0.035, parent=SEAT)
rect_piping(f"{ASSET} | headrest gold piping", (0,-1.12,1.24), sx_axis, bu, bn, 0.145, 0.070, 0.047, PIPE, parent=SEAT)
# side handles gold + mounts
for sx in (-1, 1):
    cyl(f"{ASSET} | seat side handle {sx}", (sx*0.36, -0.72, 0.60), 0.017, 0.18, GOLDH,
        rot=(0, R(90), 0), c=HARD, parent=SEAT)
    cyl(f"{ASSET} | handle mount {sx}", (sx*0.30, -0.72, 0.55), 0.014, 0.09, FRAME,
        rot=(R(35), 0, 0), c=HARD, parent=SEAT)
    cyl(f"{ASSET} | handle rubber grip {sx}", (sx*0.40, -0.72, 0.60), 0.021, 0.07, RUBBER,
        rot=(0, R(90), 0), c=HARD, parent=SEAT)

# ================= STORAGE PEGS + plates =================
for sx in (-1, 1):
    cyl(f"{ASSET} | storage peg {sx}", (sx*0.78, 0.55, 1.30), 0.030, 0.34, FRAME,
        rot=(0, R(90), 0), c=GEO, parent=ROOT)
    cyl(f"{ASSET} | storage peg gold cap {sx}", (sx*0.955, 0.55, 1.30), 0.042, 0.03, GOLDH,
        rot=(0, R(90), 0), c=HARD, parent=ROOT)
    plate(f"{ASSET} | stored plate 20kg {sx}", (sx*0.80, 0.55, 1.30), 0.21, 0.05, PLATE20, ROOT)

# frame bolts (fasteners) at main joints
for sx in (-1, 1):
    bolt(f"{ASSET} | top beam bolt {sx}", (sx*0.62, 0.55, 1.80), rot=(R(90),0,0), parent=ROOT)
    bolt(f"{ASSET} | rail front bolt {sx}", (sx*0.565, -0.92, 0.30), rot=(0,R(90),0), parent=ROOT)
    bolt(f"{ASSET} | base cross bolt {sx} f", (sx*0.62, -1.22, 0.11), rot=(0,R(90),0), parent=ROOT)
    bolt(f"{ASSET} | base cross bolt {sx} r", (sx*0.62, 1.22, 0.11), rot=(0,R(90),0), parent=ROOT)

# model label on rear upright (gold wordmark small plate)
box(f"{ASSET} | model plate", (0.0, 0.55, 1.80), (0.34, 0.02, 0.10), FRAME, c=BRAND, bev=0.004, parent=ROOT)
text_obj(f"{ASSET} | model plate text", "LEG PRESS 45°", (0, 0.532, 1.80), (R(90), 0, 0), 0.052, GOLDW, parent=ROOT)

# controls empty custom props (documentation for agents/game logic)
ctrl_ob = bpy.data.objects.get(f"{ASSET}__CONTROLS") or CTRL
root_ctrl = ROOT
root_ctrl["asset_id"] = ASSET
root_ctrl["sled_angle_deg"] = 45
root_ctrl["stroke_m"] = 0.65
root_ctrl["force_per_kg_N"] = 3.46717
root_ctrl["tare_kg"] = 80
root_ctrl["max_plate_kg"] = 820
root_ctrl["brand"] = "PuttClub"

# ---------- studio (not exported in GLB selection) ----------
studio_coll = coll("PC_STUDIO__LEG45")
studio_mat = bpy.data.materials.new("PC_STUDIO__CHARCOAL")
studio_mat.use_nodes = True
bsdf = studio_mat.node_tree.nodes.get("Principled BSDF")
if bsdf: bsdf.inputs["Base Color"].default_value = (0.035, 0.045, 0.04, 1); bsdf.inputs["Roughness"].default_value = 0.9
bpy.ops.mesh.primitive_plane_add(size=30, location=(0,0,0))
floor = bpy.context.active_object; floor.name = "STUDIO | seamless floor"
floor.data.materials.append(studio_mat); move_to(floor, studio_coll)

def area_light(name, loc, energy, size, target=(0,0,0.9)):
    ld = bpy.data.lights.new(name, 'AREA'); ld.energy = energy; ld.shape = 'RECTANGLE'
    ld.size = size; ld.size_y = size * 0.6
    ob = bpy.data.objects.new(name, ld); ob.location = loc
    studio_coll.objects.link(ob)
    d = Vector(target) - Vector(loc)
    ob.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    return ob
area_light("STUDIO key", (-3.5, -4.0, 4.5), 900, 3)
area_light("STUDIO fill", (4.0, -2.5, 2.5), 350, 3)
area_light("STUDIO rim", (1.5, 4.5, 3.5), 700, 2.5)

cam_data = bpy.data.cameras.new("LEG45_CAM"); cam_data.lens = 38
cam = bpy.data.objects.new("PC_LEG45_CAMERA", cam_data)
cam.location = (-3.2, -4.0, 2.2)
studio_coll.objects.link(cam)
d = Vector((0, -0.1, 0.85)) - cam.location
cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
scene.camera = cam

world = bpy.data.worlds["World"] if "World" in bpy.data.worlds else bpy.data.worlds.new("World")
scene.world = world; world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
if bg: bg.inputs[0].default_value = (0.012, 0.03, 0.022, 1); bg.inputs[1].default_value = 0.6

# ---------- measured bbox (equipment only, excl. studio) ----------
mins = Vector((1e9,)*3); maxs = Vector((-1e9,)*3)
dg = bpy.context.evaluated_depsgraph_get()
for ob in bpy.data.objects:
    if ob.type != "MESH": continue
    if not ob.users_collection or ob.users_collection[0] is studio_coll: continue
    ev = ob.evaluated_get(dg)
    for corner in ev.bound_box:
        w = ev.matrix_world @ Vector(corner)
        mins = Vector(map(min, mins, w)); maxs = Vector(map(max, maxs, w))
size = tuple(round(float(maxs[i]-mins[i]), 4) for i in range(3))
print("MEASURED_SIZE_M:", size, flush=True)

# ---------- save blend ----------
os.makedirs(os.path.dirname(OUT_BLEND), exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
print("BLEND SAVED", OUT_BLEND, os.path.getsize(OUT_BLEND), flush=True)

# ---------- GLB export (selection = asset only) ----------
bpy.ops.object.select_all(action='DESELECT')
for ob in bpy.data.objects:
    if ob.users_collection and ob.users_collection[0] is not studio_coll and ob.type not in ('LIGHT', 'CAMERA'):
        ob.select_set(True)
bpy.ops.export_scene.gltf(filepath=OUT_GLB_RAW, export_format="GLB", use_selection=True,
                          export_cameras=False, export_lights=False, export_yup=True, export_apply=True)
print("GLB RAW", os.path.getsize(OUT_GLB_RAW), flush=True)

# ---------- preview render ----------
scene.render.engine = "CYCLES"
scene.cycles.samples = 24; scene.cycles.use_denoising = True; scene.cycles.device = "CPU"
scene.render.resolution_x = 960; scene.render.resolution_y = 640
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = OUT_PNG
bpy.ops.render.render(write_still=True)
print("RENDER DONE", os.path.getsize(OUT_PNG) if os.path.exists(OUT_PNG) else -1, flush=True)

with open(META, "w", encoding="utf-8") as f:
    json.dump({"id": "leg-press-45", "bbox_size_m": size,
               "blend_file": os.path.basename(OUT_BLEND),
               "glb_raw_bytes": os.path.getsize(OUT_GLB_RAW)}, f, indent=2)
print("DONE_BUILD")
