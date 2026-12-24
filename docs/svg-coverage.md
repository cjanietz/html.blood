# Inline SVG coverage

See the [reference and refresh procedure](../tools/README.md#inline-svg-reference).
53 supported names, 10 restricted names and 54 element calls including nested svg.
3,938 regular attribute contexts (390 supported, 2522 restricted, 1026 deferred).
61 presentation properties. These counts measure API coverage only.

ID and joined classes come first, followed by common options in supplied order and the listed fields in order. ! means required.
An omitted option leaves the browser default intact. Full per-context decisions are in the [policy table](svg-policy.tsv).

| Name | Family | Call or restriction | Children | Fields |
| --- | --- | --- | --- | --- |
| a | Structure | SvgBuilder.link | graphics | href:href! |
| animate | Animation | Restricted | — | — |
| animateMotion | Animation | Restricted | — | — |
| animateTransform | Animation | Restricted | — | — |
| circle | Geometry | SvgBuilder.circle | leaf | cx:length cy:length r:size! |
| clipPath | Paint and clipping | SvgBuilder.clip_path | clip | clipPathUnits:Units |
| defs | Structure | SvgBuilder.defs | graphics |  |
| desc | Description | SvgBuilder.desc | literal |  |
| ellipse | Geometry | SvgBuilder.ellipse | leaf | cx:length cy:length rx:size! ry:size! |
| feBlend | Filter | SvgBuilder.fe_blend | leaf | in:input in2:input! mode:Blend x:length y:length width:size height:size result:result |
| feColorMatrix | Filter | SvgBuilder.fe_color_matrix | leaf | in:input type:Matrix! values:list x:length y:length width:size height:size result:result |
| feComponentTransfer | Filter | SvgBuilder.fe_component_transfer | channels | in:input x:length y:length width:size height:size result:result |
| feComposite | Filter | SvgBuilder.fe_composite | leaf | in:input in2:input! operator:Composite k1:num k2:num k3:num k4:num x:length y:length width:size height:size result:result |
| feConvolveMatrix | Filter | SvgBuilder.fe_convolve_matrix | leaf | in:input order:order! kernelMatrix:list! divisor:nonzero bias:num targetX:uint targetY:uint edgeMode:Edge preserveAlpha:bool x:length y:length width:size height:size result:result |
| feDiffuseLighting | Filter | SvgBuilder.fe_diffuse_lighting | light | in:input surfaceScale:num diffuseConstant:nonnegative lighting-color:color x:length y:length width:size height:size result:result |
| feDisplacementMap | Filter | SvgBuilder.fe_displacement_map | leaf | in:input in2:input! scale:num xChannelSelector:Channel yChannelSelector:Channel x:length y:length width:size height:size result:result |
| feDistantLight | Filter | SvgBuilder.fe_distant_light | leaf | azimuth:num elevation:num |
| feDropShadow | Filter | SvgBuilder.fe_drop_shadow | leaf | in:input dx:num dy:num stdDeviation:pair flood-color:color flood-opacity:ratio x:length y:length width:size height:size result:result |
| feFlood | Filter | SvgBuilder.fe_flood | leaf | flood-color:color flood-opacity:ratio x:length y:length width:size height:size result:result |
| feFuncA | Filter | SvgBuilder.fe_func_a | leaf | type:Function! tableValues:list slope:num intercept:num amplitude:num exponent:num offset:num |
| feFuncB | Filter | SvgBuilder.fe_func_b | leaf | type:Function! tableValues:list slope:num intercept:num amplitude:num exponent:num offset:num |
| feFuncG | Filter | SvgBuilder.fe_func_g | leaf | type:Function! tableValues:list slope:num intercept:num amplitude:num exponent:num offset:num |
| feFuncR | Filter | SvgBuilder.fe_func_r | leaf | type:Function! tableValues:list slope:num intercept:num amplitude:num exponent:num offset:num |
| feGaussianBlur | Filter | SvgBuilder.fe_gaussian_blur | leaf | in:input stdDeviation:pair! edgeMode:Edge x:length y:length width:size height:size result:result |
| feImage | Filter resource loader | Restricted | — | — |
| feMerge | Filter | SvgBuilder.fe_merge | merge | x:length y:length width:size height:size result:result |
| feMergeNode | Filter | SvgBuilder.fe_merge_node | leaf | in:input! |
| feMorphology | Filter | SvgBuilder.fe_morphology | leaf | in:input operator:Morph radius:pair! x:length y:length width:size height:size result:result |
| feOffset | Filter | SvgBuilder.fe_offset | leaf | in:input dx:num dy:num x:length y:length width:size height:size result:result |
| fePointLight | Filter | SvgBuilder.fe_point_light | leaf | x:num y:num z:num |
| feSpecularLighting | Filter | SvgBuilder.fe_specular_lighting | light | in:input surfaceScale:num specularConstant:nonnegative specularExponent:specular lighting-color:color x:length y:length width:size height:size result:result |
| feSpotLight | Filter | SvgBuilder.fe_spot_light | leaf | x:num y:num z:num pointsAtX:num pointsAtY:num pointsAtZ:num specularExponent:nonnegative limitingConeAngle:num |
| feTile | Filter | SvgBuilder.fe_tile | leaf | in:input x:length y:length width:size height:size result:result |
| feTurbulence | Filter | SvgBuilder.fe_turbulence | leaf | type:Noise baseFrequency:pair! numOctaves:uint seed:num stitchTiles:Stitch x:length y:length width:size height:size result:result |
| filter | Filter | SvgBuilder.filter | effects | x:length y:length width:size height:size filterUnits:Units primitiveUnits:Units color-interpolation-filters:Colors |
| foreignObject | Embedded HTML | Restricted | — | — |
| g | Structure | SvgBuilder.g | graphics |  |
| image | Resource loader | Restricted | — | — |
| line | Geometry | SvgBuilder.line | leaf | x1:length y1:length x2:length! y2:length! |
| linearGradient | Paint and clipping | SvgBuilder.linear_gradient | stops | x1:length y1:length x2:length y2:length gradientUnits:Units gradientTransform:transform spreadMethod:Spread href:href |
| marker | Paint and clipping | SvgBuilder.marker | graphics | viewBox:box preserveAspectRatio:aspect markerWidth:size markerHeight:size refX:length refY:length orient:orient markerUnits:marker |
| mask | Paint and clipping | SvgBuilder.mask | graphics | x:length y:length width:size height:size maskUnits:Units maskContentUnits:Units mask-type:Mask |
| metadata | Description | SvgBuilder.metadata | literal |  |
| mpath | Animation | Restricted | — | — |
| path | Geometry | SvgBuilder.path | leaf | d:path! pathLength:positive |
| pattern | Paint and clipping | SvgBuilder.pattern | graphics | x:length y:length width:size height:size viewBox:box preserveAspectRatio:aspect patternUnits:Units patternContentUnits:Units patternTransform:transform href:href |
| polygon | Geometry | SvgBuilder.polygon | leaf | points:polygon! |
| polyline | Geometry | SvgBuilder.polyline | leaf | points:polyline! |
| radialGradient | Paint and clipping | SvgBuilder.radial_gradient | stops | cx:length cy:length r:size fx:length fy:length fr:size gradientUnits:Units gradientTransform:transform spreadMethod:Spread href:href |
| rect | Geometry | SvgBuilder.rect | leaf | x:length y:length width:size! height:size! rx:size ry:size |
| script | Executable content | Restricted | — | — |
| set | Animation | Restricted | — | — |
| stop | Paint and clipping | SvgBuilder.stop | leaf | offset:offset! stop-color:color stop-opacity:ratio |
| style | Embedded CSS | Restricted | — | — |
| svg | Structure | Builder.svg and SvgBuilder.svg | graphics | viewBox:box preserveAspectRatio:aspect x:length y:length width:size height:size |
| switch | Structure | SvgBuilder.switch_group | graphics |  |
| symbol | Structure | SvgBuilder.symbol | graphics | viewBox:box preserveAspectRatio:aspect x:length y:length width:size height:size refX:length refY:length |
| text | Text | SvgBuilder.text | runs | x:length y:length dx:length dy:length rotate:list textLength:size lengthAdjust:Adjust |
| textPath | Text | SvgBuilder.text_path | runs | href:href! startOffset:length textLength:size lengthAdjust:Adjust |
| title | Description | SvgBuilder.title | literal |  |
| tspan | Text | SvgBuilder.tspan | runs | x:length y:length dx:length dy:length rotate:list textLength:size lengthAdjust:Adjust |
| use | Structure | SvgBuilder.use_element | leaf | href:href! x:length y:length width:size height:size |
| view | Structure | SvgBuilder.view | leaf | viewBox:box preserveAspectRatio:aspect |

## Common options

Each group lists eligible elements followed by their accepted shared options.
The svg access setting additionally controls aria-describedby, aria-hidden, aria-label, aria-labelledby, focusable, role.

- desc, feBlend, feColorMatrix, feComponentTransfer, feComposite, feConvolveMatrix, feDiffuseLighting, feDisplacementMap, feDistantLight, feDropShadow, feFlood, feFuncA, feFuncB, feFuncG, feFuncR, feGaussianBlur, feMerge, feMergeNode, feMorphology, feOffset, fePointLight, feSpecularLighting, feSpotLight, feTile, feTurbulence, filter, linearGradient, metadata, radialGradient, stop, title, view — id:id class:class
- marker, mask, pattern, symbol, textPath, tspan — id:id class:class systemLanguage:language fill:paint stroke:paint fill-opacity:ratio stroke-opacity:ratio opacity:ratio fill-rule:Rule clip-rule:Rule stroke-width:size stroke-linecap:Cap stroke-linejoin:Join stroke-miterlimit:miter stroke-dasharray:dash stroke-dashoffset:length vector-effect:Vector clip-path:ref mask:ref filter:ref marker-start:ref marker-mid:ref marker-end:ref visibility:Visible display:Display paint-order:Order color:color text-anchor:Anchor dominant-baseline:Baseline font-family:Family font-size:size font-weight:Weight font-style:FontStyle letter-spacing:length
- a, circle, clipPath, defs, ellipse, g, line, path, polygon, polyline, rect, svg, switch, text, use — id:id class:class systemLanguage:language fill:paint stroke:paint fill-opacity:ratio stroke-opacity:ratio opacity:ratio fill-rule:Rule clip-rule:Rule stroke-width:size stroke-linecap:Cap stroke-linejoin:Join stroke-miterlimit:miter stroke-dasharray:dash stroke-dashoffset:length vector-effect:Vector clip-path:ref mask:ref filter:ref marker-start:ref marker-mid:ref marker-end:ref visibility:Visible display:Display paint-order:Order color:color text-anchor:Anchor dominant-baseline:Baseline font-family:Family font-size:size font-weight:Weight font-style:FontStyle letter-spacing:length transform:transform

## Presentation properties

- alignment-baseline — deferred outside typed profile
- baseline-shift — deferred outside typed profile
- clip — deferred outside typed profile
- clip-path — ref
- clip-rule — Rule
- color — color
- color-interpolation — deferred outside typed profile
- color-interpolation-filters — Colors
- cursor — deferred outside typed profile
- direction — deferred outside typed profile
- display — Display
- dominant-baseline — Baseline
- fill — paint
- fill-opacity — ratio
- fill-rule — Rule
- filter — ref
- flood-color — color
- flood-opacity — ratio
- font-family — Family
- font-size — size
- font-size-adjust — deferred outside typed profile
- font-stretch — deferred outside typed profile
- font-style — FontStyle
- font-variant — deferred outside typed profile
- font-weight — Weight
- glyph-orientation-horizontal — deferred outside typed profile
- glyph-orientation-vertical — deferred outside typed profile
- image-rendering — deferred outside typed profile
- letter-spacing — length
- lighting-color — color
- marker-end — ref
- marker-mid — ref
- marker-start — ref
- mask — ref
- mask-type — Mask
- opacity — ratio
- overflow — deferred outside typed profile
- paint-order — Order
- path-length — deferred outside typed profile
- pointer-events — deferred outside typed profile
- shape-rendering — deferred outside typed profile
- stop-color — color
- stop-opacity — ratio
- stroke — paint
- stroke-dasharray — dash
- stroke-dashoffset — length
- stroke-linecap — Cap
- stroke-linejoin — Join
- stroke-miterlimit — miter
- stroke-opacity — ratio
- stroke-width — size
- text-anchor — Anchor
- text-decoration — deferred outside typed profile
- text-rendering — deferred outside typed profile
- transform — transform
- transform-origin — deferred outside typed profile
- unicode-bidi — deferred outside typed profile
- vector-effect — Vector
- visibility — Visible
- word-spacing — deferred outside typed profile
- writing-mode — deferred outside typed profile

## Supplemental contexts

Checked fields outside the regular index and presentation list.

- circle — cx (length)
- ellipse — cx (length)
- circle — cy (length)
- ellipse — cy (length)
- path — d (path!)
- svg — focusable (access)
- rect — height (size!)
- svg — height (size)
- symbol — height (size)
- use — height (size)
- circle — r (size!)
- ellipse — rx (size!)
- rect — rx (size)
- ellipse — ry (size!)
- rect — ry (size)
- defs — systemLanguage (language)
- marker — systemLanguage (language)
- pattern — systemLanguage (language)
- symbol — systemLanguage (language)
- rect — width (size!)
- svg — width (size)
- symbol — width (size)
- use — width (size)
- rect — x (length)
- svg — x (length)
- symbol — x (length)
- use — x (length)
- rect — y (length)
- svg — y (length)
- symbol — y (length)
- use — y (length)
