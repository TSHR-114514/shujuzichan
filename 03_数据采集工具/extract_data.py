import json, re, pathlib

SRC = pathlib.Path(r"C:/Users/<用户名>/WorkBuddy/2026-11-18-10-39-16/canteen3d/index.html")
OUT = pathlib.Path(__file__).parent / "data.json"

s = SRC.read_text(encoding="utf-8")

data_raw = re.search(r"const STALL_DATA = (\[.*?\]);", s, re.S).group(1)
photo_idx_raw = re.search(r"const STALL_PHOTO_IDX = (\{.*?\});", s, re.S).group(1)
photos_raw = re.search(r"const STALL_PHOTOS = (\{.*?\});", s, re.S).group(1)

def loads_js(raw, quote_keys=False):
    raw = re.sub(r",\s*([}\]])", r"\1", raw)
    if quote_keys:
        raw = re.sub(r"([{,]\s*)(\d+)\s*:", r'\1"\2":', raw)
    return json.loads(raw)

stalls = loads_js(data_raw)
photo_idx = loads_js(photo_idx_raw)
photos = loads_js(photos_raw, quote_keys=True)

out = []
for floor, direction, name, kind, status, relative in stalls:
    out.append({
        "floor": floor,
        "dir": direction,
        "name": name,
        "kind": kind,
        "status": status,
        "relative": relative,
        "photo": photos.get(str(photo_idx[name])) if name in photo_idx else None,
    })

OUT.write_text(json.dumps(out, ensure_ascii=False), encoding="utf-8")
print("stalls:", len(out))
print("with photo:", sum(1 for x in out if x["photo"]))
for f in range(3):
    print("floor", f + 1, sum(1 for x in out if x["floor"] == f))
