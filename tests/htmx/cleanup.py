"""Exercise the same loopback supervisor on failure, timeout and interruption."""
import os
from pathlib import Path
import signal
import socket
import subprocess
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "http"))
from loopback import run


def fail(port):
    Path("probe.port").write_text(str(port))
    if sys.argv[2] == "interrupt":
        os.kill(os.getpid(), signal.SIGTERM)
    if sys.argv[2] == "assert":
        raise AssertionError("forced assertion")
    with socket.create_connection(("127.0.0.1", port), timeout=.2) as connection:
        connection.recv(1)


def verify(server):
    for mode, marker in (("assert", "forced assertion"), ("timeout", "TimeoutError"), ("interrupt", "")):
        with tempfile.TemporaryDirectory() as work:
            Path(work, "htmx.min.js").write_text("")
            child = subprocess.run([sys.executable, "-B", __file__, server, mode], cwd=work,
                                   capture_output=True, text=True, timeout=10)
            assert child.returncode != 0 and marker in child.stderr, child
            if mode == "interrupt":
                assert child.returncode == 128 + signal.SIGTERM
            port = int(Path(work, "probe.port").read_text())
            with socket.socket() as sock:
                sock.settimeout(1)
                assert sock.connect_ex(("127.0.0.1", port)) != 0, mode
        assert not Path(work).exists()
    print("Loopback teardown passed")


if __name__ == "__main__":
    if len(sys.argv) == 2:
        verify(sys.argv[1])
    else:
        run(sys.argv[1], fail)
