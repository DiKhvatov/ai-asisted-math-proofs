"""Install only the official macOS arm64 archive in the project."""
import hashlib
import platform
import subprocess
import tempfile
from pathlib import Path

from sandbox import ROOT, LEAN_HOME, LEAN

SHA256 = "09f5534815844869414274628b8dfa86be0a20df2d38c2a615e9afc0b06536c0"
URL = f"https://github.com/leanprover/lean4/releases/download/v4.19.0/{LEAN_HOME.name}.zip"


def setup():
    if platform.system() != "Darwin" or platform.machine() != "arm64":
        raise SystemExit("This backend requires Apple Silicon macOS")
    if (ROOT/"lean-toolchain").read_text().strip() != "leanprover/lean4:v4.19.0":
        raise SystemExit("unexpected toolchain")
    if not LEAN_HOME.exists():
        archive = ROOT/".lean.zip"
        if not archive.exists():
            part = ROOT/".lean.zip.part"
            subprocess.run(["curl", "-fLSs", "--retry", "2", "-o", part, URL], check=True)
            part.rename(archive)
        h = hashlib.sha256()
        with archive.open("rb") as f:
            for block in iter(lambda: f.read(1048576), b""):
                h.update(block)
        if h.hexdigest() != SHA256:
            raise SystemExit("unexpected .lean.zip SHA256: "+h.hexdigest())
        LEAN_HOME.parent.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=LEAN_HOME.parent) as stage:
            subprocess.run(["unzip","-q",archive,"-d",stage], check=True)
            (Path(stage)/LEAN_HOME.name).rename(LEAN_HOME)
    version = subprocess.check_output([LEAN, "--version"], text=True)
    if "version 4.19.0," not in version:
        raise SystemExit("unexpected Lean version")
    print(version.strip())


if __name__ == "__main__":
    setup()
