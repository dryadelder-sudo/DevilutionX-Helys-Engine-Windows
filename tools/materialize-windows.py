#!/usr/bin/env python3
"""Materialize a Windows WIP from a verified base and exact public Git tree."""
import hashlib, json, stat, subprocess, sys, zipfile
from pathlib import Path, PurePosixPath

base_zip, public, out = map(Path, sys.argv[1:4])
expected = sys.argv[4]
base_digest = "c229272a1ce9deea873c6e35d51638d9d2b5be8c10dfe840a2bcd5ab8a820651"
actual = subprocess.check_output(["git", "-C", str(public), "rev-parse", "HEAD"], text=True).strip()
assert actual == expected, (actual, expected)
assert not out.exists()
out.mkdir(parents=True)
def safe(path):
    p = PurePosixPath(path)
    assert not p.is_absolute() and ".." not in p.parts and ":" not in path, path
    return path
def sha(data):
    return hashlib.sha256(data).hexdigest()
files = {}

def retired(path):
    # Match the main overlay prepare.py exclusion, even on a case-insensitive host.
    return path.casefold().startswith("android-project/app/src/main/static-assets/architecture/")

def install(path, data):
    path = safe(path)
    assert not retired(path), ("Retired architecture must not ship", path)
    assert not path.lower().endswith((".pfx",".jks",".keystore",".p12",".mpq",".glb")), path
    dest = out / path
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    files[path] = sha(data)

# Use only the already-published upstream v0.8 corresponding source.
# The separate archived private development repository is never accessed.
assert sha(base_zip.read_bytes()) == base_digest, "Published baseline checksum mismatch"
seen = set()
with zipfile.ZipFile(base_zip) as archive:
    assert archive.testzip() is None
    for member in archive.infolist():
        if member.is_dir():
            continue
        name = safe(member.filename)
        assert name.startswith("diablo-first-person/"), name
        assert not stat.S_ISLNK(member.external_attr >> 16), name
        path = safe(name[len("diablo-first-person/"):])
        assert path.casefold() not in seen, path
        seen.add(path.casefold())
        if retired(path):
            continue  # Do not resurrect the removed Clay catalog from v0.8.
        install(path, archive.read(member))

raw = subprocess.check_output(["git", "-C", str(public), "ls-tree", "-r", "-z", expected, "--", "overlay", "notices", "LICENSE.md"])
for record in raw.split(b"\0"):
    if not record: continue
    meta, rawpath = record.split(b"\t", 1)
    mode, kind, oid = meta.decode().split()
    path = safe(rawpath.decode("utf-8"))
    assert kind == "blob" and mode in ("100644", "100755"), path
    src = public / path
    assert src.is_file() and not src.is_symlink(), path
    data = src.read_bytes()
    git_hash = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    if git_hash != oid:
        data = subprocess.check_output(["git", "-C", str(public), "cat-file", "blob", oid])
        git_hash = hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()
    assert git_hash == oid, ("public git blob", path)
    target = path[8:] if path.startswith("overlay/") else "HELYS-NOTICES/" + path[8:] if path.startswith("notices/") else path
    install(target, data)

assert not (out / "android-project/app/src/main/static-assets/architecture").exists()
assert not any(retired(path) for path in files)
assert all((out / ("assets/kayo/" + n)).is_file() for n in ("houses.bin","housemesh.bin","landmarks.bin","dungeonkit.bin","dungeontex.bin","hellsky.bin"))
tree_hash = sha(json.dumps(files, sort_keys=True, separators=(",",":")).encode())
result = {"public_commit":actual, "public_base_release":"v0.8", "public_base_sha256":base_digest, "prepared_files":len(files), "prepared_tree_sha256":tree_hash, "files":files}
Path("Helys-Windows-source-manifest.json").write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
with zipfile.ZipFile("Helys-Windows-source.zip","w",compression=zipfile.ZIP_DEFLATED,compresslevel=5) as z:
    for path in sorted(files):
        z.write(out/path, "diablo-first-person/"+path)
with zipfile.ZipFile("Helys-Windows-source.zip") as z:
    assert z.testzip() is None
print("Verified exact public checkout and published base:",actual,len(files),tree_hash)
