import hashlib
import json
from pathlib import Path
import re
import sys
import zipfile

root = Path(__file__).resolve().parent
source = root / "watch_counter"
meta = json.loads((source / "manifest.json").read_text(encoding="utf-8"))
name, version = meta["id"], meta["version"]
if not re.fullmatch(r"[a-z][a-z0-9_]{2,63}", name):
    raise SystemExit("请检查插件 ID")
if not re.fullmatch(r"(?:0|[1-9][0-9]{0,8})(?:\.(?:0|[1-9][0-9]{0,8})){2}", version):
    raise SystemExit("请检查版本号")
author = sys.argv[1] if len(sys.argv) == 2 else ""
if not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?", author):
    raise SystemExit("请在命令末尾填写 GitHub 用户名")

folder = Path("plugins") / name / version
output = root / "dist" / folder
output.mkdir(parents=True, exist_ok=True)
package = output / "plugin.zip"
with zipfile.ZipFile(package, "w") as archive:
    for filename in ("manifest.json", "plugin.py"):
        path = source / filename
        if path.is_symlink() or not path.is_file():
            raise SystemExit(f"请检查文件 {filename}")
        item = zipfile.ZipInfo(filename, date_time=(2026, 1, 1, 0, 0, 0))
        item.create_system = 3
        item.compress_type = zipfile.ZIP_DEFLATED
        item.external_attr = 0o100644 << 16
        archive.writestr(item, path.read_bytes())
raw = package.read_bytes()
record = {
    "manifest": meta,
    "sha256": hashlib.sha256(raw).hexdigest(),
    "size": len(raw),
    "author": author,
    "package": (folder / "plugin.zip").as_posix()
}
(output / "manifest.json").write_text(
    json.dumps(record, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
)
print(package, record["sha256"])
