"""macOS Seatbelt. No unsandboxed fallback."""
import ctypes
import json
import os
from pathlib import Path
import resource
import selectors
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parent.parent
LEAN_HOME = ROOT / ".tools/lean-4.19.0-darwin_aarch64"
LEAN = LEAN_HOME / "bin/lean"
PYTHON = Path(sys.executable).resolve()
LIMITS = dict(cpu=5, wall=10, rss_mb=512, output=32768, heartbeats=200000)


class InfrastructureError(Exception):
    pass


def profile(runtime):
    def quoted(path):
        return json.dumps(str(path), ensure_ascii=False)
    ancestors = "".join(f"(literal {quoted(p)})" for p in runtime.parents)
    return f"""(version 1)
    (deny default)
    (allow process-exec)
    (allow sysctl-read)
    (allow file-read-metadata {ancestors})
    (allow file-read* (literal "/") (literal "/dev/urandom")
      (subpath "/usr/lib") (subpath "/System/Library")
      (subpath {quoted(runtime)}))"""


def limits(mathlib=False):
    for key, n in [(resource.RLIMIT_CPU, 30 if mathlib else LIMITS["cpu"]), (resource.RLIMIT_CORE, 0),
                   (resource.RLIMIT_FSIZE, 0), (resource.RLIMIT_NOFILE, 256 if mathlib else 64)]:
        resource.setrlimit(key, (n, n))


def execute(payload, *, worker=None, wall=None, rss_mb=None, mathlib=False):
    if sys.platform != "darwin" or os.getuid() == 0:
        raise InfrastructureError("requires non-root macOS")
    if worker is None:
        if not LEAN.is_file():
            raise InfrastructureError("missing Lean; make setup")
        runtime = LEAN_HOME
        command = [str(LEAN), "-j2" if mathlib else "-j1", "--stdin"]
    else:
        runtime = Path(sys.base_prefix).resolve()
        if not runtime.is_relative_to("/Library/Developer/CommandLineTools/Library/Frameworks/Python3.framework"):
            raise InfrastructureError("use Apple CLT /usr/bin/python3")
        command = [str(PYTHON), "-I", "-S", "-B", "-c", worker]
    policy = profile(runtime)
    env = {"LANG": "en_US.UTF-8", "HOME": "/nonexistent"}
    if mathlib:
        lib = (ROOT/".tools/mathlib").resolve()
        paths = [lib/".lake/build/lib/lean", *sorted(lib.glob(".lake/packages/*/.lake/build/lib/lean"))]
        if worker or not (paths[0]/"Mathlib.olean").exists() or ":" in str(lib):
            raise InfrastructureError("missing Mathlib or invalid path")
        env["LEAN_PATH"] = os.pathsep.join(map(str, paths))
        policy += "\n(allow file-read* " + " ".join(
            f"(subpath {json.dumps(str(p), ensure_ascii=False)})" for p in paths)+")"
        policy += "\n(allow file-read-metadata "+" ".join(
            f"(literal {json.dumps(str(p), ensure_ascii=False)})" for p in
            sorted({q for path in paths for q in path.parents}))+")"
    # Darwin proc_taskinfo starts with virtual_size, resident_size.
    task_info = ctypes.CDLL("/usr/lib/libproc.dylib").proc_pidinfo
    info = (ctypes.c_uint64 * 12)()
    deadline = time.monotonic() + (LIMITS["wall"] if wall is None else wall)
    with tempfile.TemporaryDirectory() as cwd, selectors.DefaultSelector() as sel:
        with subprocess.Popen(["/usr/bin/sandbox-exec", "-p", policy, *command],
                              cwd=cwd, env=env,
                              stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                              stderr=subprocess.STDOUT, preexec_fn=lambda: limits(mathlib)) as child:
            try:
                pending = memoryview(payload.encode())
                os.set_blocking(child.stdin.fileno(), False)
                sel.register(child.stdin, selectors.EVENT_WRITE)
                sel.register(child.stdout, selectors.EVENT_READ)
                output = bytearray()
                while child.poll() is None or not child.stdout.closed:
                    if time.monotonic() >= deadline:
                        raise InfrastructureError("wall_timeout")
                    size = task_info(child.pid, 4, 0, info, ctypes.sizeof(info))
                    if size <= 0:
                        # Darwin may tear down task_info before waitpid reports exit.
                        try:
                            child.wait(timeout=.1)
                        except subprocess.TimeoutExpired:
                            raise InfrastructureError("RSS monitor unavailable")
                    if size > 0 and info[1] > (rss_mb or LIMITS["rss_mb"]) * 2**20:
                        raise InfrastructureError("rss_limit")
                    for key, _ in sel.select(.01):
                        if key.fileobj is child.stdin:
                            try:
                                pending = pending[os.write(key.fd, pending[:4096]):]
                            except BlockingIOError:
                                continue
                            except BrokenPipeError:
                                pending = b""
                            if not pending:
                                sel.unregister(child.stdin)
                                child.stdin.close()
                        else:
                            chunk = os.read(key.fd, 4096)
                            if not chunk:
                                sel.unregister(child.stdout)
                                child.stdout.close()
                            output.extend(chunk)
                            if len(output) > LIMITS["output"]:
                                raise InfrastructureError("output_limit")
                return child.returncode, output.decode(errors="replace")
            finally:
                if child.poll() is None:
                    child.kill()
                child.wait()
