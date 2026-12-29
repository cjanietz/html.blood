"""Compare rendered HTML classes with selectors from the built stylesheet."""
import re
import sys

from app_loopback import load_page, request, serve


ESCAPE = r"\\(?:[0-9a-fA-F]{1,6}[ \t\r\n\f]?|[^\r\n\f])"
IDENTIFIER = rf"(?:{ESCAPE}|[a-zA-Z0-9_-])+"
SELECTOR = re.compile(rf"(?:^|[{{}},])\s*\.({IDENTIFIER})(?=[\s:{{>,])")
UNESCAPE = re.compile(r"\\(?:([0-9a-fA-F]{1,6})[ \t\r\n\f]?|([^\r\n\f]))")


def css_classes(css):
    utilities = css.split("@layer utilities", 1)[1]
    return {
        UNESCAPE.sub(lambda match: chr(int(match[1], 16)) if match[1] else match[2], ident)
        for ident in SELECTOR.findall(utilities)
    }


def check(server):
    with serve(server, production=True) as url:
        page = load_page(url)
        status, _, css = request(url + page.link["href"])
        assert status == 200 and page.classes
        missing = page.classes - css_classes(css.decode())
        assert not missing, f"Missing generated selectors: {sorted(missing)}"
        print(f"Generated selectors cover all {len(page.classes)} rendered classes")


if __name__ == "__main__":
    check(sys.argv[1])
