"""Extract the HTML names from a downloaded WHATWG index, independently of the DSL."""
from html.parser import HTMLParser
from pathlib import Path
import sys


class Index(HTMLParser):
    in_table = False
    heading = False
    done = False

    def __init__(self):
        super().__init__()
        self.names = []

    def handle_starttag(self, tag, attrs):
        if tag == "table" and not self.done:
            self.in_table = True
        if tag in ("th", "td", "tr"):
            self.heading = tag == "th"

    def handle_endtag(self, tag):
        if tag == "table":
            self.done = True
            self.in_table = False

    def handle_data(self, data):
        if self.in_table and self.heading and data.strip().isascii() and data.strip().isalnum():
            name = data.strip()
            if name.islower() and name not in ("math", "svg", "autonomous", "custom", "elements"):
                self.names.append(name)


index = Index()
index.feed(Path(sys.argv[1]).read_text(encoding="utf-8"))
print(*sorted(index.names), sep="\n")
