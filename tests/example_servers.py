"""Exercise the documented live selectors with bounded startup and cleanup."""

import http.client
import os
from pathlib import Path
import re
import select
import signal
import socket
import subprocess
import tempfile
import time


def serve(key, path, expected, stop):
    with tempfile.TemporaryDirectory() as work:
        proc = subprocess.Popen(
            ["sh", "examples/run.sh", key],
            stdout=subprocess.PIPE,
            env=dict(os.environ, TMPDIR=work),
            start_new_session=True,
        )
        port = None
        try:
            end = time.monotonic() + 90
            while time.monotonic() < end:
                if not select.select(
                    [proc.stdout], [], [], max(0, end - time.monotonic())
                )[0]:
                    break
                line = os.read(proc.stdout.fileno(), 4096)
                if not line:
                    break
                match = re.search(rb"http://127\.0\.0\.1:(\d+)\n", line)
                if match:
                    port = int(match[1])
                    break
            if not port:
                raise RuntimeError(f"{key}: no loopback address")
            conn = http.client.HTTPConnection("127.0.0.1", port, timeout=5)
            try:
                conn.request("GET", path)
                reply = conn.getresponse()
                if reply.status != 200 or expected not in reply.read():
                    raise RuntimeError(f"{key}: incorrect response")
            finally:
                conn.close()
            proc.send_signal(stop)
            proc.wait(timeout=10)
            with socket.socket() as sock:
                sock.settimeout(1)
                if sock.connect_ex(("127.0.0.1", port)) == 0:
                    raise RuntimeError(f"{key}: listener still running")
            if list(Path(work).glob("html-http.*")):
                raise RuntimeError(f"{key}: workspace leak")
        finally:
            if proc.poll() is None:
                os.killpg(proc.pid, signal.SIGKILL)
                proc.wait()
            proc.stdout.close()
    print("Server verified", key, flush=True)


if __name__ == "__main__":
    failed = subprocess.run(
        ["python3", "-B", "tests/http/loopback.py", "/usr/bin/false"],
        capture_output=True,
        text=True,
        timeout=10,
    )
    if failed.returncode == 0 or "server startup failed" not in failed.stderr:
        raise RuntimeError("expected failed startup")
    serve("serve-http", "/", b"<h1>Welcome</h1>", signal.SIGINT)
    serve("serve-tasks", "/tasks", b"Task list", signal.SIGTERM)
