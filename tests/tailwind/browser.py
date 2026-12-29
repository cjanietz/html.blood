"""Check the real Chromium cascade for the styled Blood application."""
import sys

from playwright.sync_api import expect, sync_playwright

from app_loopback import serve


def check(server):
    with serve(server, production=True) as url, sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        try:
            page = browser.new_page(viewport={"width": 500, "height": 600})
            page.route("**/*", lambda route: route.continue_() if route.request.url.startswith(url + "/") else route.abort())
            with page.expect_response(lambda response: "/assets/app." in response.url) as css:
                page.goto(url + "/")
            assert css.value.ok
            panel = page.locator("#panel")
            button = page.locator("#save")

            # Base shorthand retains its vertical padding and px sets both inline edges.
            expect(panel).to_have_css("padding-top", "16px")
            expect(panel).to_have_css("padding-left", "24px")
            expect(panel).to_have_css("padding-right", "24px")

            for width, padding in [(700, "32px"), (900, "48px"), (500, "16px")]:
                page.set_viewport_size({"width": width, "height": 600})
                expect(panel).to_have_css("padding-top", padding)

            expect(panel).to_have_css("background-color", "rgb(255, 255, 255)")
            page.locator("html").evaluate("(root) => root.classList.add('dark')")
            expect(panel).to_have_css("background-color", "rgb(0, 0, 0)")
            page.locator("html").evaluate("(root) => root.classList.remove('dark')")
            expect(panel).to_have_css("background-color", "rgb(255, 255, 255)")

            expect(button).to_have_css("background-color", "rgb(0, 0, 0)")
            button.hover()
            expect(button).to_have_css("background-color", "rgb(255, 255, 255)")
            page.mouse.move(0, 0)
            expect(button).to_have_css("background-color", "rgb(0, 0, 0)")

            expect(button).to_have_css("outline-style", "none")
            page.keyboard.press("Tab")
            expect(button).to_be_focused()
            assert button.evaluate("(button) => button.matches(':focus-visible')")
            expect(button).to_have_css("outline-style", "solid")
            expect(button).to_have_css("outline-width", "2px")
            print("Chromium verified padding precedence, responsive widths, dark mode, hover, and focus-visible")
        finally:
            browser.close()


if __name__ == "__main__":
    check(sys.argv[1])
