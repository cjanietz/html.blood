"""Chromium qualification of the native loopback example and compiled probes."""
from contextlib import contextmanager
import hashlib
from pathlib import Path
import sys
import time
from urllib.parse import parse_qs, urlsplit

from playwright.sync_api import expect, sync_playwright

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "http"))
from loopback import run


@contextmanager
def session(browser, base, js=True):
    context = browser.new_context(java_script_enabled=js, service_workers="block")
    try:
        page = context.new_page()
        page.set_default_timeout(6000)
        page.set_default_navigation_timeout(8000)
        outside, errors = [], []

        def local(route):
            if route.request.url.startswith(base + "/"):
                route.continue_()
            else:
                outside.append(route.request.url)
                route.abort()

        context.route("**/*", local)
        page.on("pageerror", lambda error: errors.append(str(error)))
        yield page
        assert not outside and not errors, (outside, errors)
    finally:
        context.close()


def integrity(page, base):
    def corrupt(route):
        response = route.fetch(timeout=4000)
        bad = response.body().replace(b"sha384-2Oat", b"sha384-AAAA")
        assert bad != response.body()
        route.fulfill(response=response, body=bad)

    page.route(base + "/tasks", corrupt)
    with page.expect_response("**/htmx.min.js") as asset:
        page.goto(base + "/tasks")
    assert hashlib.sha256(asset.value.body()).digest() == hashlib.sha256(Path("htmx.min.js").read_bytes()).digest()
    assert page.evaluate("typeof window.htmx") == "undefined"


def tasks(page, base, js):
    page.goto(base + "/tasks")
    if js:
        assert page.evaluate("htmx.version") == "2.0.11"
        assert not page.evaluate("htmx.config.allowEval || htmx.config.allowScriptTags")
    expect(page.locator("#busy")).to_be_hidden()
    query = page.locator("#query")
    query.fill("tea")
    if not js:
        query.press("Enter")
    expect(page.locator("#tasks li")).to_have_count(1)
    expect(page.locator("#tasks li span")).to_have_text(["Buy tea"])
    if js:
        with page.expect_request(lambda r: r.headers.get("hx-boosted") == "true"):
            page.get_by_text("All tasks").click()
    else:
        page.get_by_text("All tasks").press("Enter")
    expect(page.locator("#tasks li")).to_have_count(2)
    if js:
        page.wait_for_function("!document.querySelector('.htmx-settling,.htmx-swapping,.htmx-request')")
        with page.expect_request(lambda r: "page=2" in r.url) as next_page:
            page.get_by_text("Next", exact=True).press("Enter")
        assert next_page.value.headers.get("hx-request") == "true"
    else:
        page.get_by_text("Next", exact=True).press("Enter")
    expect(page.locator("#tasks li span")).to_have_text(["Read a book"])
    assert "page=2" in page.url
    copied = page.context.new_page()
    try:
        copied.goto(page.url, timeout=6000)
        expect(copied.locator("h1")).to_have_text("Task list")
        expect(copied.locator("#tasks li span")).to_have_text(["Read a book"])
    finally:
        copied.close()
    if js:
        page.evaluate("sessionStorage.clear()")
        with page.expect_request(lambda r: r.headers.get("hx-history-restore-request") == "true") as restore:
            page.go_back()
        assert "hx-request" not in restore.value.headers
    else:
        page.go_back()
    expect(page.locator("#tasks li")).to_have_count(2)

    def submit(label, endpoint, code=200):
        if js:
            page.wait_for_function("!document.querySelector('.htmx-settling,.htmx-swapping,.htmx-request')")
        button = page.get_by_role("button", name=label, exact=True).first
        with page.expect_response(lambda r: urlsplit(r.url).path == endpoint) as response:
            button.press("Enter")
        r = response.value
        assert r.status == (code if js or code == 422 else 303), (r.url, r.status)
        assert r.request.method == "POST" and ("hx-request" in r.request.headers) == js
        data = parse_qs(r.request.post_data or "")
        assert data.get("csrf")
        if not js:
            page.wait_for_load_state()
            expect(page.locator("h1")).to_have_text("Task list")
        return data

    submit("Add", "/create", 422)
    expect(page.get_by_role("alert")).to_be_visible()
    expect(page.locator("#title-0")).to_have_attribute("aria-invalid", "true")
    title = '<img src=x hx-on:click="bad()"> & 茶'
    page.locator("#title-0").fill(title)
    if js:
        page.evaluate("""() => {
            window.changes = []
            new MutationObserver(records => records.forEach(r => r.addedNodes.forEach(n => {
                if (['count', 'notice', 'tasks'].includes(n.id)) changes.push(n.id)
            }))).observe(document.body, {childList:true, subtree:true})
        }""")
    assert submit("Add", "/create")["title"] == [title]
    expect(page.locator("#tasks li span").first).to_have_text(title)
    expect(page.locator("img")).to_have_count(0)
    expect(page.locator("#count")).to_have_text("0 of 4 complete")
    if js:
        expect(page.locator("#notice")).to_have_text("Tasks updated")
        assert sorted(page.evaluate("changes")) == ["count", "notice", "tasks"]
    page.locator("#tasks li input[name=title]").first.fill("Edited")
    submit("Save", "/edit")
    expect(page.locator("#tasks li span").first).to_have_text("Edited")
    submit("Complete", "/toggle")
    expect(page.locator("#count")).to_have_text("1 of 4 complete")
    submit("Delete", "/delete")
    expect(page.locator("#count")).to_have_text("0 of 3 complete")
    expect(page.get_by_text("Edited")).to_have_count(0)
    page.reload()
    expect(page.locator("#tasks li span").first).to_have_text("Buy tea")


def upload(page):
    page.locator("#file").set_input_files({"name": "sample.txt", "mimeType": "text/plain", "buffer": b"A & tea"})
    with page.expect_response("**/upload") as result:
        page.get_by_text("Send").press("Enter")
    assert result.value.status == 200 and result.value.request.method == "POST"
    expect(page.get_by_text("Upload received")).to_be_visible()


def examples(page, base):
    def load(name, wrapper="div", extra=""):
        page.goto(base + "/tasks")
        page.evaluate("""async ([name, tag, extra]) => {
            const response = await fetch('/example/' + name)
            if (!response.ok) throw Error(name)
            document.body.innerHTML = extra
            const box = document.createElement(tag)
            box.id = 'fixture'
            box.innerHTML = await response.text()
            document.body.append(box)
            htmx.process(box)
        }""", [name, wrapper, extra])

    load("basic")
    page.locator("#reload").click()
    expect(page.locator("#reload #tasks")).to_have_count(1)
    load("pagination", extra='<section id="tasks"></section>')
    page.get_by_text("Next").click()
    expect(page.locator("#tasks li span")).to_have_text(["Read a book"])
    load("load-more", extra='<ul id="items"><li>First</li></ul>')
    page.get_by_text("More").click()
    expect(page.locator("#items li")).to_have_text(["First", "Next item"])
    load("polling")
    with page.expect_request("**/count", timeout=8000):
        expect(page.locator("#fixture")).to_have_text("3", timeout=8000)
    load("form")
    upload(page)
    load("validation")
    expect(page.locator("#pw")).to_have_value("")
    expect(page.locator("#error")).to_have_text("A&B <bad>")
    load("inline-edit", "li")
    assert page.locator("#edit").input_value() == "A&B"
    with page.expect_request("**/tasks/1") as edit:
        page.get_by_text("Save").click()
    assert edit.value.method == "PATCH" and parse_qs(edit.value.post_data) == {"title": ["A&B"]}
    expect(page.locator("li")).to_have_text("Saved")
    load("delete", "li")
    page.once("dialog", lambda dialog: dialog.accept())
    with page.expect_request("**/tasks/1") as delete:
        page.get_by_text("Remove").click()
    assert delete.value.method == "DELETE"
    expect(page.locator("li")).to_have_count(0)
    load("navigation")
    with page.expect_request("**/tasks") as native:
        page.get_by_text("Tasks").click()
    assert native.value.is_navigation_request() and "hx-request" not in native.value.headers
    load("indicator", extra='<span id="busy"></span>')
    button = page.get_by_text("Save")
    for code in (500, 200):
        def pending(route):
            assert button.is_disabled()
            assert "htmx-request" in page.locator("#busy").get_attribute("class")
            route.fulfill(status=code, body="Done")
        page.route("**/save", pending, times=1)
        with page.expect_response("**/save") as reply:
            button.click()
        assert reply.value.status == code
        expect(page.locator("button")).to_be_enabled()
        page.wait_for_function("!document.querySelector('#busy').classList.contains('htmx-request')")
    expect(page.locator("button")).to_have_text("Done")
    load("search", extra='<div id="results"></div>')
    held = []
    page.route("**/search?*", lambda r: held.append(r))
    query = page.locator("#query")
    start = time.monotonic()
    with page.expect_request("**/search?*"):
        query.fill("t")
        query.fill("tea")
    assert time.monotonic() - start >= .27
    with page.expect_request("**/search?*"):
        query.fill("A&B")
    deadline = time.monotonic() + 2
    while len(held) < 2 and time.monotonic() < deadline:
        page.wait_for_timeout(10)
    assert [parse_qs(urlsplit(r.request.url).query) for r in held] == [{"q": ["tea"]}, {"q": ["A&B"]}]
    held[1].fulfill(body="latest")
    expect(page.locator("#results")).to_have_text("latest")
    held[0].fulfill(body="stale")
    expect(page.locator("#results")).to_have_text("latest")

    load("controls")
    assert page.locator("#selector").get_attribute("hx-target") == '[title="A&B"]'
    page.locator("#draft").fill("Unsaved")
    with page.expect_request("**/nested?*") as nested:
        page.get_by_text("Update").click()
    assert nested.value.headers["x-view"] == "a&b"
    assert parse_qs(urlsplit(nested.value.url).query) == {"q": ['A & "茶"']}
    expect(page.locator("#count")).to_have_text("21")
    expect(page.locator("#draft")).to_have_value("Unsaved")
    expect(page.locator("#slot #count")).to_have_count(0)
    page.get_by_text("Regions").click()
    expect(page.locator("#count")).to_have_text("22")
    expect(page.locator("#notice")).to_have_text("SecondFirst")
    expect(page.locator("#slot")).to_have_text("Primary")
    page.get_by_text("Table").click()
    expect(page.locator("tbody > tr#row > td")).to_have_text("New")
    expect(page.locator("#count")).to_have_text("42")
    expect(page.locator("#alerts p")).to_have_text(["Saved"])
    page.get_by_text("Plain").click()
    expect(page.locator("button").first).to_have_text("<strong>Plain</strong>")
    page.evaluate("""() => {
        window.events = []
        for (const name of ['saved','updated','ready']) document.body.addEventListener(name,
            e => events.push([name, e.detail.title ?? e.detail.value]))
    }""")
    page.get_by_text("Keep").click()
    page.wait_for_function("events.length >= 3")
    assert page.evaluate("events") == [["saved", 'A & "茶🍵"'], ["updated", 2], ["ready", True]]
    expect(page.get_by_text("Keep")).to_have_count(1)


def parsed_output(page, base):
    urls = []
    page.on("request", lambda request: urls.append(request.url))
    page.goto(base + "/example/dom")
    assert page.locator("table > tbody > tr > td").all_text_contents() == ["A"], "dom/table"
    assert page.locator("template").evaluate("t => t.content.firstElementChild.textContent") == "A&B", "dom/template"
    assert page.locator("textarea").input_value() == "A&B</textarea>", "dom/textarea"
    assert page.locator("#draft").is_disabled() and page.locator("#draft").input_value() == '"><img src=/unexpected>', "dom/form"
    assert page.locator("form").get_attribute("hx-post") == "/save"
    assert page.locator("user-card").get_attribute("caption") == 'A&"B'
    assert page.locator("user-card > *").evaluate_all(
        'nodes => nodes.map(n => [n.localName,n.namespaceURI,n.textContent])') == [
        ["svg", "http://www.w3.org/2000/svg", "A&B"], ["p", "http://www.w3.org/1999/xhtml", "after"]], "dom/foreign"
    assert page.locator("svg").evaluate('s => s.getAttributeNames()') == ["viewBox"]
    assert page.locator("img,script").count() == 0
    page.evaluate("""async () => {
        const response = await fetch('/example/dom-row')
        if (!response.ok) throw Error('dom-row')
        document.querySelector('tbody').insertAdjacentHTML('beforeend', await response.text())
    }""")
    assert page.locator("tbody > tr > td").all_text_contents() == ["A", "B & C"], "dom/row"
    assert urls == [base + "/example/dom", base + "/example/dom-row"], urls
    print("DOM checks passed: document, tbody fragment, controls, template, SVG and custom host")


def verify(port):
    base = f"http://127.0.0.1:{port}"
    with sync_playwright() as pw:
        browser = pw.chromium.launch(timeout=15000)
        try:
            assert browser.version == "145.0.7632.6", browser.version
            print("Chromium", browser.version)
            with session(browser, base) as page:
                parsed_output(page, base)
            with session(browser, base) as page:
                integrity(page, base)
            print("Integrity mismatch blocked", flush=True)
            for js in (True, False):
                with session(browser, base, js) as page:
                    tasks(page, base, js)
                    if not js:
                        page.goto(base + "/example/form")
                        upload(page)
                print(f"Task flow passed, JavaScript={js}", flush=True)
            with session(browser, base) as page:
                examples(page, base)
        finally:
            browser.close()


if __name__ == "__main__":
    run(sys.argv[1], verify)
