"""Check live stylesheet reloads against the running Blood handler."""
from pathlib import Path
import subprocess
import sys
import urllib.error
import urllib.request


def request(url):
    try:
        response = urllib.request.urlopen(url + "/assets/app.css", timeout=5)
    except urllib.error.HTTPError as error:
        response = error
    with response:
        return response.status, response.headers, response.read()


def check(server):
    path = Path("fixture/view.blood")
    path.parent.mkdir()
    path.write_text("namespace fixture\nfn card() -> tw.Style { tw.s().flex() }\n")
    with subprocess.Popen([server], stdout=subprocess.PIPE, text=True) as process:
        try:
            url = process.stdout.readline().strip()
            assert url.startswith("http://127.0.0.1:"), url
            status, headers, body = request(url)
            assert status == 200 and headers["Cache-Control"] == "no-store"
            assert headers["Content-Type"] == "text/css; charset=utf-8"
            assert b".flex{" in body and b".grid{" not in body

            path.write_text("namespace fixture\nfn card() -> tw.Style { tw.s().grid() }\n")
            status, headers, body = request(url)
            assert status == 200 and headers["Cache-Control"] == "no-store"
            assert b".grid{" in body and b".flex{" not in body

            path.write_text("namespace fixture\nfn card(pad: tw.Space) -> tw.Style { tw.s().p(pad) }\n")
            status, headers, body = request(url)
            assert status == 500 and headers["Content-Type"] == "text/plain; charset=utf-8"
            assert headers["X-Content-Type-Options"] == "nosniff"
            assert b"fixture/view.blood:2:" in body and b"tw.safelist" in body

            path.write_text("namespace fixture\nfn card() -> tw.Style { tw.s().bg_token(\"missing\") }\n")
            status, headers, body = request(url)
            assert status == 500 and headers["Cache-Control"] == "no-store"
            assert b"undefined theme token" in body
            path.write_text("namespace fixture\nfn card() -> tw.Style { tw.s().block() }\n")
            status, _, body = request(url)
            assert status == 200 and b".block{" in body
        finally:
            process.terminate()
            process.wait(timeout=5)


if __name__ == "__main__":
    check(sys.argv[1])
