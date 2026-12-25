# Inline SVG

Enter the SVG callback from HTML. Use typed coordinates and local resource references. Structural and value errors propagate to the outer render.

[Guide](../svg.md) · [Tested client](../../tests/svg-forms.blood.example) · [Index](README.md)

## html_dsl.Builder.svg

Enter a checked SVG scope and return to the HTML builder.

`pub fn Builder.svg(mut h: Builder, opts: Svg = Svg {}, body: (mut SvgBuilder) -> ())`

## html_dsl.Svg

Supply the fields below. Defaults are shown when available.

`pub struct Svg`

- `attrs: Vec<SvgAttr> = []`
- `access: SvgAccess = .Unconfigured`
- `view_box: Option<[f64; 4]> = .None`
- `preserve_aspect_ratio: Option<SvgAspect> = .None`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: Option<SvgLength> = .None`
- `height: Option<SvgLength> = .None`

## html_dsl.SvgAOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgAOptions`

- `attrs: Vec<SvgAttr> = []`
- `href: str`

## html_dsl.SvgAccess

Choose one of the alternatives below.

`pub enum SvgAccess`

- `Unconfigured`
- `Decorative`
- `Informative(SvgName)`
- `Described { name: SvgName, descriptions: Vec<str> }`

## html_dsl.SvgAdjust

Choose one of the alternatives below.

`pub enum SvgAdjust`

- `Spacing`
- `SpacingAndGlyphs`

## html_dsl.SvgAlign

Choose one of the alternatives below.

`pub enum SvgAlign`

- `MinMin`
- `MidMin`
- `MaxMin`
- `MinMid`
- `MidMid`
- `MaxMid`
- `MinMax`
- `MidMax`
- `MaxMax`

## html_dsl.SvgAnchor

Choose one of the alternatives below.

`pub enum SvgAnchor`

- `Start`
- `Middle`
- `End`

## html_dsl.SvgAspect

Choose one of the alternatives below.

`pub enum SvgAspect`

- `None`
- `Meet(SvgAlign)`
- `Slice(SvgAlign)`

## html_dsl.SvgAttr

Choose one of the alternatives below.

`pub enum SvgAttr`

- `Id(str)`
- `Class(str)`
- `SystemLanguage(str)`
- `Fill(SvgPaint)`
- `Stroke(SvgPaint)`
- `FillOpacity(f64)`
- `StrokeOpacity(f64)`
- `Opacity(f64)`
- `FillRule(SvgRule)`
- `ClipRule(SvgRule)`
- `StrokeWidth(SvgLength)`
- `StrokeLinecap(SvgCap)`
- `StrokeLinejoin(SvgJoin)`
- `StrokeMiterlimit(f64)`
- `StrokeDasharray(Vec<f64>)`
- `StrokeDashoffset(SvgLength)`
- `VectorEffect(SvgVector)`
- `ClipPath(str)`
- `Mask(str)`
- `Filter(str)`
- `MarkerStart(str)`
- `MarkerMid(str)`
- `MarkerEnd(str)`
- `Visibility(SvgVisible)`
- `Display(SvgDisplay)`
- `PaintOrder(SvgOrder)`
- `Color(SvgColor)`
- `TextAnchor(SvgAnchor)`
- `DominantBaseline(SvgBaseline)`
- `FontFamily(SvgFamily)`
- `FontSize(SvgLength)`
- `FontWeight(SvgWeight)`
- `FontStyle(SvgFontStyle)`
- `LetterSpacing(SvgLength)`
- `Transform(Vec<SvgTransform>)`

## html_dsl.SvgBaseline

Choose one of the alternatives below.

`pub enum SvgBaseline`

- `Auto`
- `Middle`
- `Central`
- `Hanging`
- `Alphabetic`
- `TextBeforeEdge`
- `TextAfterEdge`

## html_dsl.SvgBlend

Choose one of the alternatives below.

`pub enum SvgBlend`

- `Normal`
- `Multiply`
- `Screen`
- `Darken`
- `Lighten`
- `Overlay`
- `ColorDodge`
- `ColorBurn`
- `HardLight`
- `SoftLight`
- `Difference`
- `Exclusion`
- `Hue`
- `Saturation`
- `Color`
- `Luminosity`

## html_dsl.SvgBuilder

Opaque value. Use the public operations for this type.

`pub struct SvgBuilder`

## html_dsl.SvgBuilder.circle

Write SVG circle content.

`pub fn SvgBuilder.circle(mut s: SvgBuilder, opts: SvgCircleOptions)`

## html_dsl.SvgBuilder.clip_path

Write SVG clip path content.

`pub fn SvgBuilder.clip_path(mut s: SvgBuilder, opts: SvgClipPathOptions = SvgClipPathOptions {}, body: (mut SvgBuilder) -> ())`

## html_dsl.SvgBuilder.defs

Write SVG defs content.

`pub fn SvgBuilder.defs(mut s: SvgBuilder, opts: SvgDefsOptions = SvgDefsOptions {}, body: (mut SvgBuilder) -> ())`

## html_dsl.SvgBuilder.desc

Write SVG desc content.

`pub fn SvgBuilder.desc(mut s: SvgBuilder, value: str, opts: SvgDescOptions = SvgDescOptions {})`

## html_dsl.SvgBuilder.ellipse

Write SVG ellipse content.

`pub fn SvgBuilder.ellipse(mut s: SvgBuilder, opts: SvgEllipseOptions)`

## html_dsl.SvgBuilder.fe_blend

Write SVG fe blend content.

`pub fn SvgBuilder.fe_blend(mut s: SvgBuilder, opts: SvgFeBlendOptions)`

## html_dsl.SvgBuilder.fe_color_matrix

Write SVG fe color matrix content.

`pub fn SvgBuilder.fe_color_matrix(mut s: SvgBuilder, opts: SvgFeColorMatrixOptions)`

## html_dsl.SvgBuilder.fe_component_transfer

Write SVG fe component transfer content.

`pub fn SvgBuilder.fe_component_transfer(mut s: SvgBuilder, opts: SvgFeComponentTransferOptions = SvgFeComponentTransferOptions {}, body: (mut SvgBuilder) -> ())`

## html_dsl.SvgBuilder.fe_composite

Write SVG fe composite content.

`pub fn SvgBuilder.fe_composite(mut s: SvgBuilder, opts: SvgFeCompositeOptions)`

## html_dsl.SvgBuilder.fe_convolve_matrix

Write SVG fe convolve matrix content.

`pub fn SvgBuilder.fe_convolve_matrix(mut s: SvgBuilder, opts: SvgFeConvolveMatrixOptions)`

## html_dsl.SvgBuilder.fe_diffuse_lighting

Write SVG fe diffuse lighting content.

`pub fn SvgBuilder.fe_diffuse_lighting(mut s: SvgBuilder, opts: SvgFeDiffuseLightingOptions = SvgFeDiffuseLightingOptions {}, body: (mut SvgBuilder) -> ())`

## html_dsl.SvgBuilder.fe_displacement_map

Write SVG fe displacement map content.

`pub fn SvgBuilder.fe_displacement_map(mut s: SvgBuilder, opts: SvgFeDisplacementMapOptions)`

## html_dsl.SvgBuilder.fe_distant_light

Write SVG fe distant light content.

`pub fn SvgBuilder.fe_distant_light(mut s: SvgBuilder, opts: SvgFeDistantLightOptions = SvgFeDistantLightOptions {})`

## html_dsl.SvgBuilder.fe_drop_shadow

Write SVG fe drop shadow content.

`pub fn SvgBuilder.fe_drop_shadow(mut s: SvgBuilder, opts: SvgFeDropShadowOptions = SvgFeDropShadowOptions {})`

## html_dsl.SvgBuilder.fe_flood

Write SVG fe flood content.

`pub fn SvgBuilder.fe_flood(mut s: SvgBuilder, opts: SvgFeFloodOptions = SvgFeFloodOptions {})`

## html_dsl.SvgBuilder.fe_func_a

Write SVG fe func a content.

`pub fn SvgBuilder.fe_func_a(mut s: SvgBuilder, opts: SvgChannelOptions)`

## html_dsl.SvgBuilder.fe_func_b

Write SVG fe func b content.

`pub fn SvgBuilder.fe_func_b(mut s: SvgBuilder, opts: SvgChannelOptions)`

## html_dsl.SvgBuilder.fe_func_g

Write SVG fe func g content.

`pub fn SvgBuilder.fe_func_g(mut s: SvgBuilder, opts: SvgChannelOptions)`

## html_dsl.SvgBuilder.fe_func_r

Write SVG fe func r content.

`pub fn SvgBuilder.fe_func_r(mut s: SvgBuilder, opts: SvgChannelOptions)`

## html_dsl.SvgBuilder.fe_gaussian_blur

Write SVG fe gaussian blur content.

`pub fn SvgBuilder.fe_gaussian_blur(mut s: SvgBuilder, opts: SvgFeGaussianBlurOptions)`

## html_dsl.SvgBuilder.fe_merge

Write SVG fe merge content.

`pub fn SvgBuilder.fe_merge(mut s: SvgBuilder, opts: SvgFeMergeOptions = SvgFeMergeOptions {}, body: (mut SvgBuilder) -> ())`

## html_dsl.SvgBuilder.fe_merge_node

Write SVG fe merge node content.

`pub fn SvgBuilder.fe_merge_node(mut s: SvgBuilder, opts: SvgFeMergeNodeOptions)`

## html_dsl.SvgBuilder.fe_morphology

Write SVG fe morphology content.

`pub fn SvgBuilder.fe_morphology(mut s: SvgBuilder, opts: SvgFeMorphologyOptions)`

## html_dsl.SvgBuilder.fe_offset

Write SVG fe offset content.

`pub fn SvgBuilder.fe_offset(mut s: SvgBuilder, opts: SvgFeOffsetOptions = SvgFeOffsetOptions {})`

## html_dsl.SvgBuilder.fe_point_light

Write SVG fe point light content.

`pub fn SvgBuilder.fe_point_light(mut s: SvgBuilder, opts: SvgFePointLightOptions = SvgFePointLightOptions {})`

## html_dsl.SvgBuilder.fe_specular_lighting

Write SVG fe specular lighting content.

`pub fn SvgBuilder.fe_specular_lighting(mut s: SvgBuilder, opts: SvgFeSpecularLightingOptions = SvgFeSpecularLightingOptions {}, body: (mut SvgBuilder) -> ())`

## html_dsl.SvgBuilder.fe_spot_light

Write SVG fe spot light content.

`pub fn SvgBuilder.fe_spot_light(mut s: SvgBuilder, opts: SvgFeSpotLightOptions = SvgFeSpotLightOptions {})`

## html_dsl.SvgBuilder.fe_tile

Write SVG fe tile content.

`pub fn SvgBuilder.fe_tile(mut s: SvgBuilder, opts: SvgFeTileOptions = SvgFeTileOptions {})`

## html_dsl.SvgBuilder.fe_turbulence

Write SVG fe turbulence content.

`pub fn SvgBuilder.fe_turbulence(mut s: SvgBuilder, opts: SvgFeTurbulenceOptions)`

## html_dsl.SvgBuilder.filter

Write SVG filter content.

`pub fn SvgBuilder.filter(mut s: SvgBuilder, opts: SvgFilterOptions = SvgFilterOptions {}, body: (mut SvgBuilder) -> ())`

## html_dsl.SvgBuilder.g

Write SVG g content.

`pub fn SvgBuilder.g(mut s: SvgBuilder, opts: SvgGOptions = SvgGOptions {}, body: (mut SvgBuilder) -> ())`

## html_dsl.SvgBuilder.line

Write SVG line content.

`pub fn SvgBuilder.line(mut s: SvgBuilder, opts: SvgLineOptions)`

## html_dsl.SvgBuilder.linear_gradient

Write SVG linear gradient content.

`pub fn SvgBuilder.linear_gradient(mut s: SvgBuilder, opts: SvgLinearGradientOptions = SvgLinearGradientOptions {}, body: (mut SvgBuilder) -> ())`

## html_dsl.SvgBuilder.link

Write SVG link content.

`pub fn SvgBuilder.link(mut s: SvgBuilder, opts: SvgAOptions, body: (mut SvgBuilder) -> ())`

## html_dsl.SvgBuilder.marker

Write SVG marker content.

`pub fn SvgBuilder.marker(mut s: SvgBuilder, opts: SvgMarkerOptions = SvgMarkerOptions {}, body: (mut SvgBuilder) -> ())`

## html_dsl.SvgBuilder.mask

Write SVG mask content.

`pub fn SvgBuilder.mask(mut s: SvgBuilder, opts: SvgMaskOptions = SvgMaskOptions {}, body: (mut SvgBuilder) -> ())`

## html_dsl.SvgBuilder.metadata

Write SVG metadata content.

`pub fn SvgBuilder.metadata(mut s: SvgBuilder, value: str, opts: SvgMetadataOptions = SvgMetadataOptions {})`

## html_dsl.SvgBuilder.path

Write SVG path content.

`pub fn SvgBuilder.path(mut s: SvgBuilder, opts: SvgPathOptions)`

## html_dsl.SvgBuilder.pattern

Write SVG pattern content.

`pub fn SvgBuilder.pattern(mut s: SvgBuilder, opts: SvgPatternOptions = SvgPatternOptions {}, body: (mut SvgBuilder) -> ())`

## html_dsl.SvgBuilder.polygon

Write SVG polygon content.

`pub fn SvgBuilder.polygon(mut s: SvgBuilder, opts: SvgPolygonOptions)`

## html_dsl.SvgBuilder.polyline

Write SVG polyline content.

`pub fn SvgBuilder.polyline(mut s: SvgBuilder, opts: SvgPolylineOptions)`

## html_dsl.SvgBuilder.radial_gradient

Write SVG radial gradient content.

`pub fn SvgBuilder.radial_gradient(mut s: SvgBuilder, opts: SvgRadialGradientOptions = SvgRadialGradientOptions {}, body: (mut SvgBuilder) -> ())`

## html_dsl.SvgBuilder.rect

Write SVG rect content.

`pub fn SvgBuilder.rect(mut s: SvgBuilder, opts: SvgRectOptions)`

## html_dsl.SvgBuilder.run

Write SVG run content.

`pub fn SvgBuilder.run(mut s: SvgBuilder, value: str)`

## html_dsl.SvgBuilder.stop

Write SVG stop content.

`pub fn SvgBuilder.stop(mut s: SvgBuilder, opts: SvgStopOptions)`

## html_dsl.SvgBuilder.svg

Write SVG svg content.

`pub fn SvgBuilder.svg(mut s: SvgBuilder, opts: Svg = Svg {}, body: (mut SvgBuilder) -> ())`

## html_dsl.SvgBuilder.switch_group

Write SVG switch group content.

`pub fn SvgBuilder.switch_group(mut s: SvgBuilder, opts: SvgSwitchOptions = SvgSwitchOptions {}, body: (mut SvgBuilder) -> ())`

## html_dsl.SvgBuilder.symbol

Write SVG symbol content.

`pub fn SvgBuilder.symbol(mut s: SvgBuilder, opts: SvgSymbolOptions = SvgSymbolOptions {}, body: (mut SvgBuilder) -> ())`

## html_dsl.SvgBuilder.text

Write SVG text content.

`pub fn SvgBuilder.text(mut s: SvgBuilder, opts: SvgTextOptions = SvgTextOptions {}, body: (mut SvgBuilder) -> ())`

## html_dsl.SvgBuilder.text_path

Write SVG text path content.

`pub fn SvgBuilder.text_path(mut s: SvgBuilder, opts: SvgTextPathOptions, body: (mut SvgBuilder) -> ())`

## html_dsl.SvgBuilder.title

Write SVG title content.

`pub fn SvgBuilder.title(mut s: SvgBuilder, value: str, opts: SvgTitleOptions = SvgTitleOptions {})`

## html_dsl.SvgBuilder.tspan

Write SVG tspan content.

`pub fn SvgBuilder.tspan(mut s: SvgBuilder, opts: SvgTspanOptions = SvgTspanOptions {}, body: (mut SvgBuilder) -> ())`

## html_dsl.SvgBuilder.use_element

Write SVG use element content.

`pub fn SvgBuilder.use_element(mut s: SvgBuilder, opts: SvgUseOptions)`

## html_dsl.SvgBuilder.view

Write SVG view content.

`pub fn SvgBuilder.view(mut s: SvgBuilder, opts: SvgViewOptions = SvgViewOptions {})`

## html_dsl.SvgCap

Choose one of the alternatives below.

`pub enum SvgCap`

- `Butt`
- `Round`
- `Square`

## html_dsl.SvgChannel

Choose one of the alternatives below.

`pub enum SvgChannel`

- `R`
- `G`
- `B`
- `A`

## html_dsl.SvgChannelOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgChannelOptions`

- `attrs: Vec<SvgAttr> = []`
- `kind: SvgFunction`
- `table_values: Option<Vec<f64>> = .None`
- `slope: Option<f64> = .None`
- `intercept: Option<f64> = .None`
- `amplitude: Option<f64> = .None`
- `exponent: Option<f64> = .None`
- `offset: Option<f64> = .None`

## html_dsl.SvgCircleOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgCircleOptions`

- `attrs: Vec<SvgAttr> = []`
- `cx: Option<SvgLength> = .None`
- `cy: Option<SvgLength> = .None`
- `r: SvgLength`

## html_dsl.SvgClipPathOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgClipPathOptions`

- `attrs: Vec<SvgAttr> = []`
- `clip_path_units: Option<SvgUnits> = .None`

## html_dsl.SvgColor

Choose one of the alternatives below.

`pub enum SvgColor`

- `Hex(str)`
- `Rgb([u8; 3])`
- `Rgba { rgb: [u8; 3], alpha: f64 }`

## html_dsl.SvgColors

Choose one of the alternatives below.

`pub enum SvgColors`

- `Auto`
- `SRGB`
- `LinearRGB`

## html_dsl.SvgCommand

Choose one of the alternatives below.

`pub enum SvgCommand`

- `M([f64; 2])`
- `L([f64; 2])`
- `H(f64)`
- `V(f64)`
- `C([f64; 6])`
- `S([f64; 4])`
- `Q([f64; 4])`
- `T([f64; 2])`
- `A([f64; 7])`
- `Z`
- `RelM([f64; 2])`
- `RelL([f64; 2])`
- `RelH(f64)`
- `RelV(f64)`
- `RelC([f64; 6])`
- `RelS([f64; 4])`
- `RelQ([f64; 4])`
- `RelT([f64; 2])`
- `RelA([f64; 7])`
- `RelZ`

## html_dsl.SvgComposite

Choose one of the alternatives below.

`pub enum SvgComposite`

- `Over`
- `In`
- `Out`
- `Atop`
- `Xor`
- `Lighter`
- `Arithmetic`

## html_dsl.SvgDefsOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgDefsOptions`

- `attrs: Vec<SvgAttr> = []`

## html_dsl.SvgDescOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgDescOptions`

- `attrs: Vec<SvgAttr> = []`

## html_dsl.SvgDisplay

Choose one of the alternatives below.

`pub enum SvgDisplay`

- `Inline`
- `None`

## html_dsl.SvgEdge

Choose one of the alternatives below.

`pub enum SvgEdge`

- `Duplicate`
- `Wrap`
- `None`

## html_dsl.SvgEllipseOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgEllipseOptions`

- `attrs: Vec<SvgAttr> = []`
- `cx: Option<SvgLength> = .None`
- `cy: Option<SvgLength> = .None`
- `rx: SvgLength`
- `ry: SvgLength`

## html_dsl.SvgFamily

Choose one of the alternatives below.

`pub enum SvgFamily`

- `Serif`
- `SansSerif`
- `Monospace`
- `Cursive`
- `Fantasy`
- `SystemUi`

## html_dsl.SvgFeBlendOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgFeBlendOptions`

- `attrs: Vec<SvgAttr> = []`
- `input: Option<SvgInput> = .None`
- `input2: SvgInput`
- `mode: Option<SvgBlend> = .None`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: Option<SvgLength> = .None`
- `height: Option<SvgLength> = .None`
- `result: Option<str> = .None`

## html_dsl.SvgFeColorMatrixOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgFeColorMatrixOptions`

- `attrs: Vec<SvgAttr> = []`
- `input: Option<SvgInput> = .None`
- `kind: SvgMatrix`
- `values: Option<Vec<f64>> = .None`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: Option<SvgLength> = .None`
- `height: Option<SvgLength> = .None`
- `result: Option<str> = .None`

## html_dsl.SvgFeComponentTransferOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgFeComponentTransferOptions`

- `attrs: Vec<SvgAttr> = []`
- `input: Option<SvgInput> = .None`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: Option<SvgLength> = .None`
- `height: Option<SvgLength> = .None`
- `result: Option<str> = .None`

## html_dsl.SvgFeCompositeOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgFeCompositeOptions`

- `attrs: Vec<SvgAttr> = []`
- `input: Option<SvgInput> = .None`
- `input2: SvgInput`
- `operation: Option<SvgComposite> = .None`
- `k1: Option<f64> = .None`
- `k2: Option<f64> = .None`
- `k3: Option<f64> = .None`
- `k4: Option<f64> = .None`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: Option<SvgLength> = .None`
- `height: Option<SvgLength> = .None`
- `result: Option<str> = .None`

## html_dsl.SvgFeConvolveMatrixOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgFeConvolveMatrixOptions`

- `attrs: Vec<SvgAttr> = []`
- `input: Option<SvgInput> = .None`
- `order: [u64; 2]`
- `kernel_matrix: Vec<f64>`
- `divisor: Option<f64> = .None`
- `bias: Option<f64> = .None`
- `target_x: Option<u64> = .None`
- `target_y: Option<u64> = .None`
- `edge_mode: Option<SvgEdge> = .None`
- `preserve_alpha: Option<bool> = .None`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: Option<SvgLength> = .None`
- `height: Option<SvgLength> = .None`
- `result: Option<str> = .None`

## html_dsl.SvgFeDiffuseLightingOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgFeDiffuseLightingOptions`

- `attrs: Vec<SvgAttr> = []`
- `input: Option<SvgInput> = .None`
- `surface_scale: Option<f64> = .None`
- `diffuse_constant: Option<f64> = .None`
- `lighting_color: Option<SvgColor> = .None`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: Option<SvgLength> = .None`
- `height: Option<SvgLength> = .None`
- `result: Option<str> = .None`

## html_dsl.SvgFeDisplacementMapOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgFeDisplacementMapOptions`

- `attrs: Vec<SvgAttr> = []`
- `input: Option<SvgInput> = .None`
- `input2: SvgInput`
- `scale: Option<f64> = .None`
- `x_channel_selector: Option<SvgChannel> = .None`
- `y_channel_selector: Option<SvgChannel> = .None`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: Option<SvgLength> = .None`
- `height: Option<SvgLength> = .None`
- `result: Option<str> = .None`

## html_dsl.SvgFeDistantLightOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgFeDistantLightOptions`

- `attrs: Vec<SvgAttr> = []`
- `azimuth: Option<f64> = .None`
- `elevation: Option<f64> = .None`

## html_dsl.SvgFeDropShadowOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgFeDropShadowOptions`

- `attrs: Vec<SvgAttr> = []`
- `input: Option<SvgInput> = .None`
- `dx: Option<f64> = .None`
- `dy: Option<f64> = .None`
- `std_deviation: Option<Vec<f64>> = .None`
- `flood_color: Option<SvgColor> = .None`
- `flood_opacity: Option<f64> = .None`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: Option<SvgLength> = .None`
- `height: Option<SvgLength> = .None`
- `result: Option<str> = .None`

## html_dsl.SvgFeFloodOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgFeFloodOptions`

- `attrs: Vec<SvgAttr> = []`
- `flood_color: Option<SvgColor> = .None`
- `flood_opacity: Option<f64> = .None`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: Option<SvgLength> = .None`
- `height: Option<SvgLength> = .None`
- `result: Option<str> = .None`

## html_dsl.SvgFeGaussianBlurOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgFeGaussianBlurOptions`

- `attrs: Vec<SvgAttr> = []`
- `input: Option<SvgInput> = .None`
- `std_deviation: Vec<f64>`
- `edge_mode: Option<SvgEdge> = .None`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: Option<SvgLength> = .None`
- `height: Option<SvgLength> = .None`
- `result: Option<str> = .None`

## html_dsl.SvgFeMergeNodeOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgFeMergeNodeOptions`

- `attrs: Vec<SvgAttr> = []`
- `input: SvgInput`

## html_dsl.SvgFeMergeOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgFeMergeOptions`

- `attrs: Vec<SvgAttr> = []`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: Option<SvgLength> = .None`
- `height: Option<SvgLength> = .None`
- `result: Option<str> = .None`

## html_dsl.SvgFeMorphologyOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgFeMorphologyOptions`

- `attrs: Vec<SvgAttr> = []`
- `input: Option<SvgInput> = .None`
- `operation: Option<SvgMorph> = .None`
- `radius: Vec<f64>`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: Option<SvgLength> = .None`
- `height: Option<SvgLength> = .None`
- `result: Option<str> = .None`

## html_dsl.SvgFeOffsetOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgFeOffsetOptions`

- `attrs: Vec<SvgAttr> = []`
- `input: Option<SvgInput> = .None`
- `dx: Option<f64> = .None`
- `dy: Option<f64> = .None`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: Option<SvgLength> = .None`
- `height: Option<SvgLength> = .None`
- `result: Option<str> = .None`

## html_dsl.SvgFePointLightOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgFePointLightOptions`

- `attrs: Vec<SvgAttr> = []`
- `x: Option<f64> = .None`
- `y: Option<f64> = .None`
- `z: Option<f64> = .None`

## html_dsl.SvgFeSpecularLightingOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgFeSpecularLightingOptions`

- `attrs: Vec<SvgAttr> = []`
- `input: Option<SvgInput> = .None`
- `surface_scale: Option<f64> = .None`
- `specular_constant: Option<f64> = .None`
- `specular_exponent: Option<f64> = .None`
- `lighting_color: Option<SvgColor> = .None`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: Option<SvgLength> = .None`
- `height: Option<SvgLength> = .None`
- `result: Option<str> = .None`

## html_dsl.SvgFeSpotLightOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgFeSpotLightOptions`

- `attrs: Vec<SvgAttr> = []`
- `x: Option<f64> = .None`
- `y: Option<f64> = .None`
- `z: Option<f64> = .None`
- `points_at_x: Option<f64> = .None`
- `points_at_y: Option<f64> = .None`
- `points_at_z: Option<f64> = .None`
- `specular_exponent: Option<f64> = .None`
- `limiting_cone_angle: Option<f64> = .None`

## html_dsl.SvgFeTileOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgFeTileOptions`

- `attrs: Vec<SvgAttr> = []`
- `input: Option<SvgInput> = .None`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: Option<SvgLength> = .None`
- `height: Option<SvgLength> = .None`
- `result: Option<str> = .None`

## html_dsl.SvgFeTurbulenceOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgFeTurbulenceOptions`

- `attrs: Vec<SvgAttr> = []`
- `kind: Option<SvgNoise> = .None`
- `base_frequency: Vec<f64>`
- `num_octaves: Option<u64> = .None`
- `seed: Option<f64> = .None`
- `stitch_tiles: Option<SvgStitch> = .None`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: Option<SvgLength> = .None`
- `height: Option<SvgLength> = .None`
- `result: Option<str> = .None`

## html_dsl.SvgFilterOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgFilterOptions`

- `attrs: Vec<SvgAttr> = []`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: Option<SvgLength> = .None`
- `height: Option<SvgLength> = .None`
- `filter_units: Option<SvgUnits> = .None`
- `primitive_units: Option<SvgUnits> = .None`
- `color_interpolation_filters: Option<SvgColors> = .None`

## html_dsl.SvgFontStyle

Choose one of the alternatives below.

`pub enum SvgFontStyle`

- `Normal`
- `Italic`
- `Oblique`

## html_dsl.SvgFunction

Choose one of the alternatives below.

`pub enum SvgFunction`

- `Identity`
- `Table`
- `Discrete`
- `Linear`
- `Gamma`

## html_dsl.SvgGOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgGOptions`

- `attrs: Vec<SvgAttr> = []`

## html_dsl.SvgInput

Choose one of the alternatives below.

`pub enum SvgInput`

- `SourceGraphic`
- `SourceAlpha`
- `Result(str)`

## html_dsl.SvgJoin

Choose one of the alternatives below.

`pub enum SvgJoin`

- `Miter`
- `Round`
- `Bevel`

## html_dsl.SvgLength

Choose one of the alternatives below.

`pub enum SvgLength`

- `Number(f64)`
- `Percent(f64)`
- `Px(f64)`
- `Em(f64)`
- `Rem(f64)`
- `Cm(f64)`
- `Mm(f64)`
- `Inch(f64)`
- `Pt(f64)`
- `Pc(f64)`

## html_dsl.SvgLineOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgLineOptions`

- `attrs: Vec<SvgAttr> = []`
- `x1: Option<SvgLength> = .None`
- `y1: Option<SvgLength> = .None`
- `x2: SvgLength`
- `y2: SvgLength`

## html_dsl.SvgLinearGradientOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgLinearGradientOptions`

- `attrs: Vec<SvgAttr> = []`
- `x1: Option<SvgLength> = .None`
- `y1: Option<SvgLength> = .None`
- `x2: Option<SvgLength> = .None`
- `y2: Option<SvgLength> = .None`
- `gradient_units: Option<SvgUnits> = .None`
- `gradient_transform: Option<Vec<SvgTransform>> = .None`
- `spread_method: Option<SvgSpread> = .None`
- `href: Option<str> = .None`

## html_dsl.SvgMarkerOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgMarkerOptions`

- `attrs: Vec<SvgAttr> = []`
- `view_box: Option<[f64; 4]> = .None`
- `preserve_aspect_ratio: Option<SvgAspect> = .None`
- `marker_width: Option<SvgLength> = .None`
- `marker_height: Option<SvgLength> = .None`
- `ref_x: Option<SvgLength> = .None`
- `ref_y: Option<SvgLength> = .None`
- `orient: Option<SvgOrient> = .None`
- `marker_units: Option<SvgMarkerUnits> = .None`

## html_dsl.SvgMarkerUnits

Choose one of the alternatives below.

`pub enum SvgMarkerUnits`

- `StrokeWidth`
- `UserSpaceOnUse`

## html_dsl.SvgMask

Choose one of the alternatives below.

`pub enum SvgMask`

- `Alpha`
- `Luminance`

## html_dsl.SvgMaskOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgMaskOptions`

- `attrs: Vec<SvgAttr> = []`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: Option<SvgLength> = .None`
- `height: Option<SvgLength> = .None`
- `mask_units: Option<SvgUnits> = .None`
- `mask_content_units: Option<SvgUnits> = .None`
- `mask_type: Option<SvgMask> = .None`

## html_dsl.SvgMatrix

Choose one of the alternatives below.

`pub enum SvgMatrix`

- `Matrix`
- `Saturate`
- `HueRotate`
- `LuminanceToAlpha`

## html_dsl.SvgMetadataOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgMetadataOptions`

- `attrs: Vec<SvgAttr> = []`

## html_dsl.SvgMorph

Choose one of the alternatives below.

`pub enum SvgMorph`

- `Erode`
- `Dilate`

## html_dsl.SvgName

Choose one of the alternatives below.

`pub enum SvgName`

- `Label(str)`
- `LabelledBy(Vec<str>)`

## html_dsl.SvgNoise

Choose one of the alternatives below.

`pub enum SvgNoise`

- `FractalNoise`
- `Turbulence`

## html_dsl.SvgOrder

Choose one of the alternatives below.

`pub enum SvgOrder`

- `Normal`
- `Fill`
- `Stroke`
- `Markers`

## html_dsl.SvgOrient

Choose one of the alternatives below.

`pub enum SvgOrient`

- `Auto`
- `AutoStartReverse`
- `Degrees(f64)`
- `Radians(f64)`
- `Gradians(f64)`
- `Turns(f64)`

## html_dsl.SvgPaint

Choose one of the alternatives below.

`pub enum SvgPaint`

- `None`
- `CurrentColor`
- `Color(SvgColor)`
- `Local(str)`

## html_dsl.SvgPath

Choose one of the alternatives below.

`pub enum SvgPath`

- `Data(str)`
- `Commands(Vec<SvgCommand>)`

## html_dsl.SvgPathOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgPathOptions`

- `attrs: Vec<SvgAttr> = []`
- `d: SvgPath`
- `path_length: Option<f64> = .None`

## html_dsl.SvgPatternOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgPatternOptions`

- `attrs: Vec<SvgAttr> = []`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: Option<SvgLength> = .None`
- `height: Option<SvgLength> = .None`
- `view_box: Option<[f64; 4]> = .None`
- `preserve_aspect_ratio: Option<SvgAspect> = .None`
- `pattern_units: Option<SvgUnits> = .None`
- `pattern_content_units: Option<SvgUnits> = .None`
- `pattern_transform: Option<Vec<SvgTransform>> = .None`
- `href: Option<str> = .None`

## html_dsl.SvgPolygonOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgPolygonOptions`

- `attrs: Vec<SvgAttr> = []`
- `points: Vec<[f64; 2]>`

## html_dsl.SvgPolylineOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgPolylineOptions`

- `attrs: Vec<SvgAttr> = []`
- `points: Vec<[f64; 2]>`

## html_dsl.SvgRadialGradientOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgRadialGradientOptions`

- `attrs: Vec<SvgAttr> = []`
- `cx: Option<SvgLength> = .None`
- `cy: Option<SvgLength> = .None`
- `r: Option<SvgLength> = .None`
- `fx: Option<SvgLength> = .None`
- `fy: Option<SvgLength> = .None`
- `fr: Option<SvgLength> = .None`
- `gradient_units: Option<SvgUnits> = .None`
- `gradient_transform: Option<Vec<SvgTransform>> = .None`
- `spread_method: Option<SvgSpread> = .None`
- `href: Option<str> = .None`

## html_dsl.SvgRectOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgRectOptions`

- `attrs: Vec<SvgAttr> = []`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: SvgLength`
- `height: SvgLength`
- `rx: Option<SvgLength> = .None`
- `ry: Option<SvgLength> = .None`

## html_dsl.SvgRule

Choose one of the alternatives below.

`pub enum SvgRule`

- `Nonzero`
- `Evenodd`

## html_dsl.SvgSpread

Choose one of the alternatives below.

`pub enum SvgSpread`

- `Pad`
- `Reflect`
- `Repeat`

## html_dsl.SvgStitch

Choose one of the alternatives below.

`pub enum SvgStitch`

- `Stitch`
- `NoStitch`

## html_dsl.SvgStopOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgStopOptions`

- `attrs: Vec<SvgAttr> = []`
- `offset: SvgLength`
- `stop_color: Option<SvgColor> = .None`
- `stop_opacity: Option<f64> = .None`

## html_dsl.SvgSwitchOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgSwitchOptions`

- `attrs: Vec<SvgAttr> = []`

## html_dsl.SvgSymbolOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgSymbolOptions`

- `attrs: Vec<SvgAttr> = []`
- `view_box: Option<[f64; 4]> = .None`
- `preserve_aspect_ratio: Option<SvgAspect> = .None`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: Option<SvgLength> = .None`
- `height: Option<SvgLength> = .None`
- `ref_x: Option<SvgLength> = .None`
- `ref_y: Option<SvgLength> = .None`

## html_dsl.SvgTextOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgTextOptions`

- `attrs: Vec<SvgAttr> = []`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `dx: Option<SvgLength> = .None`
- `dy: Option<SvgLength> = .None`
- `rotate: Option<Vec<f64>> = .None`
- `text_length: Option<SvgLength> = .None`
- `length_adjust: Option<SvgAdjust> = .None`

## html_dsl.SvgTextPathOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgTextPathOptions`

- `attrs: Vec<SvgAttr> = []`
- `href: str`
- `start_offset: Option<SvgLength> = .None`
- `text_length: Option<SvgLength> = .None`
- `length_adjust: Option<SvgAdjust> = .None`

## html_dsl.SvgTitleOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgTitleOptions`

- `attrs: Vec<SvgAttr> = []`

## html_dsl.SvgTransform

Choose one of the alternatives below.

`pub enum SvgTransform`

- `Translate(Vec<f64>)`
- `Scale(Vec<f64>)`
- `Rotate(Vec<f64>)`
- `SkewX(f64)`
- `SkewY(f64)`
- `Matrix([f64; 6])`

## html_dsl.SvgTspanOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgTspanOptions`

- `attrs: Vec<SvgAttr> = []`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `dx: Option<SvgLength> = .None`
- `dy: Option<SvgLength> = .None`
- `rotate: Option<Vec<f64>> = .None`
- `text_length: Option<SvgLength> = .None`
- `length_adjust: Option<SvgAdjust> = .None`

## html_dsl.SvgUnits

Choose one of the alternatives below.

`pub enum SvgUnits`

- `ObjectBoundingBox`
- `UserSpaceOnUse`

## html_dsl.SvgUseOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgUseOptions`

- `attrs: Vec<SvgAttr> = []`
- `href: str`
- `x: Option<SvgLength> = .None`
- `y: Option<SvgLength> = .None`
- `width: Option<SvgLength> = .None`
- `height: Option<SvgLength> = .None`

## html_dsl.SvgVector

Choose one of the alternatives below.

`pub enum SvgVector`

- `None`
- `NonScalingStroke`

## html_dsl.SvgViewOptions

Supply the fields below. Defaults are shown when available.

`pub struct SvgViewOptions`

- `attrs: Vec<SvgAttr> = []`
- `view_box: Option<[f64; 4]> = .None`
- `preserve_aspect_ratio: Option<SvgAspect> = .None`

## html_dsl.SvgVisible

Choose one of the alternatives below.

`pub enum SvgVisible`

- `Visible`
- `Hidden`
- `Collapse`

## html_dsl.SvgWeight

Choose one of the alternatives below.

`pub enum SvgWeight`

- `Normal`
- `Bold`
- `Lighter`
- `Bolder`
