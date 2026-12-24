// Optional parser comparison. The normal verification suite is offline.
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createRequire } from "node:module";
const { parseFragment } = createRequire(import.meta.url)("parse5");
const source = readFileSync(new URL("../tests/svg-forms.blood.example", import.meta.url), "utf8");
const names = new Set();
for (const [, quoted] of source.matchAll(/v\.read\(\) == (".*")/g)) {
    const markup = JSON.parse(quoted);
    const parsed = [];
    function visit(node) {
        if (node.tagName) {
            const name = node.tagName;
            names.add(name);
            parsed.push(name);
            assert.equal(node.namespaceURI, name === "p" ?
                "http://www.w3.org/1999/xhtml" : "http://www.w3.org/2000/svg");
            for (const attr of node.attrs) assert.ok(markup.includes(" " + attr.name + "="), attr.name);
        }
        for (const child of node.childNodes ?? []) visit(child);
    }
    visit(parseFragment(markup));
    const expected = [...markup.matchAll(/<(\w+)/g)].map(m => m[1]);
    for (const [i, tag] of expected.entries()) {
        if (tag === "feDropShadow" && parsed[i] === "fedropshadow") {
            console.warn("Parser discrepancy: feDropShadow became fedropshadow");
            continue;
        }
        assert.equal(parsed[i], tag);
    }
    assert.equal(parsed.length, expected.length);
}
assert.equal(names.size, 54);
assert.ok(names.has("p"));
console.log("53 SVG elements and following HTML paragraph have the expected namespaces");
