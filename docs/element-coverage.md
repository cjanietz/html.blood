# HTML element coverage

The [pinned inventory](../tools/README.md) contains 113 HTML names. The original 40 include the automatic root. M4 adds 62 names. M9 adds external script only. Four are deferred and six are restricted.

Supported names: 103. Public call forms: 159. These counts measure API coverage, not source coverage.

See [call conventions](elements.md), [attribute order](attributes.md) and [security](security.md). Each supported row has a case keyed by tag in [the external fixture](../tests/element-forms.blood.example).

| HTML | Status | Calls or reason | Children | Options | Required fields |
| --- | --- | --- | --- | --- | --- |
| a | supported | `link`, `link_block` | text or callback | Link | href |
| abbr | supported | `abbr`, `abbr_block` | text or callback | Attrs | - |
| address | supported | `address` | callback | Attrs | - |
| area | deferred | Needs typed image-map geometry and navigation | - | - | - |
| article | supported | `article` | callback | Attrs | - |
| aside | supported | `aside` | callback | Attrs | - |
| audio | supported | `audio` | callback | Audio | - |
| b | supported | `b`, `b_block` | text or callback | Attrs | - |
| base | restricted | Changes document-wide URL resolution | - | - | - |
| bdi | supported | `bdi`, `bdi_block` | text or callback | Attrs | - |
| bdo | supported | `bdo`, `bdo_block` | text or callback | Direction + Attrs | direction |
| blockquote | supported | `blockquote` | callback | Quotation | - |
| body | supported | `body` | callback | Attrs | - |
| br | supported | `br` | none | Attrs | - |
| button | supported | `button`, `button_block` | text or callback | Button | - |
| canvas | supported | `canvas` | callback | Canvas | - |
| caption | supported | `caption`, `caption_block` | text or callback | Attrs | - |
| cite | supported | `cite`, `cite_block` | text or callback | Attrs | - |
| code | supported | `code`, `code_block` | text or callback | Attrs | - |
| col | supported | `col` | none | Column | - |
| colgroup | supported | `colgroup`, `colgroup_span` | callback or span only | Attrs or span + Attrs | - |
| data | supported | `data`, `data_block` | text or callback | value + Attrs | value |
| datalist | supported | `datalist` | callback | Attrs | - |
| dd | supported | `dd`, `dd_block` | text or callback | Attrs | - |
| del | supported | `del`, `del_block` | text or callback | Edit | - |
| details | supported | `details` | callback | Details | - |
| dfn | supported | `dfn`, `dfn_block` | text or callback | Attrs | - |
| dialog | supported | `dialog` | callback | Dialog | - |
| div | supported | `div` | callback | Attrs | - |
| dl | supported | `dl` | callback | Attrs | - |
| dt | supported | `dt`, `dt_block` | text or callback | Attrs | - |
| em | supported | `em`, `em_block` | text or callback | Attrs | - |
| embed | restricted | Embedded resource policy required | - | - | - |
| fieldset | supported | `fieldset` | callback | Fieldset | - |
| figcaption | supported | `figcaption`, `figcaption_block` | text or callback | Attrs | - |
| figure | supported | `figure` | callback | Attrs | - |
| footer | supported | `footer` | callback | Attrs | - |
| form | supported | `form` | callback | Form | - |
| h1 | supported | `h1`, `h1_block` | text or callback | Attrs | - |
| h2 | supported | `h2`, `h2_block` | text or callback | Attrs | - |
| h3 | supported | `h3`, `h3_block` | text or callback | Attrs | - |
| h4 | supported | `h4`, `h4_block` | text or callback | Attrs | - |
| h5 | supported | `h5`, `h5_block` | text or callback | Attrs | - |
| h6 | supported | `h6`, `h6_block` | text or callback | Attrs | - |
| head | supported | `head` | callback | Attrs | - |
| header | supported | `header` | callback | Attrs | - |
| hgroup | supported | `hgroup` | callback | Attrs | - |
| hr | supported | `hr` | none | Attrs | - |
| html | supported | `document`, `document_with` | callback | document | - |
| i | supported | `i`, `i_block` | text or callback | Attrs | - |
| iframe | restricted | Nested documents need sandbox and srcdoc policies | - | - | - |
| img | supported | `image` | none | Image | src, alt |
| input | supported | `input` | none | Input | id, kind |
| ins | supported | `ins`, `ins_block` | text or callback | Edit | - |
| kbd | supported | `kbd`, `kbd_block` | text or callback | Attrs | - |
| label | supported | `label` | literal | Attrs | target |
| legend | supported | `legend`, `legend_block` | text or callback | Attrs | - |
| li | supported | `li`, `li_text`, `li_with`, `li_text_with` | text or callback | Attrs or ListItem | - |
| link | supported | `link_resource` | none | Resource | rel, href |
| main | supported | `main_block` | callback | Attrs | - |
| map | deferred | Needs coordinated image-map references | - | - | - |
| mark | supported | `mark`, `mark_block` | text or callback | Attrs | - |
| menu | supported | `menu` | callback | Attrs | - |
| meta | supported | `meta_charset`, `meta` | none | Meta or charset | charset or name, content |
| meter | supported | `meter` | fallback text | Meter | value |
| nav | supported | `nav` | callback | Attrs | - |
| noscript | restricted | Parsing depends on scripting state | - | - | - |
| object | restricted | External document and resource policy required | - | - | - |
| ol | supported | `ol`, `ol_with` | callback | Attrs or OrderedList | - |
| optgroup | supported | `optgroup` | callback | OptGroup | label |
| option | supported | `option` | literal | Choice | - |
| output | supported | `output`, `output_block`, `output_with`, `output_block_with` | text or callback | Attrs or Output | - |
| p | supported | `p`, `p_block` | text or callback | Attrs | - |
| picture | deferred | Needs responsive source list validation | - | - | - |
| pre | supported | `pre`, `pre_block` | text or callback | Attrs | - |
| progress | supported | `progress` | fallback text | Progress | - |
| q | supported | `q`, `q_block` | text or callback | Quotation | - |
| rp | supported | `rp`, `rp_block` | text or callback | Attrs | - |
| rt | supported | `rt`, `rt_block` | text or callback | Attrs | - |
| ruby | supported | `ruby` | callback | Attrs | - |
| s | supported | `s`, `s_block` | text or callback | Attrs | - |
| samp | supported | `samp`, `samp_block` | text or callback | Attrs | - |
| script | supported | `external_script` | external only | ExternalScript | src |
| search | supported | `search` | callback | Attrs | - |
| section | supported | `section` | callback | Attrs | - |
| select | supported | `select` | callback | Select | - |
| selectedcontent | deferred | Needs customizable select semantics | - | - | - |
| slot | supported | `slot` | callback | Slot | - |
| small | supported | `small`, `small_block` | text or callback | Attrs | - |
| source | supported | `source` | none | Source | src |
| span | supported | `span`, `span_block` | text or callback | Attrs | - |
| strong | supported | `strong`, `strong_block` | text or callback | Attrs | - |
| style | restricted | CSS and raw text require a dedicated policy | - | - | - |
| sub | supported | `sub`, `sub_block` | text or callback | Attrs | - |
| summary | supported | `summary`, `summary_block` | text or callback | Attrs | - |
| sup | supported | `sup`, `sup_block` | text or callback | Attrs | - |
| table | supported | `table` | callback | Attrs | - |
| tbody | supported | `tbody` | callback | Attrs | - |
| td | supported | `td`, `td_block` | text or callback | Cell | - |
| template | supported | `template` | callback | Attrs | - |
| textarea | supported | `textarea`, `textarea_with` | literal | Attrs or Textarea | - |
| tfoot | supported | `tfoot` | callback | Attrs | - |
| th | supported | `th`, `th_block` | text or callback | HeaderCell | - |
| thead | supported | `thead` | callback | Attrs | - |
| time | supported | `time`, `time_block` | text or callback | Time | - |
| title | supported | `title` | literal | text | - |
| tr | supported | `tr` | callback | Attrs | - |
| track | supported | `track` | none | Track | src, kind |
| u | supported | `u`, `u_block` | text or callback | Attrs | - |
| ul | supported | `ul` | callback | Attrs | - |
| var | supported | `var`, `var_block` | text or callback | Attrs | - |
| video | supported | `video` | callback | Video | - |
| wbr | supported | `wbr` | none | Attrs | - |
