"""Black-box checks for the native application, with no browser or network fetch."""
import http.client
from pathlib import Path
import re
import sys
from urllib.parse import urlencode

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "http"))
from loopback import run


def verify(port):
    def send(path, method="GET", status=200, data=None, hx=False, cookie="", **headers):
        if hx:
            headers["HX-Request"] = "true"
        if cookie:
            headers["Cookie"] = cookie
        if data is not None:
            headers["Content-Type"] = "application/x-www-form-urlencoded"
            data = urlencode(data)
        conn = http.client.HTTPConnection("127.0.0.1", port, timeout=4)
        try:
            conn.request(method, path, data, headers)
            r = conn.getresponse()
            body = r.read().decode()
            assert r.status == status, (path, status, r.status, body[:100])
            if status != 413:
                assert r.getheader("Cache-Control") == "private, no-store"
                assert r.getheader("X-Content-Type-Options") == "nosniff"
            if status == 303:
                assert r.getheader("Location") == "/tasks"
            return body, r.headers
        finally:
            conn.close()

    def token(page):
        return re.search('name="csrf" value="([^"]+)"', page)[1]

    page, fields = send("/tasks")
    cookie = fields["Set-Cookie"].split(";")[0]
    csrf = token(page)
    assert "HttpOnly; SameSite=Strict" in fields["Set-Cookie"]
    assert page.startswith("<!doctype html>") and page.count("<script ") == 1
    assert 'src="/htmx.min.js" integrity="sha384-' in page and " defer></script>" in page
    assert all(f"{k}&quot;:false" in page for k in ("allowEval", "allowScriptTags", "historyRestoreAsHxRequest"))
    assert "&quot;422&quot;,&quot;swap&quot;:true" in page
    js, fields = send("/htmx.min.js")
    assert fields["Content-Type"] == "application/javascript" and js == Path("htmx.min.js").read_text()
    assert send("/tasks", "HEAD")[0] == ""
    partial = send("/tasks", hx=True, cookie=cookie)[0]
    assert partial == re.search(r'<section id="tasks">.*?</section>', page)[0]
    assert "<script" not in partial
    assert send("/tasks", hx=True, cookie=cookie, **{"HX-History-Restore-Request": "true"})[0] == page
    assert "Read a book" in send("/tasks?page=2")[0]
    assert "Water plants" not in send("/tasks?q=tea")[0]
    send("/tasks?page=0", status=400)
    send("/tasks?q=" + "X" * 101, status=400)
    send("/create", "GET", 405)
    send("/tasks", "PUT", 405)
    send("/unknown", status=404)
    send("/create", "POST", 413, {"title": "x" * 4097}, cookie=cookie)
    other = token(send("/tasks")[0])
    assert other != csrf
    for invalid in ({}, {"csrf": "bad"}, {"csrf": other}):
        send("/delete?id=1", "POST", 403, invalid, True, cookie)
    send("/delete?id=1", "POST", 403, {"csrf": csrf}, True)
    assert send("/tasks", cookie=cookie)[0] == page
    for hx in (False, True):
        error = send("/create", "POST", 422, {"csrf": csrf, "title": " "}, hx, cookie)[0]
        assert 'role="alert"' in error and 'aria-describedby="error"' in error
        assert ("<script" in error) != hx
    malicious = '<img src=x hx-on:click="bad()"> & tea'
    send("/create", "POST", 303, {"csrf": csrf, "title": malicious}, cookie=cookie)
    created = send("/tasks", cookie=cookie)[0]
    assert "&lt;img" in created and "&quot;bad()&quot;" in created and "<img" not in created
    for path, expected in (("edit", "Edited"), ("toggle", "1 of 4 complete"), ("delete", "0 of 3 complete")):
        send("/" + path + "?id=4", "POST", 303, {"csrf": csrf, "title": "Edited"}, cookie=cookie)
        result = send("/tasks", cookie=cookie)[0]
        assert result.startswith("<!doctype html>") and expected in result
    assert "Edited" not in result
    send("/tasks?q=%00", status=500)
    assert send("/tasks", cookie=cookie)[0] == page


if __name__ == "__main__":
    run(sys.argv[1], verify)
