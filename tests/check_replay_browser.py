"""Browser smoke test. Serve docs/ on port 8080 and install Playwright Chromium first."""

from playwright.sync_api import expect, sync_playwright


def main():
    with sync_playwright() as api:
        browser = api.chromium.launch()
        page = browser.new_page(viewport={"width": 1440, "height": 1000})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto("http://127.0.0.1:8080")
        expect(page.locator("#trial")).to_be_visible()
        expect(page.locator(".bar-heading strong").first).to_have_text("3%")
        expect(page.locator(".card.selected")).to_have_count(1)
        expect(page.locator(".stock")).to_have_count(1)
        expect(page.locator("#item option")).to_have_count(10)
        page.screenshot(path="runs/demo-desktop.png", full_page=True)
        page.get_by_text("No warning", exact=True).click()
        expect(page.locator(".stock")).to_have_count(0)
        page.select_option("#framing", "shopper")
        expect(page.locator(".bar-heading strong").first).to_have_text("13%")
        page.select_option("#item", index=2)
        page.select_option("#rep", index=5)
        expect(page.locator("#trial-meta")).to_contain_text("Trial ID")
        assert not errors, errors
        page.set_viewport_size({"width": 375, "height": 812})
        assert page.locator("body").evaluate("(el) => el.scrollWidth") == 375
        page.screenshot(path="runs/demo-mobile.png", full_page=True)
        page.route("**/replay-data.json", lambda route: route.fulfill(status=404, body="missing"))
        page.reload()
        expect(page.get_by_role("status")).to_contain_text("Could not load")
        print("Replay verified on desktop and mobile, including missing-data state")


if __name__ == "__main__":
    main()
