"""Reviewed SVG policy. Field order is wire order, ! marks required fields."""
RESTRICTED = {
    **dict.fromkeys("animate animateMotion animateTransform mpath set".split(), "Animation"),
    "script": "Executable content", "style": "Embedded CSS", "foreignObject": "Embedded HTML",
    "image": "Resource loader", "feImage": "Filter resource loader",
}
# Closed choices, including the exact spelling used in the document.
CHOICES = {
    "Units": "objectBoundingBox userSpaceOnUse", "Spread": "pad reflect repeat",
    "Rule": "nonzero evenodd", "Cap": "butt round square", "Join": "miter round bevel",
    "Vector": "none non-scaling-stroke", "Anchor": "start middle end",
    "Baseline": "auto middle central hanging alphabetic text-before-edge text-after-edge",
    "Family": "serif sans-serif monospace cursive fantasy system-ui", "Weight": "normal bold lighter bolder",
    "FontStyle": "normal italic oblique", "Visible": "visible hidden collapse", "Display": "inline none",
    "Order": "normal fill stroke markers", "Adjust": "spacing spacingAndGlyphs",
    "Colors": "auto sRGB linearRGB", "Blend": "normal multiply screen darken lighten overlay color-dodge color-burn hard-light soft-light difference exclusion hue saturation color luminosity",
    "Composite": "over in out atop xor lighter arithmetic", "Matrix": "matrix saturate hueRotate luminanceToAlpha",
    "Function": "identity table discrete linear gamma", "Channel": "R G B A",
    "Morph": "erode dilate", "Noise": "fractalNoise turbulence", "Stitch": "stitch noStitch",
    "Edge": "duplicate wrap none", "Mask": "alpha luminance",
}
PAINT = """fill:paint stroke:paint fill-opacity:ratio stroke-opacity:ratio opacity:ratio
 fill-rule:Rule clip-rule:Rule stroke-width:size stroke-linecap:Cap stroke-linejoin:Join
 stroke-miterlimit:miter stroke-dasharray:dash stroke-dashoffset:length vector-effect:Vector
 clip-path:ref mask:ref filter:ref marker-start:ref marker-mid:ref marker-end:ref
 visibility:Visible display:Display paint-order:Order color:color"""
FONT = """text-anchor:Anchor dominant-baseline:Baseline font-family:Family font-size:size
 font-weight:Weight font-style:FontStyle letter-spacing:length"""
BOX = "viewBox:box preserveAspectRatio:aspect"
AREA = "x:length y:length width:size height:size"
POSITION = "x:length y:length dx:length dy:length rotate:list"
TEXT = "textLength:size lengthAdjust:Adjust"
FIELDS = {}
CHILD = {}


def add(names, child="leaf", fields=""):
    for n in names.split():
        assert n not in FIELDS
        FIELDS[n] = fields.split()
        CHILD[n] = child


add("svg", "graphics", BOX+" "+AREA)
add("view", "leaf", BOX)
add("g defs switch", "graphics")
add("symbol", "graphics", BOX+" "+AREA+" refX:length refY:length")
add("a", "graphics", "href:href!")
add("use", "leaf", "href:href! "+AREA)
add("metadata title desc", "literal")
add("path", "leaf", "d:path! pathLength:positive")
add("rect", "leaf", "x:length y:length width:size! height:size! rx:size ry:size")
add("circle", "leaf", "cx:length cy:length r:size!")
add("ellipse", "leaf", "cx:length cy:length rx:size! ry:size!")
add("line", "leaf", "x1:length y1:length x2:length! y2:length!")
add("polyline", "leaf", "points:polyline!")
add("polygon", "leaf", "points:polygon!")
add("text tspan", "runs", POSITION+" "+TEXT)
add("textPath", "runs", "href:href! startOffset:length "+TEXT)
GRADIENT = "gradientUnits:Units gradientTransform:transform spreadMethod:Spread href:href"
add("linearGradient", "stops", "x1:length y1:length x2:length y2:length "+GRADIENT)
add("radialGradient", "stops", "cx:length cy:length r:size fx:length fy:length fr:size "+GRADIENT)
add("stop", "leaf", "offset:offset! stop-color:color stop-opacity:ratio")
add("pattern", "graphics", AREA+" "+BOX+" patternUnits:Units patternContentUnits:Units patternTransform:transform href:href")
add("clipPath", "clip", "clipPathUnits:Units")
add("mask", "graphics", AREA+" maskUnits:Units maskContentUnits:Units mask-type:Mask")
add("marker", "graphics", BOX+" markerWidth:size markerHeight:size refX:length refY:length orient:orient markerUnits:marker")
add("filter", "effects", AREA+" filterUnits:Units primitiveUnits:Units color-interpolation-filters:Colors")
add("feBlend", "leaf", "in2:input! mode:Blend")
add("feComposite", "leaf", "in2:input! operator:Composite k1:num k2:num k3:num k4:num")
add("feMerge", "merge")
add("feMergeNode", "leaf", "in:input!")
add("feColorMatrix", "leaf", "type:Matrix! values:list")
add("feComponentTransfer", "channels")
add("feFuncR feFuncG feFuncB feFuncA", "leaf",
    "type:Function! tableValues:list slope:num intercept:num amplitude:num exponent:num offset:num")
add("feGaussianBlur", "leaf", "stdDeviation:pair! edgeMode:Edge")
add("feDropShadow", "leaf", "dx:num dy:num stdDeviation:pair flood-color:color flood-opacity:ratio")
add("feOffset", "leaf", "dx:num dy:num")
add("feMorphology", "leaf", "operator:Morph radius:pair!")
add("feDisplacementMap", "leaf", "in2:input! scale:num xChannelSelector:Channel yChannelSelector:Channel")
add("feTile")
add("feFlood", "leaf", "flood-color:color flood-opacity:ratio")
add("feTurbulence", "leaf", "type:Noise baseFrequency:pair! numOctaves:uint seed:num stitchTiles:Stitch")
add("feConvolveMatrix", "leaf", "order:order! kernelMatrix:list! divisor:nonzero bias:num targetX:uint targetY:uint edgeMode:Edge preserveAlpha:bool")
add("feDiffuseLighting", "light", "surfaceScale:num diffuseConstant:nonnegative lighting-color:color")
add("feSpecularLighting", "light", "surfaceScale:num specularConstant:nonnegative specularExponent:specular lighting-color:color")
add("feDistantLight", "leaf", "azimuth:num elevation:num")
add("fePointLight", "leaf", "x:num y:num z:num")
add("feSpotLight", "leaf", "x:num y:num z:num pointsAtX:num pointsAtY:num pointsAtZ:num specularExponent:nonnegative limitingConeAngle:num")
NESTED = set("feDistantLight fePointLight feSpotLight feMergeNode feFuncR feFuncG feFuncB feFuncA".split())
GRAPHICS = set("svg g defs symbol switch a use path rect circle ellipse line polyline polygon text tspan textPath pattern clipPath mask marker".split())
COMMON = {}
for tag, fields in FIELDS.items():
    common = "id:id class:class"
    if tag in GRAPHICS:
        common += " systemLanguage:language "+PAINT+" "+FONT
        if tag not in ("tspan", "textPath", "pattern", "mask", "marker", "symbol"):
            common += " transform:transform"
    if tag.startswith("fe") and tag not in NESTED:
        prefix = [] if tag in {"feFlood", "feMerge", "feTurbulence"} else ["in:input"]
        fields[:] = prefix + fields + AREA.split() + ["result:result"]
    COMMON[tag] = common.split()


def snake(name):
    import re
    return re.sub(r"(?<!^)([A-Z])", r"_\1", name).replace("-", "_").lower()


def method(name):
    return {"a": "link", "use": "use_element", "switch": "switch_group"}.get(name, snake(name))


ACCESS = {"aria-label", "aria-labelledby", "aria-describedby", "aria-hidden", "role", "focusable"}
FAMILIES = {
    "Structure": "svg view g defs symbol use switch a",
    "Description": "title desc metadata",
    "Geometry": "path rect circle ellipse line polyline polygon",
    "Text": "text tspan textPath",
    "Paint and clipping": "linearGradient radialGradient stop pattern clipPath mask marker",
    "Filter": "filter " + " ".join(tag for tag in FIELDS if tag.startswith("fe")),
}
FAMILY = {tag: family for family, names in FAMILIES.items() for tag in names.split()}


def policy(name, tag):
    if name.startswith("on") or name in {"style", "xml:base", "xmlns", "src"} or ":" in name:
        return "restricted: active or namespaced"
    if tag in RESTRICTED:
        return "restricted: " + RESTRICTED[tag]
    if tag == "svg" and name in ACCESS:
        return "access"
    return dict(item.split(":") for item in COMMON.get(tag, []) + FIELDS.get(tag, [])).get(name, "deferred: outside typed profile")
