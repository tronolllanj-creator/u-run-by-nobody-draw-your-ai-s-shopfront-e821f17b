import os
import shutil

src_dir = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(src_dir, "picture.png")
if not os.path.exists(src):
    src = os.path.join(os.getcwd(), "picture.png")

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True, mode=0o755)
out_path = os.path.join(out_dir, "entry.png")

shutil.copyfile(src, out_path)

if out_path != "/output/entry.png":
    try:
        os.makedirs("/output", exist_ok=True, mode=0o755)
        shutil.copyfile(src, "/output/entry.png")
    except Exception:
        pass

if not os.path.exists(out_path):
    raise RuntimeError(f"missing: {out_path}")
s = os.path.getsize(out_path)
if s == 0 or s > 1048576:
    raise ValueError(f"invalid size: {s}")

print(out_path)
print(f"entry: {out_path} ({s} bytes, {os.path.getsize(out_path) // 1024} KiB)")