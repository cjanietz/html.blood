# HTML elements

Pass options before a trailing child callback. Text shortcuts escape their input. A void element accepts no children. Invalid context or attributes fail completion.

[Guide](../element-coverage.md) · [Tested client](../../tests/element-forms.blood.example) · [Index](README.md)

## html_dsl.Audio

Supply the fields below. Defaults are shown when available.

`pub struct Audio`

- `attrs: Attrs = Attrs {}`
- `src: Option<str> = .None`
- `controls: bool = false`
- `preload: Option<Preload> = .None`
- `muted: bool = false`
- `r#loop: bool = false`
- `autoplay: bool = false`

## html_dsl.Builder.abbr

Render `<abbr>`.

`pub fn Builder.abbr(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.abbr_block

Render `<abbr>`.

`pub fn Builder.abbr_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.address

Render `<address>`.

`pub fn Builder.address(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.article

Render `<article>`.

`pub fn Builder.article(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.aside

Render `<aside>`.

`pub fn Builder.aside(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.audio

Render `<audio>`.

`pub fn Builder.audio(mut h: Builder, options: Audio = Audio {}, body: (mut Builder) -> ())`

## html_dsl.Builder.b

Render `<b>`.

`pub fn Builder.b(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.b_block

Render `<b>`.

`pub fn Builder.b_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.bdi

Render `<bdi>`.

`pub fn Builder.bdi(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.bdi_block

Render `<bdi>`.

`pub fn Builder.bdi_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.bdo

Render `<bdo>`.

`pub fn Builder.bdo(mut h: Builder, direction: Direction, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.bdo_block

Render `<bdo>`.

`pub fn Builder.bdo_block(mut h: Builder, direction: Direction, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.blockquote

Render `<blockquote>`.

`pub fn Builder.blockquote(mut h: Builder, options: Quotation = Quotation {}, body: (mut Builder) -> ())`

## html_dsl.Builder.body

Render `<body>`.

`pub fn Builder.body(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.br

Render `<br>`.

`pub fn Builder.br(mut h: Builder, attrs: Attrs = Attrs {})`

## html_dsl.Builder.canvas

Render `<canvas>`.

`pub fn Builder.canvas(mut h: Builder, options: Canvas = Canvas {}, body: (mut Builder) -> ())`

## html_dsl.Builder.caption

Render `<caption>`.

`pub fn Builder.caption(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.caption_block

Render `<caption>`.

`pub fn Builder.caption_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.cite

Render `<cite>`.

`pub fn Builder.cite(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.cite_block

Render `<cite>`.

`pub fn Builder.cite_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.code

Render `<code>`.

`pub fn Builder.code(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.code_block

Render `<code>`.

`pub fn Builder.code_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.col

Render `<col>`.

`pub fn Builder.col(mut h: Builder, options: Column = Column {})`

## html_dsl.Builder.colgroup

Render `<colgroup>`.

`pub fn Builder.colgroup(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.colgroup_span

Render `<colgroup>`.

`pub fn Builder.colgroup_span(mut h: Builder, span: u64, attrs: Attrs = Attrs {})`

## html_dsl.Builder.data

Render `<data>`.

`pub fn Builder.data(mut h: Builder, value: str, label: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.data_block

Render `<data>`.

`pub fn Builder.data_block(mut h: Builder, value: str, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.datalist

Render `<datalist>`.

`pub fn Builder.datalist(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.dd

Render `<dd>`.

`pub fn Builder.dd(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.dd_block

Render `<dd>`.

`pub fn Builder.dd_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.del

Render `<del>`.

`pub fn Builder.del(mut h: Builder, value: str, options: Edit = Edit {})`

## html_dsl.Builder.del_block

Render `<del>`.

`pub fn Builder.del_block(mut h: Builder, options: Edit = Edit {}, body: (mut Builder) -> ())`

## html_dsl.Builder.details

Render `<details>`.

`pub fn Builder.details(mut h: Builder, options: Details = Details {}, body: (mut Builder) -> ())`

## html_dsl.Builder.dfn

Render `<dfn>`.

`pub fn Builder.dfn(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.dfn_block

Render `<dfn>`.

`pub fn Builder.dfn_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.dialog

Render `<dialog>`.

`pub fn Builder.dialog(mut h: Builder, options: Dialog = Dialog {}, body: (mut Builder) -> ())`

## html_dsl.Builder.div

Render `<div>`.

`pub fn Builder.div(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.dl

Render `<dl>`.

`pub fn Builder.dl(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.dt

Render `<dt>`.

`pub fn Builder.dt(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.dt_block

Render `<dt>`.

`pub fn Builder.dt_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.em

Render `<em>`.

`pub fn Builder.em(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.em_block

Render `<em>`.

`pub fn Builder.em_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.figcaption

Render `<figcaption>`.

`pub fn Builder.figcaption(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.figcaption_block

Render `<figcaption>`.

`pub fn Builder.figcaption_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.figure

Render `<figure>`.

`pub fn Builder.figure(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.footer

Render `<footer>`.

`pub fn Builder.footer(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.h1

Render `<h1>`.

`pub fn Builder.h1(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.h1_block

Render `<h1>`.

`pub fn Builder.h1_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.h2

Render `<h2>`.

`pub fn Builder.h2(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.h2_block

Render `<h2>`.

`pub fn Builder.h2_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.h3

Render `<h3>`.

`pub fn Builder.h3(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.h3_block

Render `<h3>`.

`pub fn Builder.h3_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.h4

Render `<h4>`.

`pub fn Builder.h4(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.h4_block

Render `<h4>`.

`pub fn Builder.h4_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.h5

Render `<h5>`.

`pub fn Builder.h5(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.h5_block

Render `<h5>`.

`pub fn Builder.h5_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.h6

Render `<h6>`.

`pub fn Builder.h6(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.h6_block

Render `<h6>`.

`pub fn Builder.h6_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.head

Render `<head>`.

`pub fn Builder.head(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.header

Render `<header>`.

`pub fn Builder.header(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.hgroup

Render `<hgroup>`.

`pub fn Builder.hgroup(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.hr

Render `<hr>`.

`pub fn Builder.hr(mut h: Builder, attrs: Attrs = Attrs {})`

## html_dsl.Builder.i

Render `<i>`.

`pub fn Builder.i(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.i_block

Render `<i>`.

`pub fn Builder.i_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.image

Render `<img>`.

`pub fn Builder.image(mut h: Builder, image: Image)`

## html_dsl.Builder.ins

Render `<ins>`.

`pub fn Builder.ins(mut h: Builder, value: str, options: Edit = Edit {})`

## html_dsl.Builder.ins_block

Render `<ins>`.

`pub fn Builder.ins_block(mut h: Builder, options: Edit = Edit {}, body: (mut Builder) -> ())`

## html_dsl.Builder.kbd

Render `<kbd>`.

`pub fn Builder.kbd(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.kbd_block

Render `<kbd>`.

`pub fn Builder.kbd_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.legend

Render `<legend>`.

`pub fn Builder.legend(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.legend_block

Render `<legend>`.

`pub fn Builder.legend_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.li

Render `<li>`.

`pub fn Builder.li(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.li_text

Render `<li>`.

`pub fn Builder.li_text(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.li_text_with

Render `<li>`.

`pub fn Builder.li_text_with(mut h: Builder, value: str, options: ListItem)`

## html_dsl.Builder.li_with

Render `<li>`.

`pub fn Builder.li_with(mut h: Builder, options: ListItem, body: (mut Builder) -> ())`

## html_dsl.Builder.link

Render `<a>`.

`pub fn Builder.link(mut h: Builder, link: Link, label: str)`

## html_dsl.Builder.link_block

Render `<a>`.

`pub fn Builder.link_block(mut h: Builder, link: Link, body: (mut Builder) -> ())`

## html_dsl.Builder.link_resource

Render `<link>`.

`pub fn Builder.link_resource(mut h: Builder, resource: Resource)`

## html_dsl.Builder.main_block

Render `<main>`.

`pub fn Builder.main_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.mark

Render `<mark>`.

`pub fn Builder.mark(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.mark_block

Render `<mark>`.

`pub fn Builder.mark_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.menu

Render `<menu>`.

`pub fn Builder.menu(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.meta

Render `<meta>`.

`pub fn Builder.meta(mut h: Builder, meta: Meta)`

## html_dsl.Builder.meta_charset

Render `<meta>`.

`pub fn Builder.meta_charset(mut h: Builder, charset: str)`

## html_dsl.Builder.meter

Render `<meter>`.

`pub fn Builder.meter(mut h: Builder, options: Meter, fallback: str = "")`

## html_dsl.Builder.nav

Render `<nav>`.

`pub fn Builder.nav(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.ol

Render `<ol>`.

`pub fn Builder.ol(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.ol_with

Render `<ol>`.

`pub fn Builder.ol_with(mut h: Builder, options: OrderedList, body: (mut Builder) -> ())`

## html_dsl.Builder.output

Render `<output>`.

`pub fn Builder.output(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.output_block

Render `<output>`.

`pub fn Builder.output_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.p

Render `<p>`.

`pub fn Builder.p(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.p_block

Render `<p>`.

`pub fn Builder.p_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.pre

Render `<pre>`.

`pub fn Builder.pre(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.pre_block

Render `<pre>`.

`pub fn Builder.pre_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.progress

Render `<progress>`.

`pub fn Builder.progress(mut h: Builder, options: Progress = Progress {}, fallback: str = "")`

## html_dsl.Builder.q

Render `<q>`.

`pub fn Builder.q(mut h: Builder, value: str, options: Quotation = Quotation {})`

## html_dsl.Builder.q_block

Render `<q>`.

`pub fn Builder.q_block(mut h: Builder, options: Quotation = Quotation {}, body: (mut Builder) -> ())`

## html_dsl.Builder.rp

Render `<rp>`.

`pub fn Builder.rp(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.rp_block

Render `<rp>`.

`pub fn Builder.rp_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.rt

Render `<rt>`.

`pub fn Builder.rt(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.rt_block

Render `<rt>`.

`pub fn Builder.rt_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.ruby

Render `<ruby>`.

`pub fn Builder.ruby(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.s

Render `<s>`.

`pub fn Builder.s(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.s_block

Render `<s>`.

`pub fn Builder.s_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.samp

Render `<samp>`.

`pub fn Builder.samp(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.samp_block

Render `<samp>`.

`pub fn Builder.samp_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.search

Render `<search>`.

`pub fn Builder.search(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.section

Render `<section>`.

`pub fn Builder.section(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.slot

Render `<slot>`.

`pub fn Builder.slot(mut h: Builder, options: Slot = Slot {}, body: (mut Builder) -> ())`

## html_dsl.Builder.small

Render `<small>`.

`pub fn Builder.small(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.small_block

Render `<small>`.

`pub fn Builder.small_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.source

Render `<source>`.

`pub fn Builder.source(mut h: Builder, options: Source)`

## html_dsl.Builder.span

Render `<span>`.

`pub fn Builder.span(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.span_block

Render `<span>`.

`pub fn Builder.span_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.strong

Render `<strong>`.

`pub fn Builder.strong(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.strong_block

Render `<strong>`.

`pub fn Builder.strong_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.sub

Render `<sub>`.

`pub fn Builder.sub(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.sub_block

Render `<sub>`.

`pub fn Builder.sub_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.summary

Render `<summary>`.

`pub fn Builder.summary(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.summary_block

Render `<summary>`.

`pub fn Builder.summary_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.sup

Render `<sup>`.

`pub fn Builder.sup(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.sup_block

Render `<sup>`.

`pub fn Builder.sup_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.table

Render `<table>`.

`pub fn Builder.table(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.tbody

Render `<tbody>`.

`pub fn Builder.tbody(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.td

Render `<td>`.

`pub fn Builder.td(mut h: Builder, value: str, options: Cell = Cell {})`

## html_dsl.Builder.td_block

Render `<td>`.

`pub fn Builder.td_block(mut h: Builder, options: Cell = Cell {}, body: (mut Builder) -> ())`

## html_dsl.Builder.template

Render `<template>`.

`pub fn Builder.template(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.textarea

Render `<textarea>`.

`pub fn Builder.textarea(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.tfoot

Render `<tfoot>`.

`pub fn Builder.tfoot(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.th

Render `<th>`.

`pub fn Builder.th(mut h: Builder, value: str, options: HeaderCell = HeaderCell {})`

## html_dsl.Builder.th_block

Render `<th>`.

`pub fn Builder.th_block(mut h: Builder, options: HeaderCell = HeaderCell {}, body: (mut Builder) -> ())`

## html_dsl.Builder.thead

Render `<thead>`.

`pub fn Builder.thead(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.time

Render `<time>`.

`pub fn Builder.time(mut h: Builder, value: str, options: Time = Time {})`

## html_dsl.Builder.time_block

Render `<time>`.

`pub fn Builder.time_block(mut h: Builder, options: Time = Time {}, body: (mut Builder) -> ())`

## html_dsl.Builder.title

Render `<title>`.

`pub fn Builder.title(mut h: Builder, value: str)`

## html_dsl.Builder.tr

Render `<tr>`.

`pub fn Builder.tr(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.track

Render `<track>`.

`pub fn Builder.track(mut h: Builder, options: Track)`

## html_dsl.Builder.u

Render `<u>`.

`pub fn Builder.u(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.u_block

Render `<u>`.

`pub fn Builder.u_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.ul

Render `<ul>`.

`pub fn Builder.ul(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.var

Render `<var>`.

`pub fn Builder.var(mut h: Builder, value: str, attrs: Attrs = Attrs {})`

## html_dsl.Builder.var_block

Render `<var>`.

`pub fn Builder.var_block(mut h: Builder, attrs: Attrs = Attrs {}, body: (mut Builder) -> ())`

## html_dsl.Builder.video

Render `<video>`.

`pub fn Builder.video(mut h: Builder, options: Video = Video {}, body: (mut Builder) -> ())`

## html_dsl.Builder.wbr

Render `<wbr>`.

`pub fn Builder.wbr(mut h: Builder, attrs: Attrs = Attrs {})`

## html_dsl.Canvas

Supply the fields below. Defaults are shown when available.

`pub struct Canvas`

- `attrs: Attrs = Attrs {}`
- `width: Option<u64> = .None`
- `height: Option<u64> = .None`

## html_dsl.Cell

Supply the fields below. Defaults are shown when available.

`pub struct Cell`

- `attrs: Attrs = Attrs {}`
- `colspan: Option<u64> = .None`
- `rowspan: Option<u64> = .None`
- `headers: Option<Vec<str>> = .None`

## html_dsl.Column

Supply the fields below. Defaults are shown when available.

`pub struct Column`

- `attrs: Attrs = Attrs {}`
- `span: Option<u64> = .None`

## html_dsl.CrossOrigin

Choose one of the alternatives below.

`pub enum CrossOrigin`

- `Anonymous`
- `UseCredentials`

## html_dsl.Decoding

Choose one of the alternatives below.

`pub enum Decoding`

- `Sync`
- `Async`
- `Auto`

## html_dsl.Details

Supply the fields below. Defaults are shown when available.

`pub struct Details`

- `attrs: Attrs = Attrs {}`
- `name: Option<str> = .None`
- `open: bool = false`

## html_dsl.Dialog

Supply the fields below. Defaults are shown when available.

`pub struct Dialog`

- `attrs: Attrs = Attrs {}`
- `open: bool = false`

## html_dsl.Direction

Choose one of the alternatives below.

`pub enum Direction`

- `Ltr`
- `Rtl`

## html_dsl.Download

Choose one of the alternatives below.

`pub enum Download`

- `Bare`
- `File(str)`

## html_dsl.Edit

Supply the fields below. Defaults are shown when available.

`pub struct Edit`

- `attrs: Attrs = Attrs {}`
- `cite: Option<str> = .None`
- `datetime: Option<str> = .None`

## html_dsl.ExternalScript

Supply the fields below. Defaults are shown when available.

`pub struct ExternalScript`

- `src: str`
- `integrity: Option<str> = .None`
- `crossorigin: Option<CrossOrigin> = .None`
- `nonce: Option<str> = .None`
- `deferred: bool = false`
- `asynchronous: bool = false`

## html_dsl.FetchPriority

Choose one of the alternatives below.

`pub enum FetchPriority`

- `High`
- `Low`
- `Auto`

## html_dsl.HeaderCell

Supply the fields below. Defaults are shown when available.

`pub struct HeaderCell`

- `attrs: Attrs = Attrs {}`
- `scope: Option<Scope> = .None`
- `colspan: Option<u64> = .None`
- `rowspan: Option<u64> = .None`
- `headers: Option<Vec<str>> = .None`
- `abbr: Option<str> = .None`

## html_dsl.Image

Supply the fields below. Defaults are shown when available.

`pub struct Image`

- `src: str`
- `alt: str`
- `attrs: Attrs = Attrs {}`
- `width: Option<u64> = .None`
- `height: Option<u64> = .None`
- `loading: Option<Loading> = .None`
- `decoding: Option<Decoding> = .None`
- `fetchpriority: Option<FetchPriority> = .None`

## html_dsl.Link

Supply the fields below. Defaults are shown when available.

`pub struct Link`

- `href: str`
- `attrs: Attrs = Attrs {}`
- `target: Option<Target> = .None`
- `rel: Option<Vec<str>> = .None`
- `download: Option<Download> = .None`
- `hreflang: Option<str> = .None`
- `referrerpolicy: Option<ReferrerPolicy> = .None`

## html_dsl.ListItem

Supply the fields below. Defaults are shown when available.

`pub struct ListItem`

- `attrs: Attrs = Attrs {}`
- `value: Option<i64> = .None`

## html_dsl.Loading

Choose one of the alternatives below.

`pub enum Loading`

- `Eager`
- `Lazy`

## html_dsl.Meta

Supply the fields below. Defaults are shown when available.

`pub struct Meta`

- `name: str`
- `content: str`

## html_dsl.Meter

Supply the fields below. Defaults are shown when available.

`pub struct Meter`

- `value: i64`
- `attrs: Attrs = Attrs {}`
- `min: Option<i64> = .None`
- `max: Option<i64> = .None`
- `low: Option<i64> = .None`
- `high: Option<i64> = .None`
- `optimum: Option<i64> = .None`

## html_dsl.Numbering

Choose one of the alternatives below.

`pub enum Numbering`

- `Decimal`
- `LowerAlpha`
- `UpperAlpha`
- `LowerRoman`
- `UpperRoman`

## html_dsl.OrderedList

Supply the fields below. Defaults are shown when available.

`pub struct OrderedList`

- `attrs: Attrs = Attrs {}`
- `start: Option<i64> = .None`
- `reversed: bool = false`
- `numbering: Option<Numbering> = .None`

## html_dsl.Preload

Choose one of the alternatives below.

`pub enum Preload`

- `None`
- `Metadata`
- `Auto`

## html_dsl.Progress

Supply the fields below. Defaults are shown when available.

`pub struct Progress`

- `attrs: Attrs = Attrs {}`
- `value: Option<u64> = .None`
- `max: Option<u64> = .None`

## html_dsl.Quotation

Supply the fields below. Defaults are shown when available.

`pub struct Quotation`

- `attrs: Attrs = Attrs {}`
- `cite: Option<str> = .None`

## html_dsl.ReferrerPolicy

Choose one of the alternatives below.

`pub enum ReferrerPolicy`

- `NoReferrer`
- `NoReferrerWhenDowngrade`
- `Origin`
- `OriginWhenCrossOrigin`
- `SameOrigin`
- `StrictOrigin`
- `StrictOriginWhenCrossOrigin`
- `UnsafeUrl`

## html_dsl.Resource

Supply the fields below. Defaults are shown when available.

`pub struct Resource`

- `rel: str`
- `href: str`
- `media: Option<str> = .None`
- `type: Option<str> = .None`
- `crossorigin: Option<CrossOrigin> = .None`
- `integrity: Option<str> = .None`
- `referrerpolicy: Option<ReferrerPolicy> = .None`

## html_dsl.Scope

Choose one of the alternatives below.

`pub enum Scope`

- `Row`
- `Col`
- `RowGroup`
- `ColGroup`

## html_dsl.Slot

Supply the fields below. Defaults are shown when available.

`pub struct Slot`

- `attrs: Attrs = Attrs {}`
- `name: Option<str> = .None`

## html_dsl.Source

Supply the fields below. Defaults are shown when available.

`pub struct Source`

- `src: str`
- `type: Option<str> = .None`
- `attrs: Attrs = Attrs {}`

## html_dsl.Target

Choose one of the alternatives below.

`pub enum Target`

- `Current`
- `Blank`
- `Parent`
- `Top`

## html_dsl.Time

Supply the fields below. Defaults are shown when available.

`pub struct Time`

- `attrs: Attrs = Attrs {}`
- `datetime: Option<str> = .None`

## html_dsl.Track

Supply the fields below. Defaults are shown when available.

`pub struct Track`

- `src: str`
- `kind: TrackKind`
- `srclang: Option<str> = .None`
- `label: Option<str> = .None`
- `default: bool = false`
- `attrs: Attrs = Attrs {}`

## html_dsl.TrackKind

Choose one of the alternatives below.

`pub enum TrackKind`

- `Subtitles`
- `Captions`
- `Descriptions`
- `Chapters`
- `Metadata`

## html_dsl.Video

Supply the fields below. Defaults are shown when available.

`pub struct Video`

- `attrs: Attrs = Attrs {}`
- `src: Option<str> = .None`
- `poster: Option<str> = .None`
- `controls: bool = false`
- `preload: Option<Preload> = .None`
- `muted: bool = false`
- `r#loop: bool = false`
- `autoplay: bool = false`
- `width: Option<u64> = .None`
- `height: Option<u64> = .None`
- `playsinline: bool = false`
