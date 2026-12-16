"""Rebuild index.toml and the hash in pack.toml after you add, change or remove files.

Run from anywhere:  py refresh.py
Optional:           py refresh.py --bump   (also raises the pack version, e.g. 1.0.3 -> 1.0.4)

Only files in mods/ (and config/ or defaultconfigs/, if you add them) go in the index.
Everything else in this folder (guides, this script, the bootstrap jar) is ignored.
"""
import hashlib, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
TRACKED = ("mods", "config", "defaultconfigs")

def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()

def q(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'

entries = []
for top in TRACKED:
    base = os.path.join(ROOT, top)
    if not os.path.isdir(base):
        continue
    for dirpath, _, files in os.walk(base):
        for name in files:
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, ROOT).replace(os.sep, "/")
            entries.append((rel, sha256(full), name.endswith(".pw.toml")))
entries.sort()

lines = ['hash-format = "sha256"', ""]
for rel, h, meta in entries:
    lines += ["[[files]]", f"file = {q(rel)}", f"hash = {q(h)}"]
    if meta:
        lines.append("metafile = true")
    lines.append("")
with open(os.path.join(ROOT, "index.toml"), "w", newline="\n") as f:
    f.write("\n".join(lines))

pack_path = os.path.join(ROOT, "pack.toml")
pack = open(pack_path, encoding="utf-8").read()
pack = re.sub(r'(\[index\][^\[]*?hash = )"[^"]*"', lambda m: m.group(1) + q(sha256(os.path.join(ROOT, "index.toml"))), pack, count=1, flags=re.S)
if "--bump" in sys.argv:
    def bump(m):
        parts = m.group(2).split(".")
        parts[-1] = str(int(parts[-1]) + 1)
        return m.group(1) + ".".join(parts) + '"'
    pack = re.sub(r'^(version = ")([0-9.]+)"', bump, pack, count=1, flags=re.M)
with open(pack_path, "w", newline="\n") as f:
    f.write(pack)

mods = sum(1 for e in entries if e[0].startswith("mods/"))
ver = re.search(r'^version = "([^"]+)"', pack, re.M).group(1)
print(f"index.toml rebuilt: {len(entries)} files ({mods} mods). Pack version {ver}.")
