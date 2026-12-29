"""Tailwind v4 utilities, conflict slots and modifiers shared by both generators."""

from dataclasses import dataclass
from itertools import product
from pathlib import Path
import re


def theme_defaults():
    source = Path(__file__).with_name("tailwind-theme.tsv")
    pairs = [line.split("\t", 1) for line in source.read_text().splitlines() if not line.startswith("#")]
    if len(dict(pairs)) != len(pairs):
        raise ValueError("Duplicate theme token")
    return dict(pairs)


THEME = theme_defaults()


@dataclass(frozen=True)
class Token:
    name: str
    suffix: str
    css: str


@dataclass(frozen=True)
class Utility:
    family: str
    method: str
    slot: str
    class_name: str
    declarations: str
    params: tuple[str, ...] = ()
    validator: str = ""
    selector: str = "&"


@dataclass(frozen=True)
class Slot:
    rank: int
    depth: int
    subsumes: tuple[str, ...]


@dataclass(frozen=True)
class Modifier:
    name: str
    prefix: str
    kind: str
    query: str = ""
    selector: str = "&"
    rank: int = 0


def pascal(word):
    return "".join(part[:1].upper() + part[1:] for part in word.replace("_", "-").split("-"))


def size_name(value):
    match = re.fullmatch(r"([2-9])(xl|xs)", value)
    if match:
        return pascal(match[2]) + match[1]
    return pascal(value)


def keywords(*values):
    return tuple(Token(pascal(v), v, v) for v in values)


def numbers(variants, prefix, unit=""):
    return tuple(Token(prefix + str(n), str(n), f"{n}{unit}") for n in variants)


def themed(prefix, *suffixes):
    return tuple(Token(size_name(suffix), suffix, f"var(--{prefix}-{suffix})") for suffix in suffixes)


COLORS = tuple(dict.fromkeys(
    name.removeprefix("color-").rsplit("-", 1)[0] for name in THEME if name.startswith("color-")
))
SHADES = (50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950)
SPACING = ("0", "0.5", "1", "1.5", "2", "2.5", "3", "3.5", *map(str, range(4, 97)))

TOKENS = {
    "Space": (Token("Px", "px", "1px"), *(
        Token("S" + n.replace(".", "_"), n, f"calc(var(--spacing) * {n})") for n in SPACING
    )),
    "Fraction": tuple(Token(f"_{a}_{b}", f"{a}/{b}", f"calc({a} / {b} * 100%)")
                      for b in (2, 3, 4, 5, 6, 12) for a in range(1, b)),
    "Color": keywords(*COLORS),
    "Shade": numbers(SHADES, "_"),
    "Opacity": numbers(range(101), "_", "%"),
    "Radius": (*keywords("none"), *themed("radius", "xs", "sm", "md", "lg", "xl", "2xl", "3xl", "4xl"),
               Token("Full", "full", "calc(infinity * 1px)")),
    "Shadow": (Token("None", "none", "0 0 #0000"), *themed("shadow", "2xs", "xs", "sm", "md", "lg", "xl", "2xl")),
    "FontFamily": themed("font", "sans", "serif", "mono"),
    "FontWeight": themed("font-weight", "thin", "extralight", "light", "normal", "medium",
                         "semibold", "bold", "extrabold", "black"),
    "TextSize": themed("text", "xs", "sm", "base", "lg", "xl", "2xl", "3xl", "4xl", "5xl", "6xl", "7xl", "8xl", "9xl"),
    "Leading": themed("leading", "tight", "snug", "normal", "relaxed", "loose"),
    "Tracking": themed("tracking", "tighter", "tight", "normal", "wide", "wider", "widest"),
    "ContainerSize": themed("container", "3xs", "2xs", "xs", "sm", "md", "lg", "xl", "2xl", "3xl", "4xl", "5xl", "6xl", "7xl"),
    "GridCount": numbers(range(1, 13), "_"),
    "GridLine": numbers(range(1, 14), "_"),
    "Index": numbers(range(0, 101), "_"),
    "BorderWidth": numbers((0, 1, 2, 3, 4, 6, 8), "_", "px"),
    "StrokeWidth": numbers((0, 1, 2, 3, 4), "_"),
    "Millis": numbers((0, 50, 75, 100, 150, 200, 300, 500, 700, 1000), "_", "ms"),
    "Degree": numbers((0, 1, 2, 3, 6, 12, 15, 30, 45, 60, 90, 180), "_", "deg"),
    "Scale": numbers((0, 50, 75, 90, 95, 100, 105, 110, 125, 150, 200), "_", "%"),
    "Ease": (Token("Linear", "linear", "linear"), *themed("ease", "in", "out", "in-out")),
    "Position": tuple(Token(pascal(v), v, v.replace("-", " ")) for v in
                      ("center", "top", "bottom", "left", "right", "top-left", "top-right", "bottom-left", "bottom-right")),
}

UTILITIES: list[Utility] = []
SLOTS: dict[str, Slot] = {}


def slot(name, depth=0, subsumes=()):
    if name in SLOTS:
        raise ValueError(f"Duplicate slot {name}")
    SLOTS[name] = Slot(len(SLOTS), depth, tuple(subsumes))


def add(family, method, name, class_name, declarations, *params, validator="", selector="&"):
    if name not in SLOTS:
        slot(name)
    UTILITIES.append(Utility(family, method, name, class_name, declarations, params, validator, selector))


def decl(prop, value):
    return f"{prop}: {value};"


def choices(family, prop, values, *, name=None, prefix=None):
    """Fixed keyword utilities. Entries can override class, method, or declaration."""
    name = name or pascal(prop)
    prefix = prop if prefix is None else prefix
    for entry in values:
        suffix, value, method = entry if isinstance(entry, tuple) else (entry, entry, "")
        class_name = f"{prefix}-{suffix}" if prefix else suffix
        add(family, method or class_name.replace("-", "_"), name, class_name, decl(prop, value))


def parameter(family, method, name, prefix, props, token, *, value="{0}", extra=""):
    declarations = " ".join(decl(prop, value) for prop in props.split())
    add(family, method, name, prefix + "-{0}", declarations + extra, token)


def axes(family, prefix, prop, name, *, kind="Space", color=False, blank=False):
    """All/axis/edge utilities share directional conflict metadata."""
    sides = {"x": ("inline", ("l", "r", "s", "e")),
             "y": ("block", ("t", "b", "bs", "be")),
             "t": ("top", ()), "b": ("bottom", ()), "l": ("left", ()), "r": ("right", ()),
             "s": ("inline-start", ()), "e": ("inline-end", ()),
             "bs": ("block-start", ()), "be": ("block-end", ())}
    direction = {"x": "X", "y": "Y", "t": "Top", "r": "Right", "b": "Bottom", "l": "Left",
                 "s": "Start", "e": "End", "bs": "BlockStart", "be": "BlockEnd"}
    slot(name, subsumes=[name + key for key in direction.values()])
    for axis, (_, covers) in sides.items():
        slot(name + direction[axis], 1 if covers else 2, [name + direction[key] for key in covers])
    for key in ("", *sides):
        direction_prop = ("-" + sides[key][0]) if key else ""
        if name == "Inset" and key in ("t", "b", "l", "r"):
            method, property_name = sides[key][0], sides[key][0]
        elif name == "Inset" and key in ("s", "e", "bs", "be"):
            method, property_name = {"s": "start", "e": "end", "bs": "inset_bs", "be": "inset_be"}[key], prop + direction_prop
        elif prop.startswith("border-"):
            method = f"border-{key}" if key else "border"
            group = prop.removeprefix("border-")
            property_name = f"border{direction_prop}-{group}"
        else:
            method = prefix + key if prefix in ("p", "m") else (f"{prefix}-{key}" if key else prefix)
            property_name = prop + direction_prop
        class_prefix = method.replace("_", "-")
        method = method.replace("-", "_")
        current_slot = name + direction.get(key, "")
        if color:
            add(family, method + "_color", current_slot, class_prefix + "-{0}", decl(property_name, "var(--color-{0})"), "Paint")
            add(family, method + "_alpha", current_slot, class_prefix + "-{0}/{1}",
                decl(property_name, "color-mix(in oklab, var(--color-{0}) {1}, transparent)"), "Paint", "Opacity")
            continue
        style = " border-style: var(--tw-border-style, solid);" if blank else ""
        parameter(family, method, current_slot, class_prefix, property_name, kind, extra=style)
        if blank:
            add(family, method + "_default", current_slot, class_prefix, decl(property_name, "1px") + style)
        if family in ("spacing", "positioning"):
            add(family, method + "_arb", current_slot, class_prefix + "-[{0}]", decl(property_name, "{0}"),
                "str", validator="length")
        if family == "spacing" and prefix == "p":
            add(family, method + "_token", current_slot, class_prefix + "-{0}", decl(property_name, "var(--spacing-{0})"),
                "str", validator="token")
        if name in ("Margin", "Inset"):
            add(family, method + "_auto", current_slot, class_prefix + "-auto", decl(property_name, "auto"))
            add(family, "neg_" + method, current_slot, "-" + class_prefix + "-{0}",
                decl(property_name, "calc({0} * -1)"), "Space")


layout = "layout"
choices(layout, "display", ("block", "inline-block", "inline", "flex", "inline-flex", "grid", "inline-grid",
                           "flow-root", "contents", "table", "table-row", "table-cell", "list-item",
                           ("hidden", "none", "")), prefix="")
choices(layout, "box-sizing", ("border-box", "content-box"), prefix="box")
choices(layout, "visibility", ("visible", ("invisible", "hidden", ""), "collapse"), prefix="")
choices(layout, "isolation", ("isolate", ("isolation-auto", "auto", "")), prefix="")
choices(layout, "float", ("start", "end", "right", "left", "none"))
choices(layout, "clear", ("start", "end", "right", "left", "both", "none"))
choices(layout, "object-fit", ("contain", "cover", "fill", "none", "scale-down"), prefix="object")
parameter(layout, "object_position", "ObjectPosition", "object", "object-position", "Position")
choices(layout, "aspect-ratio", ("auto", ("square", "1 / 1", ""), ("video", "var(--aspect-video)", "")), prefix="aspect")
add(layout, "container", "ContainerType", "@container", "container-type: inline-size;")
add(layout, "container_size", "ContainerType", "@container-size", "container-type: size;")
add(layout, "group", "GroupMarker", "group", "")
add(layout, "peer", "PeerMarker", "peer", "")
add(layout, "dark_marker", "DarkMarker", "dark", "")
for suffix, name, prop in (("", "Overflow", "overflow"), ("-x", "OverflowX", "overflow-x"), ("-y", "OverflowY", "overflow-y")):
    if not suffix:
        slot(name, subsumes=("OverflowX", "OverflowY"))
    else:
        slot(name, 1)
    choices(layout, prop, ("auto", "hidden", "clip", "visible", "scroll"), name=name, prefix="overflow" + suffix)
for keyword in ("before", "after", "inside"):
    options = ("auto", "avoid", "avoid-page", "avoid-column") if keyword == "inside" else (
        "auto", "avoid", "all", "avoid-page", "page", "left", "right", "column"
    )
    choices(layout, f"break-{keyword}", options)
choices(layout, "box-decoration-break", ("slice", "clone"), prefix="box-decoration")
for prop in ("overscroll-behavior", "overscroll-behavior-x", "overscroll-behavior-y"):
    choices(layout, prop, ("auto", "contain", "none"), prefix=prop.replace("-behavior", ""))
parameter(layout, "columns", "Columns", "columns", "columns", "GridCount")
parameter(layout, "columns_size", "Columns", "columns", "columns", "ContainerSize")


flex_grid = "flex/grid"
choices(flex_grid, "flex-direction", ("row", ("col", "column", ""), "row-reverse", ("col-reverse", "column-reverse", "")), prefix="flex")
choices(flex_grid, "flex-wrap", ("wrap", "wrap-reverse", "nowrap"), prefix="flex")
slot("Flex", subsumes=("Grow", "Shrink", "Basis"))
for name in ("Grow", "Shrink", "Basis"):
    slot(name, 1)
choices(flex_grid, "flex", (("1", "1", "flex_one"), "auto", "initial", "none"))
parameter(flex_grid, "flex_fraction", "Flex", "flex", "flex", "Fraction")
choices(flex_grid, "flex-grow", (("grow", "1", ""), ("grow-0", "0", "")), name="Grow", prefix="")
choices(flex_grid, "flex-shrink", (("shrink", "1", ""), ("shrink-0", "0", "")), name="Shrink", prefix="")
parameter(flex_grid, "basis", "Basis", "basis", "flex-basis", "Space")
parameter(flex_grid, "basis_fraction", "Basis", "basis", "flex-basis", "Fraction")
choices(flex_grid, "flex-basis", ("auto", ("full", "100%", "")), name="Basis", prefix="basis")
parameter(flex_grid, "order", "Order", "order", "order", "Index")
choices(flex_grid, "order", (("first", "-9999", ""), ("last", "9999", ""), ("none", "0", "")))
for direction in ("col", "row"):
    plural = "columns" if direction == "col" else "rows"
    name = "Grid" + pascal(direction)
    prop = "grid-template-" + plural
    prefix = "grid-" + direction + "s"
    parameter(flex_grid, prefix.replace("-", "_"), "Template" + name, prefix, prop, "GridCount",
              value="repeat({0}, minmax(0, 1fr))")
    choices(flex_grid, prop, ("none", "subgrid"), name="Template" + name, prefix=prefix)
    add(flex_grid, prefix.replace("-", "_") + "_arb", "Template" + name,
        prefix + "-[{0}]", decl(prop, "{0}"), "str", validator="grid")
    slot(name, subsumes=(name + "Start", name + "End"))
    slot(name + "Start", 1)
    slot(name + "End", 1)
    prop = "grid-column" if direction == "col" else "grid-row"
    parameter(flex_grid, direction + "_span", name, direction + "-span", prop, "GridCount",
              value="span {0} / span {0}")
    choices(flex_grid, prop, (("span-full", "1 / -1", ""), "auto"), name=name, prefix=direction)
    for edge in ("start", "end"):
        parameter(flex_grid, f"{direction}_{edge}", name + pascal(edge), direction + "-" + edge,
                  prop + "-" + edge, "GridLine")
    choices(flex_grid, "grid-auto-" + plural, ("auto", ("min", "min-content", ""),
            ("max", "max-content", ""), ("fr", "minmax(0, 1fr)", "")), prefix="auto-" + direction + "s")
choices(flex_grid, "grid-auto-flow", ("row", ("col", "column", ""), "dense",
                                      ("row-dense", "row dense", ""), ("col-dense", "column dense", "")),
        prefix="grid-flow")
slot("Gap", subsumes=("GapX", "GapY"))
slot("GapX", 1)
slot("GapY", 1)
parameter(flex_grid, "gap", "Gap", "gap", "gap", "Space")
parameter(flex_grid, "gap_x", "GapX", "gap-x", "column-gap", "Space")
parameter(flex_grid, "gap_y", "GapY", "gap-y", "row-gap", "Space")
start_end = (("start", "flex-start", ""), ("end", "flex-end", ""))
distributed = (("between", "space-between", ""), ("around", "space-around", ""), ("evenly", "space-evenly", ""))
for css, prefix, vals in (
    ("justify-content", "justify", ("normal", *start_end, "center", *distributed, "stretch")),
    ("justify-items", "justify-items", ("start", "end", "center", "stretch", "normal")),
    ("justify-self", "justify-self", ("auto", "start", "end", "center", "stretch")),
    ("align-content", "content", ("normal", *start_end, "center", *distributed, "baseline", "stretch")),
    ("align-items", "items", (*start_end, "center", "baseline", "stretch")),
    ("align-self", "self", ("auto", *start_end, "center", "stretch", "baseline")),
):
    choices(flex_grid, css, vals, prefix=prefix)
for group, values in (("content", ("center", "start", "end", *distributed, "baseline", "stretch")),
                      ("items", ("start", "end", "center", "baseline", "stretch")),
                      ("self", ("auto", "start", "end", "center", "stretch"))):
    prop = "place-" + group
    longhands = (pascal("align-" + group), pascal("justify-" + group))
    # Place shorthands sort before either longhand.
    slot(pascal(prop), subsumes=longhands)
    for child in longhands:
        previous = SLOTS[child]
        SLOTS[child] = Slot(previous.rank, 1, previous.subsumes)
    choices(flex_grid, prop, values)


axes("spacing", "p", "padding", "Padding")
axes("spacing", "m", "margin", "Margin")
for axis, logical in (("x", "inline"), ("y", "block")):
    add("spacing", f"space_{axis}", f"Space{axis.upper()}", f"space-{axis}-{{0}}",
        decl("margin-" + logical + "-end", "{0}"), "Space", selector=":where(& > :not(:last-child))")
axes("positioning", "inset", "inset", "Inset")
choices("positioning", "position", (("static", "static", "static_pos"), "fixed", "absolute", "relative", "sticky"), prefix="")
parameter("positioning", "z", "ZIndex", "z", "z-index", "Index")
add("positioning", "z_auto", "ZIndex", "z-auto", "z-index: auto;")
add("positioning", "neg_z", "ZIndex", "-z-{0}", "z-index: -{0};", "Index")


sizing = "sizing"
slot("Size", subsumes=("Width", "Height"))
slot("Width", 1)
slot("Height", 1)
for method, name, props in (("size", "Size", "width height"), ("w", "Width", "width"), ("h", "Height", "height"),
                            ("min-w", "MinWidth", "min-width"), ("min-h", "MinHeight", "min-height"),
                            ("max-w", "MaxWidth", "max-width"), ("max-h", "MaxHeight", "max-height")):
    parameter(sizing, method.replace("-", "_"), name, method, props, "Space")
    parameter(sizing, method.replace("-", "_") + "_fraction", name, method, props, "Fraction")
    add(sizing, method.replace("-", "_") + "_arb", name, method + "-[{0}]",
        " ".join(decl(prop, "{0}") for prop in props.split()), "str", validator="length")
    keywords_for_size = {"full": "100%", "min": "min-content", "max": "max-content", "fit": "fit-content"}
    if not method.startswith("max-"):
        keywords_for_size["auto"] = "auto"
    else:
        keywords_for_size["none"] = "none"
    if method != "size":
        unit = "w" if "width" in props else "h"
        keywords_for_size.update(screen=f"100v{unit}", **{f"{v}{unit}": f"100{v}{unit}" for v in ("dv", "sv", "lv")})
    for suffix, value in keywords_for_size.items():
        add(sizing, (method + "_" + suffix).replace("-", "_"), name, method + "-" + suffix,
            " ".join(decl(prop, value) for prop in props.split()))
parameter(sizing, "max_w_size", "MaxWidth", "max-w", "max-width", "ContainerSize")


typography = "typography"
# text-size declares a fallback line height; leading always supplies --tw-leading.
slot("TextSize")
slot("Leading", 1)
parameter(typography, "text_size", "TextSize", "text", "font-size", "TextSize",
          extra=" line-height: var(--tw-leading, var(--text-{class0}--line-height));")
parameter(typography, "font", "Weight", "font", "font-weight", "FontWeight")
parameter(typography, "font_family", "FontFamily", "font", "font-family", "FontFamily")
add(typography, "font_token", "FontFamily", "font-{0}", "font-family: var(--font-{0});", "str", validator="token")
parameter(typography, "leading", "Leading", "leading", "--tw-leading line-height", "Leading")
parameter(typography, "leading_space", "Leading", "leading", "--tw-leading line-height", "Space")
parameter(typography, "tracking", "Tracking", "tracking", "letter-spacing", "Tracking")
choices(typography, "text-align", ("left", "center", "right", "justify", "start", "end"), prefix="text")
choices(typography, "text-transform", ("uppercase", "lowercase", "capitalize", ("normal-case", "none", "")), prefix="")
choices(typography, "font-style", ("italic", ("not-italic", "normal", "")), prefix="")
choices(typography, "text-decoration-line", ("underline", "overline", "line-through", ("no-underline", "none", "")), prefix="")
choices(typography, "text-decoration-style", ("solid", "double", "dotted", "dashed", "wavy"), prefix="decoration")
parameter(typography, "decoration_width", "DecorationWidth", "decoration", "text-decoration-thickness", "BorderWidth")
choices(typography, "white-space", ("normal", "nowrap", "pre", "pre-line", "pre-wrap", "break-spaces"), prefix="whitespace")
choices(typography, "text-wrap", ("wrap", "nowrap", "balance", "pretty"), prefix="text")
choices(typography, "word-break", ("normal", ("all", "break-all", ""), ("keep", "keep-all", "")), prefix="break")
choices(typography, "overflow-wrap", ("normal", ("break-word", "break-word", ""), "anywhere"), prefix="wrap")
add(typography, "truncate", "TextOverflow", "truncate", "overflow: hidden; text-overflow: ellipsis; white-space: nowrap;")
choices(typography, "text-overflow", ("ellipsis", "clip"), prefix="text")
choices(typography, "vertical-align", ("baseline", "top", "middle", "bottom", "text-top", "text-bottom", "sub", "super"), prefix="align")
choices(typography, "list-style-position", ("inside", "outside"), prefix="list")
choices(typography, "list-style-type", ("none", "disc", "decimal"), prefix="list")
parameter(typography, "indent", "TextIndent", "indent", "text-indent", "Space")


def paint(family, method, name, prefix, prop):
    color = f"var(--color-{{0}})"
    add(family, method, name, f"{prefix}-{{0}}", decl(prop, color), "Paint")
    add(family, method.removesuffix("_color") + "_alpha", name, f"{prefix}-{{0}}/{{1}}",
        decl(prop, f"color-mix(in oklab, {color} {{1}}, transparent)"), "Paint", "Opacity")
    for suffix, value in (("transparent", "transparent"), ("current", "currentColor"), ("inherit", "inherit")):
        add(family, f"{method.removesuffix('_color')}_{suffix}", name, f"{prefix}-{suffix}", decl(prop, value))
    for label, validator in (("hex", "hex"), ("arb", "color"), ("token", "token")):
        tag, value = ("{0}", color) if validator == "token" else ("[{0}]", "{0}")
        add(family, f"{method.removesuffix('_color')}_{label}", name, f"{prefix}-{tag}",
            decl(prop, value), "str", validator=validator)


colors = "colors"
paint(colors, "bg", "BackgroundColor", "bg", "background-color")
paint(colors, "text_color", "TextColor", "text", "color")
paint(colors, "decoration_color", "DecorationColor", "decoration", "text-decoration-color")
paint(colors, "outline_color", "OutlineColor", "outline", "outline-color")
paint(colors, "accent_color", "AccentColor", "accent", "accent-color")
paint(colors, "caret_color", "CaretColor", "caret", "caret-color")
parameter(colors, "opacity", "Opacity", "opacity", "opacity", "Opacity")
choices(colors, "background-attachment", ("fixed", "local", "scroll"), prefix="bg")
choices(colors, "background-size", ("auto", "cover", "contain"), prefix="bg")
choices(colors, "background-repeat", (("no-repeat", "no-repeat", ""), "repeat", "repeat-x", "repeat-y",
                                      ("repeat-round", "round", ""), ("repeat-space", "space", "")), prefix="bg")
parameter(colors, "bg_position", "BackgroundPosition", "bg", "background-position", "Position")


borders = "borders"
axes(borders, "border", "border-width", "BorderWidth", kind="BorderWidth", blank=True)
axes(borders, "border", "border-color", "BorderColor", color=True)
for suffix, value in (("solid", "solid"), ("dashed", "dashed"), ("dotted", "dotted"), ("double", "double"),
                      ("hidden", "hidden"), ("none", "none")):
    add(borders, f"border_{suffix}", "BorderStyle", f"border-{suffix}",
        decl("--tw-border-style", value) + " " + decl("border-style", value))
parameter(borders, "outline", "OutlineWidth", "outline", "outline-width", "BorderWidth",
          extra=" outline-style: var(--tw-outline-style, solid);")
parameter(borders, "outline_offset", "OutlineOffset", "outline-offset", "outline-offset", "BorderWidth")
for value in ("none", "solid", "dashed", "dotted", "double"):
    add(borders, f"outline_{value}", "OutlineStyle", f"outline-{value}",
        decl("--tw-outline-style", value) + " " + decl("outline-style", value))
radii = {
    "t": ("tl", "tr"), "r": ("tr", "br"), "b": ("bl", "br"), "l": ("tl", "bl"),
    "s": ("ss", "es"), "e": ("se", "ee"),
    "tl": (), "tr": (), "br": (), "bl": (), "ss": (), "se": (), "es": (), "ee": (),
}
radius_props = dict(tl="top-left", tr="top-right", br="bottom-right", bl="bottom-left",
                    ss="start-start", se="start-end", es="end-start", ee="end-end")
slot("Radius", subsumes=[f"Radius{k.upper()}" for k in radii])
parameter(borders, "rounded", "Radius", "rounded", "border-radius", "Radius")
add(borders, "rounded_token", "Radius", "rounded-{0}", "border-radius: var(--radius-{0});", "str", validator="token")
for edge, corners in radii.items():
    name = f"Radius{edge.upper()}"
    slot(name, 1 if corners else 2, [f"Radius{k.upper()}" for k in corners])
    props = " ".join(f"border-{radius_props[corner]}-radius" for corner in (corners or (edge,)))
    parameter(borders, f"rounded_{edge}", name, f"rounded-{edge}", props, "Radius")


effects = "shadows/rings"
shadow_composition = ("box-shadow: var(--tw-ring-offset-shadow, 0 0 #0000), "
                      "var(--tw-ring-shadow, 0 0 #0000), var(--tw-shadow, 0 0 #0000);")
parameter(effects, "shadow", "Shadow", "shadow", "--tw-shadow", "Shadow", extra=" " + shadow_composition)
add(effects, "shadow_token", "Shadow", "shadow-{0}", "--tw-shadow: var(--shadow-{0}); " + shadow_composition,
    "str", validator="token")
ring = ("--tw-ring-shadow: 0 0 0 calc({0} + var(--tw-ring-offset-width, 0px)) "
        "var(--tw-ring-color, currentColor); " + shadow_composition)
offset_ring = ("--tw-ring-offset-shadow: 0 0 0 var(--tw-ring-offset-width, 0px) "
               "var(--tw-ring-offset-color, #fff); " + shadow_composition)
add(effects, "ring", "RingWidth", "ring-{0}", ring, "BorderWidth")
add(effects, "ring_default", "RingWidth", "ring", ring.format("1px"))
paint(effects, "ring_color", "RingColor", "ring", "--tw-ring-color")
add(effects, "ring_offset", "RingOffsetWidth", "ring-offset-{0}",
    "--tw-ring-offset-width: {0}; " + offset_ring, "BorderWidth")
paint(effects, "ring_offset_color", "RingOffsetColor", "ring-offset", "--tw-ring-offset-color")


motion = "transitions/transforms"
transition_props = {
    "transition": "color, background-color, border-color, outline-color, text-decoration-color, fill, stroke, opacity, "
                  "box-shadow, transform, translate, scale, rotate, filter, backdrop-filter, display, content-visibility",
    "transition_colors": "color, background-color, border-color, outline-color, text-decoration-color, fill, stroke",
    "transition_opacity": "opacity",
    "transition_shadow": "box-shadow",
    "transition_transform": "transform, translate, scale, rotate",
    "transition_all": "all",
    "transition_none": "none",
}
for method, props in transition_props.items():
    timing = " transition-duration: var(--tw-duration, 150ms); transition-timing-function: var(--tw-ease, ease);"
    add(motion, method, "Transition", method.replace("_", "-"),
        decl("transition-property", props) + (timing if props != "none" else ""))
parameter(motion, "duration", "Duration", "duration", "--tw-duration transition-duration", "Millis")
parameter(motion, "delay", "Delay", "delay", "transition-delay", "Millis")
parameter(motion, "ease", "Ease", "ease", "--tw-ease transition-timing-function", "Ease")
parameter(motion, "rotate", "Rotate", "rotate", "rotate", "Degree")
add(motion, "neg_rotate", "Rotate", "-rotate-{0}", "rotate: -{0};", "Degree")
parameter(motion, "origin", "TransformOrigin", "origin", "transform-origin", "Position")
for method, prop, kind, default in (("translate", "translate", "Space", "0"),
                                     ("scale", "scale", "Scale", "100%")):
    name = pascal(method)
    slot(name, subsumes=(name + "X", name + "Y"))
    slot(name + "X", 1)
    slot(name + "Y", 1)
    var_x, var_y = f"--tw-{method}-x", f"--tw-{method}-y"
    composition = f"{prop}: var({var_x}, {default}) var({var_y}, {default});"
    for axis, keys, current_name in (("", ("x", "y"), name), ("-x", ("x",), name + "X"), ("-y", ("y",), name + "Y")):
        vars_css = " ".join(decl(f"--tw-{method}-{k}", "{0}") for k in keys)
        add(motion, (method + axis).replace("-", "_"), current_name, method + axis + "-{0}",
            f"{vars_css} {composition}", kind)
        if method == "translate":
            add(motion, "neg_" + (method + axis).replace("-", "_"), current_name, "-" + method + axis + "-{0}",
                f'{vars_css.replace("{0}", "calc({0} * -1)")} {composition}', kind)
            add(motion, (method + axis).replace("-", "_") + "_fraction", current_name, method + axis + "-{0}",
                f"{vars_css} {composition}", "Fraction")
    add(motion, method + "_none", name, method + "-none",
        f"{var_x}: {default}; {var_y}: {default}; {prop}: none;")
# Independent skew axes compose into one transform function sequence.
for axis in ("x", "y"):
    add(motion, f"skew_{axis}", "Skew" + axis.upper(), f"skew-{axis}-{{0}}",
        f"--tw-skew-{axis}: {{0}}; transform: skew(var(--tw-skew-x, 0deg), var(--tw-skew-y, 0deg));", "Degree")
choices(motion, "transform", ("none",), prefix="transform")


interactivity = "interactivity"
choices(interactivity, "cursor", ("auto", "default", "pointer", "wait", "text", "move", "help", "not-allowed",
                                  "none", "grab", "grabbing", "zoom-in", "zoom-out", "crosshair", "progress",
                                  "copy", "alias", "context-menu", "no-drop", "cell", "col-resize", "row-resize"))
choices(interactivity, "user-select", ("none", "text", "all", "auto"), prefix="select")
choices(interactivity, "pointer-events", ("none", "auto"))
choices(interactivity, "appearance", ("none", "auto"))
choices(interactivity, "resize", (("resize", "both", ""), ("resize-none", "none", ""),
                                  ("resize-x", "horizontal", ""), ("resize-y", "vertical", "")), prefix="")
choices(interactivity, "scroll-behavior", ("auto", "smooth"), prefix="scroll")
choices(interactivity, "touch-action", ("auto", "none", "manipulation", "pan-x", "pan-left", "pan-right",
                                         "pan-y", "pan-up", "pan-down", "pinch-zoom"), prefix="touch")
add(interactivity, "sr_only", "ScreenReader", "sr-only",
    "position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px; "
    "overflow: hidden; clip: rect(0, 0, 0, 0); white-space: nowrap; border-width: 0;")
add(interactivity, "not_sr_only", "ScreenReader", "not-sr-only",
    "position: static; width: auto; height: auto; padding: 0; margin: 0; "
    "overflow: visible; clip: auto; white-space: normal;")


paint("SVG", "fill", "Fill", "fill", "fill")
paint("SVG", "stroke", "StrokeColor", "stroke", "stroke")
choices("SVG", "fill", ("none",))
choices("SVG", "stroke", ("none",), name="StrokeColor")
parameter("SVG", "stroke_width", "StrokeWidth", "stroke", "stroke-width", "StrokeWidth")


def modifiers():
    result = []
    sizes = ("sm", "md", "lg", "xl", "2xl")
    for rank, size in enumerate(sizes, start=1):
        for kind, token, prefix in (("media", "breakpoint", ""), ("container", "container", "@")):
            name = size_name(size) if kind == "media" else "Container" + size_name(size)
            result.append(Modifier(name, prefix + size, kind, f"(width >= {THEME[token + '-' + size]})", rank=rank))

    states = {
        "first": ":first-child", "last": ":last-child", "only": ":only-child",
        "odd": ":nth-child(odd)", "even": ":nth-child(even)", "empty": ":empty",
        "checked": ":checked", "indeterminate": ":indeterminate", "default": ":default",
        "required": ":required", "valid": ":valid", "invalid": ":invalid",
        "enabled": ":enabled", "disabled": ":disabled", "visited": ":visited",
        "target": ":target", "open": ":is([open], :popover-open, :open)",
        "in-range": ":in-range", "out-of-range": ":out-of-range", "placeholder-shown": ":placeholder-shown",
        "read-only": ":read-only", "autofill": ":autofill", "focus-within": ":focus-within",
        "hover": ":hover", "focus": ":focus", "focus-visible": ":focus-visible", "active": ":active",
    }
    for rank, (name, state) in enumerate(states.items(), start=1):
        query = "(hover: hover)" if name == "hover" else ""
        result.extend((
            Modifier(pascal(name), name, "selector", query, "&" + state, rank),
            Modifier("Group" + pascal(name), "group-" + name, "selector", query,
                     f"&:is(:where(.group){state} *)", rank),
            Modifier("Peer" + pascal(name), "peer-" + name, "selector", query,
                     f"&:is(:where(.peer){state} ~ *)", rank),
        ))
    for rank, name in enumerate(("before", "after", "placeholder", "selection", "marker", "first-letter", "first-line",
                                 "backdrop", "file"), start=len(states) + 1):
        result.append(Modifier(pascal(name), name, "selector", selector="&::" + (
            "file-selector-button" if name == "file" else name), rank=rank))
    for name in ("busy", "checked", "disabled", "expanded", "hidden", "pressed", "readonly", "required", "selected"):
        result.append(Modifier("Aria" + pascal(name), f"aria-{name}", "selector",
                               selector=f'&[aria-{name}="true"]', rank=len(states) + 12))
    result.append(Modifier("Data", "data-", "data", rank=len(states) + 13))
    result.append(Modifier("Dark", "dark", "dark", "(prefers-color-scheme: dark)", "&:where(.dark, .dark *)"))
    for name, query in (("motion-safe", "(prefers-reduced-motion: no-preference)"),
                        ("motion-reduce", "(prefers-reduced-motion: reduce)"),
                        ("portrait", "(orientation: portrait)"), ("landscape", "(orientation: landscape)"),
                        ("print", "print")):
        result.append(Modifier(pascal(name), name, "media", query))
    return tuple(result)


MODIFIERS = modifiers()
SCOPES = (
    "sm", "md", "lg", "xl", "xl2", "hover", "focus", "focus_visible", "active",
    "disabled", "dark", "first", "last", "odd", "even", "before", "after", "placeholder",
)
SCOPED_MODIFIERS = dict(zip(SCOPES, (
    "Sm", "Md", "Lg", "Xl", "Xl2", "Hover", "Focus", "FocusVisible", "Active",
    "Disabled", "Dark", "First", "Last", "Odd", "Even", "Before", "After", "Placeholder",
)))


def token_sets(kind):
    if kind == "Paint":
        return tuple(Token(color.name + shade.name, f"{color.suffix}-{shade.suffix}", f"{color.css}-{shade.css}")
                     for color, shade in product(TOKENS["Color"], TOKENS["Shade"])
                     if color.suffix not in ("black", "white")) + (
            Token("Black", "black", "black"), Token("White", "white", "white")
        )
    return TOKENS[kind]


def check_catalog():
    existing = set()
    for name, tokens in TOKENS.items():
        if not tokens or len({t.name for t in tokens}) != len(tokens) or len({t.suffix for t in tokens}) != len(tokens):
            raise ValueError(f"{name}: duplicate or empty tokens")
    for name, info in SLOTS.items():
        for covered in info.subsumes:
            if info.depth >= SLOTS[covered].depth:
                raise ValueError(f"{name}: order of subsumed slot {covered}")
    if len({s.rank for s in SLOTS.values()}) != len(SLOTS):
        raise ValueError("Duplicate slot rank")
    for u in UTILITIES:
        if u.method in existing:
            raise ValueError(f"Duplicate method {u.method}")
        existing.add(u.method)
        if bool(u.validator) != ("str" in u.params):
            raise ValueError(f"{u.method}: string parameters need validation")
        if u.declarations and not u.declarations.endswith(";"):
            raise ValueError(f"{u.method}: missing final declaration delimiter")
        u.class_name.format(*range(len(u.params)))
        u.declarations.format(*range(len(u.params)), **{f"class{i}": "x" for i in range(len(u.params))})
        static_refs = re.findall(r"var\(--([a-z0-9-]+)[,)]", u.declarations)
        for ref in static_refs:
            if not ref.startswith("tw-") and ref not in THEME:
                raise ValueError(f"{u.method}: unknown theme token {ref}")
    for color in token_sets("Paint"):
        if f"color-{color.css}" not in THEME:
            raise ValueError(f"Missing palette color {color.css}")
    if len({m.name for m in MODIFIERS}) != len(MODIFIERS) or len({m.prefix for m in MODIFIERS}) != len(MODIFIERS):
        raise ValueError("Duplicate modifier")
    if set(SCOPED_MODIFIERS.values()) - {m.name for m in MODIFIERS}:
        raise ValueError("Unknown scoped modifier")
