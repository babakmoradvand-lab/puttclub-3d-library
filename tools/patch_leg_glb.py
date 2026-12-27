import struct, json, sys

path = sys.argv[1]
data = open(path, "rb").read()
assert data[:4] == b"glTF", "not a GLB"
jlen = struct.unpack("<I", data[12:16])[0]
gltf = json.loads(data[20:20+jlen])
off = 20 + jlen
blen = struct.unpack("<I", data[off:off+4])[0]
bin_chunk = data[off:off+8+blen]

PATCH = {
    "PC_MAT__FRAME":        {"base": [0.0212, 0.0252, 0.0262, 1.0], "rough": 0.44},
    "PC_MAT__LEATHER":      {"base": [0.0055, 0.0310, 0.0170, 1.0], "rough": 0.40, "strip_tex": True},
    "PC_MAT__LEATHER_DEBOSS": {"base": [0.0055, 0.0310, 0.0170, 1.0], "rough": 0.40, "strip_tex": True},
    "PC_MAT__PLATE_1500_METAL": {"rough": 0.35},
    "PC_MAT__PLATE_2000_METAL": {"rough": 0.35},
    "PC_MAT__PLATE_2500_METAL": {"rough": 0.35},
    "PC_MAT__LINING":       {"rough": 0.68},
}

patched = []
for m in gltf.get("materials", []):
    name = m.get("name", "")
    if name not in PATCH:
        continue
    p = PATCH[name]
    pbr = m.setdefault("pbrMetallicRoughness", {})
    if "base" in p:
        pbr["baseColorFactor"] = p["base"]
    if "rough" in p:
        pbr["roughnessFactor"] = p["rough"]
    if p.get("strip_tex"):
        pbr.pop("baseColorTexture", None)
        pbr.pop("metallicRoughnessTexture", None)
        m.pop("normalTexture", None)
        ext = m.get("extensions", {})
        cc = ext.get("KHR_materials_clearcoat", {})
        cc.pop("clearcoatNormalTexture", None)
    patched.append(name)

js = json.dumps(gltf, separators=(",", ":")).encode()
js += b" " * ((4 - len(js) % 4) % 4)
out = b"glTF" + struct.pack("<II", 2, 12 + 8 + len(js) + len(bin_chunk))
out += struct.pack("<I", len(js)) + b"JSON" + js + bin_chunk
open(path, "wb").write(out)
print("PATCHED:", patched, "size:", len(out))
