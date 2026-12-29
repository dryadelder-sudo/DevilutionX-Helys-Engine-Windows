"""Small synthetic archive regression; no actual game assets or baseline download."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import zipfile

materializer = Path(__file__).with_name("materialize-windows.py").read_text(encoding="utf-8")
retired = "android-project/app/src/main/static-assets/architecture/local-models.arc"
required = ("houses.bin", "housemesh.bin", "landmarks.bin", "dungeonkit.bin", "dungeontex.bin", "hellsky.bin")
with tempfile.TemporaryDirectory() as work:
    root = Path(work)
    archive = root / "synthetic.zip"
    with zipfile.ZipFile(archive, "w") as z:
        z.writestr("diablo-first-person/" + retired, b"synthetic retired fixture")
        z.writestr("diablo-first-person/assets/keep.txt", b"keep")
    # Change the expected digest only in this isolated synthetic test copy.
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    script = root / "materialize-fixture.py"
    script.write_text(re.sub(r'base_digest = "[0-9a-f]{64}"', f'base_digest = "{digest}"', materializer, count=1), encoding="utf-8")
    repo = root / "public"
    repo.mkdir()
    def git(*args):
        return subprocess.check_output(["git", "-C", str(repo), *args], text=True, stderr=subprocess.STDOUT).strip()
    git("init")
    git("config", "user.name", "Helys test")
    git("config", "user.email", "test@example.invalid")
    git("config", "core.autocrlf", "false")
    git("config", "commit.gpgsign", "false")
    for name in required:
        p = repo / "overlay/assets/kayo" / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(b"synthetic fixture")
    git("add", ".")
    git("commit", "-m", "synthetic fixture")
    def run(out):
        return subprocess.run([sys.executable, str(script), str(archive), str(repo), str(out), git("rev-parse", "HEAD")], cwd=root, capture_output=True, text=True)
    out = root / "prepared"
    result = run(out)
    assert result.returncode == 0, result.stderr
    assert not (out / retired).exists()
    assert (out / "assets/keep.txt").read_bytes() == b"keep"
    manifest = json.loads((root / "Helys-Windows-source-manifest.json").read_text())
    assert retired not in manifest["files"]
    with zipfile.ZipFile(root / "Helys-Windows-source.zip") as z:
        assert "diablo-first-person/" + retired not in z.namelist()
    # Overlay must not reintroduce the excluded file even with mixed case.
    p = repo / "overlay" / retired.upper()
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(b"synthetic forbidden fixture")
    git("add", ".")
    git("commit", "-m", "synthetic reintroduction")
    result = run(root / "rejected")
    assert result.returncode != 0 and "Retired architecture must not ship" in result.stderr, result.stderr
print("Windows materializer: retired baseline excluded, overlay reintroduction rejected, manifest and source zip verified.")
