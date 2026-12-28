"""Build the lookup pages from compiler output and reviewed family notes."""

import json
from pathlib import Path
import re
import subprocess
import sys
from docs import ROOT, require

OUT = ROOT / "docs/reference"
ADAPTER = ROOT / "tools/adapter-api-v2.json"
# Topic, in-depth guide and independent client shared by the entries in that family.
FAMILIES = {
    "rendering": (
        "Documents and fragments",
        "rendering",
        "examples/homepage",
        "A document adds a doctype and root. A fragment adds neither. The callback runs synchronously. Match the result before reading or transferring the completed value.",
    ),
    "builder": (
        "Writing to a builder",
        "rendering-contract",
        "examples/rendering",
        "Borrow the active builder with mut. Writes append in order. A failure suppresses subsequent output. Finish a caller-owned builder exactly once.",
    ),
    "html": (
        "Completed HTML",
        "composition",
        "examples/fragments",
        "A completed value can be borrowed repeatedly. Taking its bytes consumes it. Only a fragment can be inserted as a child.",
    ),
    "errors": (
        "Rendering errors",
        "rendering-contract",
        "examples/errors",
        "An error replaces the entire result. Check the first rejection and start a fresh render to recover. No partial HTML is available.",
    ),
    "limits": (
        "Resource limits",
        "limits",
        "examples/limits",
        "Select the policy before rendering. An inclusive maximum accepts equality. Limited completion distinguishes a validation failure from an exhausted dimension.",
    ),
    "elements": (
        "HTML elements",
        "element-coverage",
        "tests/element-forms",
        "Pass options before a trailing child callback. Text shortcuts escape their input. A void element accepts no children. Invalid context or attributes fail completion.",
    ),
    "attributes": (
        "Global attributes",
        "attributes",
        "tests/attribute-forms",
        "Construct options in order. A consuming chain returns the next set. Class tokens combine. Other repeated present names fail at completion.",
    ),
    "accessibility": (
        "Roles and ARIA",
        "accessibility",
        "tests/attribute-forms",
        "Choose the semantic element first. Set a role or state on its attributes. Validate references and keyboard behavior in the application.",
    ),
    "forms": (
        "Form controls",
        "forms",
        "tests/form-attributes",
        "Supply the control options for its input kind. Invalid combinations can reject the render. The application validates submissions.",
    ),
    "htmx": (
        "HTMX options",
        "htmx-attributes",
        "tests/htmx-attributes",
        "Set one request verb per element. Invalid destinations or incompatible directives reject completion. Loading the browser runtime is separate.",
    ),
    "svg": (
        "Inline SVG",
        "svg",
        "tests/svg-forms",
        "Enter the SVG callback from HTML. Use typed coordinates and local resource references. Structural and value errors propagate to the outer render.",
    ),
    "custom-elements": (
        "Custom hosts",
        "custom-elements",
        "examples/extensions-fields",
        "Use an autonomous host with a checked field set. Mismatched host fields and duplicate names reject completion. Registration belongs to the browser application.",
    ),
    "http": (
        "Native HTTP adapter",
        "http",
        "tests/http/response",
        "Use the prepared workspace and its explicit HTTP grants. Convert completed values before sending headers. Check HTMX metadata and directive results independently.",
    ),
}
NOTES = {
    "document_limited": "Render a complete page under the given limits.",
    "document_with_limited": "Check a document including the attributes of its automatic root.",
    "fragment_limited": "Apply the policy to content without document wrappers.",
    "Builder.svg": "Enter a checked SVG scope and return to the HTML builder.",
    "Attrs.add_class": "Append a class token to the merged class value.",
    "Attrs.class_if": "Add a class only when enabled.",
    "Attrs.classes": "Append a list of class tokens in order.",
    "Attrs.classes_if": "Append all supplied classes only when enabled.",
    "Attrs.optional_lang": "Omit lang when the language is absent.",
    "Attrs.optional_title": "Omit title when the value is absent.",
    "Attrs.data": "Append a checked data-* field using a key suffix.",
    "Attrs.extension": "Supply a permitted legacy extension on a div.",
    "Attrs.hidden_until_found": "Request the until-found state of hidden.",
    "Attrs.with_id": "Set the ID on existing options.",
    "Attrs.with_role": "Choose a typed role.",
    "Attrs.hx_swap_with": "Set the swap mode with modifiers.",
    "Attrs.hx_swap_oob_with": "Configure an out-of-band swap with a target.",
    "Attrs.hx_poll_ms": "Request periodic updates in milliseconds.",
    "Attrs.hx_triggers": "Combine multiple triggers in one attribute.",
    "version": "Read the package version.",
    "Builder.new": "Start an empty fragment.",
    "Builder.with_capacity": "Reserve initial space without setting a limit.",
    "Builder.text": "Append literal text with escaping.",
    "Builder.insert": "Copy a completed fragment, retaining the original.",
    "Builder.finish": "Consume the builder and return the completed fragment or its first error.",
    "Builder.i64": "Write a signed decimal integer.",
    "Builder.u64": "Write an unsigned decimal integer.",
    "Html.read": "Borrow the serialized string.",
    "Html.take": "Transfer ownership of the serialized string.",
    "Html.len": "Count serialized UTF-8 bytes.",
    "Html.is_empty": "Check for zero serialized bytes.",
    "document": "Write a full document.",
    "document_with": "Set attributes on the automatic root.",
    "fragment": "Write content without a wrapper.",
    "RenderLimits.web": "Create an independent web policy.",
    "LimitedBuilder.new": "Select budgets and optional initial capacity.",
    "LimitedBuilder.finish": "Consume the owner and check the final result.",
    "LimitedBuilder.render": "Lend the active builder to another component.",
    "ok": "Transfer a completed body into a 200 response.",
    "response": "Transfer a completed body with the given status.",
    "into_safe_html": "Transfer the bytes to the native safe HTML type without another escape.",
    "inspect_hx": "Read and validate request metadata.",
    "with_hx": "Apply checked response directives.",
    "vary_hx": "Include representation selectors in Vary.",
    "wants_fragment": "Decide whether the request can receive a fragment.",
    "Attrs.merge": "Consume the left options and append the right.",
    "Attrs.combine": "Combine two borrowed sets in order.",
    "Attrs.new": "Start with no attributes.",
    "Builder.custom": "Open a checked custom host.",
    "Builder.external_script": "Emit a checked external script resource.",
    "hx_destination": "Check destination syntax for a request.",
    "hx_event_name": "Check a proposed event name.",
    "hx_object": "Encode supported data as a JSON object.",
    "HxSelector.value": "Serialize a valid selector.",
    "HxSwap.value": "Read the wire spelling of a swap mode.",
}


def family(file, name):
    if file.startswith("html_dsl_http/"):
        return "http"
    stem = Path(file).stem
    if name.startswith("Attrs.aria_"):
        return "accessibility"
    if name.startswith("Html"):
        return "html"
    if name.startswith("RenderError"):
        return "errors"
    if name.startswith("Builder.custom"):
        return "custom-elements"
    if name == "version" or name in ("document", "document_with", "fragment"):
        return "rendering"
    if stem.startswith(("svg", "htmx")):
        return stem.split("_")[0]
    if stem in ("aria", "roles", "accessibility"):
        return "accessibility"
    if stem in ("attributes", "globals"):
        return "attributes"
    if stem in (
        "controls",
        "textarea",
        "form_interactions",
        "file_accept",
        "input_rules",
        "autocomplete",
    ):
        return "forms"
    if stem in ("builder", "limits"):
        return stem
    if stem == "custom_elements":
        return "custom-elements"
    return "elements"


def members(body):
    """Split at Blood member boundaries, retaining nested variant payloads."""
    start = depth = 0
    for i, c in enumerate(body + "\n"):
        if c in "{([<":
            depth += 1
        if c in "})]>":
            depth -= 1
        if depth == 0 and c in ",\n":
            field = body[start:i].strip()
            start = i + 1
            if field and not field.startswith(("priv ", "//")):
                require(re.match(r"^(r#)?\w+", field), field)
                yield " ".join(field.split())
    require(depth == 0, body)


def inspect(package):
    def blood(*args):
        return json.loads(subprocess.check_output(["blood", *args, "--json"]))

    sys.path.insert(0, str(ROOT / "tests"))
    import toolchain
    toolchain.identity()
    rows = blood("map", "--sig", package)["sigs"]
    types = [r["name"] for r in rows if r["kind"] in ("enum", "struct")]
    result = blood("show", *types)
    require(
        result["ok"] and result["count"] == len(types) > 0,
        "incomplete type declarations",
    )
    bodies = {r["name"]: r["text"] for r in result["items"]}
    require(
        len(types) == len(bodies) and set(types) == bodies.keys(),
        "incomplete type bodies",
    )
    table = {}
    for row in rows:
        key, kind, sig, file = (row[k] for k in ("name", "kind", "sig", "file"))
        require(
            key.startswith(package + ".")
            and key not in table
            and row["visibility"] == "pub",
            key,
        )
        require(
            kind in ("fn", "struct", "enum", "impl", "const") and "..." not in sig, sig
        )
        name = key.split(".", 1)[1]
        if sig.startswith(f"pub {kind} {key}"):
            sig = sig.replace(key, name, 1)
        fields = []
        if kind in ("struct", "enum"):
            # Blood 0.0.26 returns source text from show and qualified signatures from map.
            declaration = re.search(
                rf"^pub {kind} {re.escape(name)}\s*\{{(.*)\}}\s*\Z", bodies[key], re.M | re.S
            )
            require(declaration, f"missing {kind} declaration in show output for {key}")
            fields = list(members(declaration[1]))
            names = [re.match(r"(?:r#)?\w+", m)[0] for m in fields]
            require(len(names) == len(set(names)), key)
        table[key] = [family(file, name), sig, fields]
    # The compiler lists derived impls separately. One belongs to a private type.
    files = Path("html_dsl_http") if package.endswith("_http") else Path(".")
    for p in files.glob("*.blood"):
        if not p.is_file():
            continue
        for symbol in re.findall(
            r"^pub (?:struct|fn|enum|const) ([\w.]+)", p.read_text(), re.M
        ):
            require(package + "." + symbol in table, f"compiler omitted {symbol}")
    require(sum(len(r[2]) for r in table.values()) > 0, "empty compiler inventory")
    return table


def describe(name, sig, tags):
    if name in NOTES:
        return NOTES[name]
    if sig.startswith("impl"):
        return "Compare two values for equality."
    if sig.startswith("pub enum"):
        return "Choose one of the alternatives below."
    if sig.startswith("pub struct"):
        return "Supply the fields below. Defaults are shown when available."
    short = name.split(".")[-1]
    if short in tags and name.startswith("Builder."):
        return f"Render \x60<{tags[short]}>\x60."
    if name.startswith("Attrs."):
        return "Set \x60" + short.replace("_", "-") + "\x60 on the returned options."
    if name.startswith("SvgBuilder."):
        return "Write SVG " + short.replace("_", " ") + " content."
    return name.replace("_", " ").replace(".", " ") + "."


def pages(table):
    tags = {
        call: item["tag"]
        for item in json.loads((ROOT / "tools/elements.json").read_text())
        for call in item.get("calls", [])
    }
    require(
        all(
            "html_dsl.Builder." + call in table or "html_dsl." + call in table
            for call in tags
        ),
        "element catalog drift",
    )
    intro = [
        "# Public API",
        "",
        "Choose a family below. Search a page for a qualified name. Each family links to a tested client and guide.",
        "",
        "Core calls require no grants. A plain argument borrows by default, \x60mut\x60 borrows for writing, and \x60move\x60 transfers ownership. A missing return arrow means no value. A field without a default is required. Private storage is omitted.",
        "",
        "The compiler also reports derived equality for the private Content type. That implementation is excluded because callers cannot name its owner.",
        "",
    ]
    for key, (topic, sig, fields) in table.items():
        require(
            topic in FAMILIES and sig and "..." not in sig,
            f"unknown reference entry {key}",
        )
    for topic, (title, guide, client, behavior) in FAMILIES.items():
        subset = {
            k: v
            for k, v in sorted(table.items())
            if v[0] == topic and k != "html_dsl.Eq_for_Content"
        }
        require(subset, topic)
        intro.append(
            f"- [{title}]({topic}.md) · {len(subset)} declaration"
            + ("s" if len(subset) != 1 else "")
        )
        lines = [
            "# " + title,
            "",
            behavior,
            "",
            f"[Guide](../{guide}.md) · [Tested client](../../{client}.blood.example) · [Index](README.md)",
            "",
        ]
        for key, (_, sig, fields) in subset.items():
            name = key.split(".", 1)[1]
            note = describe(name, sig, tags)
            if sig.startswith("pub struct") and not fields:
                note = "Opaque value. Use the public operations for this type."
            lines.extend(["## " + key, "", note, "", f"\x60{sig}\x60", ""])
            if fields:
                lines.extend("- \x60" + m + "\x60" for m in fields)
                lines.append("")
        yield topic + ".md", "\n".join(lines)
    yield "README.md", "\n".join(intro) + "\n"


def compare(path, content):
    actual = path.read_text() if path.exists() else ""
    if actual != content:
        a, b = actual.splitlines(), content.splitlines()
        n = next(
            (i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b))
        )
        heading = next(
            (s for s in reversed(b[: n + 1]) if s.startswith("## ")), path.name
        )
        raise ValueError(f"{path}:{n + 1}: stale {heading}")


def main():
    if sys.argv[1:] == ["--inspect-http"]:
        from stable import approved
        live = inspect("html_dsl_http")
        expected = {k: v for k, v in approved().items() if k.startswith("html_dsl_http.")}
        require(live == expected, "unapproved live HTTP API drift")
        print(json.dumps(live, indent=2, sort_keys=True))
        return
    table = inspect("html_dsl")
    table.update(json.loads(ADAPTER.read_text()))
    from stable import compare as check_stable
    check_stable(table)
    refresh = sys.argv[1:] == ["--generate"]
    if refresh:
        OUT.mkdir(exist_ok=True)
    for name, content in pages(table):
        path = OUT / name
        if refresh:
            path.write_text(content)
        else:
            compare(path, content)
    print(
        "API declarations",
        len(table),
        "members",
        sum(len(v[2]) for v in table.values()),
    )


if __name__ == "__main__":
    main()
