"""Check actual HTTP/1.1 bytes, including payloads that HEAD clients discard."""
from email.parser import BytesHeaderParser
import http.client
from urllib.parse import urlencode
import os
import re
import select
import signal
import socket
import subprocess
import sys
import time


def check_response(raw, status, expected, head=False):
    first, headers = raw.split(b"\r\n", 1)
    assert first.startswith(f"HTTP/1.1 {status} ".encode()), first
    fields, body = headers.split(b"\r\n\r\n", 1)
    parsed = BytesHeaderParser().parsebytes(fields + b"\r\n\r\n")
    media = "text/plain" if status == 500 else "text/html; charset=utf-8"
    assert parsed.get_all("Content-Type") == [media], fields
    assert parsed.get_all("Content-Length") == [str(len(expected))], fields
    assert parsed.get_all("Connection") == ["close"], fields
    assert "Transfer-Encoding" not in parsed and "X-Fake" not in parsed
    assert body == (b"" if head else expected), (first, len(body), body[:100])
    return parsed


def request(port, path, expected, status=200, head=False):
    method = "HEAD" if head else "GET"
    raw = bytearray()
    deadline = time.monotonic() + 5
    with socket.create_connection(("127.0.0.1", port), timeout=2) as conn:
        conn.sendall(f"{method} {path} HTTP/1.1\r\nHost: localhost\r\nConnection: close\r\n\r\n".encode())
        while True:
            conn.settimeout(max(0.001, deadline - time.monotonic()))
            block = conn.recv(65536)
            if not block:
                break
            raw.extend(block)
            if len(raw) > len(expected.encode()) + 8192 or time.monotonic() >= deadline:
                raise RuntimeError(f"unbounded response to {method} {path}")
    return check_response(bytes(raw), status, expected.encode(), head)


def page(title, content, aside=""):
    return (f'<!doctype html><html><head><title>{title}</title></head><body>'
            f'<nav><a href="/">Home</a></nav>{aside}<main>{content}</main>'
            '<footer><small>Shop</small></footer></body></html>')


PROFILE = '<article><h2>A&amp;B</h2></article>'
NOTICES = ('<section id="notifications"><h2>Notifications</h2>'
           '<ul><li>New &amp; paid</li><li>Shipped</li></ul></section>')
DASHBOARD = page(
    "Dashboard",
    PROFILE + '<table><thead><tr><th scope="col">Order</th></tr></thead>'
    '<tbody><tr><td>A&lt;1</td></tr><tr><td>B</td></tr></tbody></table>'
    '<nav aria-label="Pages"><a href="/orders?page=2">Next</a></nav>' + NOTICES,
    '<aside><a href="/account">Account</a></aside>',
)
LARGE = '<!doctype html><html><body>' + '<p>0123456789</p>' * 8192 + '</body></html>'


def contact_flow(port):
    def send(message=None):
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=4)
        try:
            if message is None:
                conn.request("GET", "/contact")
            else:
                conn.request("POST", "/contact", urlencode({"message": message}),
                             {"Content-Type": "application/x-www-form-urlencoded"})
            response = conn.getresponse()
            return response.status, response.read().decode(), response.getheader("Location")
        finally:
            conn.close()

    status, page_body, _ = send()
    assert status == 200 and '<label for="message">Message</label>' in page_body
    status, error, _ = send("<b>&")
    assert status == 422 and 'aria-describedby="reason"' in error and 'id="reason"' in error
    assert 'aria-invalid="true"' in error and 'value="&lt;b&gt;&amp;"' in error and "<b>" not in error
    assert send("Hello there") == (303, "", "/contact")
    for _ in range(2):
        assert "Messages accepted: 1" in send()[1]
    print("Contact flow passed")


def verify(port):
    contact_flow(port)
    request(port, "/", page("Home", "<h1>Welcome</h1>"))
    for head in (False, True):
        headers = request(port, "/dashboard", DASHBOARD, head=head)
        assert headers.get_all("Cache-Control") == ["no-store"]
        assert headers.get_all("X-Content-Type-Options") == ["nosniff"]
        request(port, "/unicode", "<p>café 茶</p>", head=head)
    request(port, "/notifications", NOTICES)
    request(port, "/missing", page("Missing", '<p class="alert">Page not found</p>'), 404)
    request(port, "/validation", '<a href="#email">Correct the email address</a>'
            '<label for="email">Email</label><input id="email" aria-invalid="true" '
            'aria-describedby="hint error" type="email" required>'
            '<p id="hint">Work address</p><p id="error">A&amp;B &lt;bad&gt;</p>', 422)
    request(port, "/empty", "")
    request(port, "/escape", '<p title="&quot;&lt;&amp;&gt;&#39;">'
            '&lt;script&gt;&amp;&quot;&#39;\r\nX-Fake: yes</p>')
    request(port, "/large", LARGE)
    request(port, "/failure", "Internal server error", 500)
    request(port, "/account", page("Account", PROFILE))


def stop(signum, frame):
    raise SystemExit(128 + signum)


def run(server, check=verify):
    if not __debug__:
        raise RuntimeError("loopback checks require Python assertions")
    for sig in (signal.SIGTERM, signal.SIGHUP, signal.SIGINT):
        signal.signal(sig, stop)
    with subprocess.Popen([server], stdout=subprocess.PIPE) as proc:
        try:
            if not select.select([proc.stdout], [], [], 5)[0]:
                raise TimeoutError("no loopback URL from server")
            line = os.read(proc.stdout.fileno(), 128)
            match = re.fullmatch(rb"http://127\.0\.0\.1:(\d+)\n", line)
            if not match:
                raise RuntimeError(f"server startup failed: {line!r}")
            check(int(match[1]))
        finally:
            proc.terminate()
            try:
                proc.wait(timeout=2)
            except subprocess.TimeoutExpired:
                proc.kill()
                proc.wait(timeout=2)
    print("HTTP loopback checks passed")


if __name__ == "__main__":
    run(sys.argv[1])
