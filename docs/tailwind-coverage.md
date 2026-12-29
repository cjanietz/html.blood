# Tailwind utility coverage

The companion uses the Tailwind CSS v4.1.18 default theme. The table describes the typed families defined in the catalog. See the [utility definitions](../tools/tailwind_catalog.py) for exact method names, tokens, and class spellings.

| Family | Typed utilities |
| --- | --- |
| Layout | Display, aspect ratio, columns, page and column breaks, box sizing and decoration, float and clear, isolation, object fit and position, overflow and overscroll, visibility, and container markers |
| Flexbox and grid | Direction, wrapping, basis, grow and shrink, order, templates, auto flow and tracks, row and column placement, gaps, and alignment |
| Spacing | Padding, margin, and inter-child spacing with physical and logical axes and side overrides |
| Sizing | Width and height, minimums and maximums, paired size, fractions, intrinsic sizes, viewport sizes, and checked arbitrary lengths |
| Typography | Family, size and line height, weight, tracking, alignment, transform, style, decoration, whitespace, wrapping, word breaks, overflow, vertical alignment, list markers, and indentation |
| Colors | Default OKLCH palette with opacity, backgrounds, text, decoration, outlines, accents, and caret colors |
| Borders and radius | Border widths and colors, styles, corner and side radii, and outlines |
| Shadows and rings | Elevation, ring width and color, and ring offsets |
| Positioning | Position, inset and directional offsets, and z-index |
| Transitions and transforms | Transition properties, duration, delay and easing, rotation, scaling, skew, translation, and transform origin |
| Interactivity | Cursor, selection, pointer events, appearance, resizing, scroll behavior, touch action, and visually hidden text |
| SVG | Fill, stroke, color opacity, and stroke width |

Scoped modifiers cover viewport and container sizes, pseudo-classes, pseudo-elements, dark mode, group and peer states, ARIA and data attributes, reduced motion, orientation, and print.

The [catalog tooling guide](../tools/README.md#tailwind-catalog) covers the pinned source and refresh workflow. Check the catalog and generated files offline with `python3 -B tools/tailwind.py`.
