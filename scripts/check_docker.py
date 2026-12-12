"""Build and smoke-test EDIS locally without using provider credentials."""

import shutil
import subprocess
import time
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def docker(*args, capture=False):
    return subprocess.run(
        ["docker", *args], cwd=ROOT, check=True, text=True,
        stdout=subprocess.PIPE if capture else None,
    ).stdout


def main():
    if not shutil.which("docker"):
        raise SystemExit("Docker CLI missing. Install and start a Linux Docker engine.")
    docker("version")
    image = "edis:phase1"
    docker("build", "--tag", image, ".")
    name = "edis-check-" + uuid.uuid4().hex
    docker("run", "--detach", "--name", name, "--network", "none",
           "-e", "GROQ_API_KEY=test-only", "-e", "HF_TOKEN=test-only", image)
    try:
        for _ in range(60):
            status = docker("inspect", "--format",
                            "{{.State.Status}} {{.State.Health.Status}}",
                            name, capture=True).strip()
            if status == "running healthy":
                break
            if not status.startswith("running "):
                raise RuntimeError(status)
            time.sleep(2)
        else:
            raise TimeoutError("Docker health check did not pass within 120 seconds")
        docker("exec", name, "python", "-c", """
import json, os, tempfile, urllib.request
assert os.getuid() != 0
for folder in ('/app/output', '/app/logs'):
    with tempfile.TemporaryFile(dir=folder):
        pass
for path in ('/api/health', '/', '/docs'):
    with urllib.request.urlopen('http://127.0.0.1:8080' + path, timeout=10) as r:
        assert r.status == 200
        if path == '/api/health':
            assert json.load(r)['status'] == 'ok'
        print(path, r.status)
""")
    except Exception:
        docker("logs", "--tail", "40", name)
        raise
    finally:
        docker("rm", "--force", "--volumes", name)
    print("Docker smoke test passed.")


if __name__ == "__main__":
    main()
