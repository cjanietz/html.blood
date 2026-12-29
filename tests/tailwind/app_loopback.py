"""Exercise both serving modes of the styled example."""
import contextlib
import hashlib
from html.parser import HTMLParser
from pathlib import Path
import subprocess
import sys
import urllib.error
import urllib.request


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.link = {}
        self.classes = set()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link" and attrs.get("rel") == "stylesheet":
            self.link = attrs
        self.classes.update(attrs.get("class", "").split())


@contextlib.contextmanager
def serve(server, production=False):
    args = [server, "--production"] if production else [server]
    with subprocess.Popen(args, stdout=subprocess.PIPE, text=True) as process:
        try:
            url = process.stdout.readline().strip()
            assert url.startswith("http://127.0.0.1:"), url
            yield url
        finally:
            process.terminate()
            process.wait(timeout=5)


def request(url, headers=None, method=None):
    req = urllib.request.Request(url, headers=headers or {}, method=method)
    try:
        response = urllib.request.urlopen(req, timeout=5)
    except urllib.error.HTTPError as error:
        response = error
    with response:
        return response.status, response.headers, response.read()


def load_page(url):
    status, _, html = request(url + "/")
    assert status == 200 and b"Save changes" in html
    page = Page()
    page.feed(html.decode())
    assert page.link
    return page


def check(server):
    with serve(server) as url:
        page = load_page(url)
        assert page.link["href"] == "/assets/app.css"
        status, headers, body = request(url + page.link["href"])
        assert status == 200 and headers["Cache-Control"] == "no-store"
        assert b".px-6{" in body

    with serve(server, production=True) as url:
        page = load_page(url)
        href = page.link["href"]
        status, headers, css = request(url + href)
        assert status == 200 and headers["Cache-Control"] == "public, max-age=31536000, immutable"
        digest = hashlib.sha256(css).hexdigest()
        assert href == f"/assets/app.{digest}.css"
        assert Path("dist", Path(href).name).read_bytes() == css
        assert headers["ETag"] == f'"{digest}"' and page.link["integrity"].startswith("sha256-")
        status, _, empty = request(url + href, {"If-None-Match": headers["ETag"]})
        assert status == 304 and not empty
        status, head, empty = request(url + href, method="HEAD")
        assert status == 200 and int(head["Content-Length"]) == len(css) and not empty
    print("Tailwind application verified")


if __name__ == "__main__":
    check(sys.argv[1])
