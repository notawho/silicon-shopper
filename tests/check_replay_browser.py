"""Browser smoke test. Serve docs/ on port 8080 and install Playwright Chromium first."""

import json
import os
from pathlib import Path

from playwright.sync_api import expect, sync_playwright


def verify_store(page, url):
    feed = page.request.get(url + "/store-data.json").json()
    assert len(feed["waves"]) == 16
    expect(page.locator(".store-agent")).to_have_count(20)
    expect(page.locator("#store-play")).to_have_text("Pause")
    scrub = page.get_by_role("slider", name="Wave progress")
    first = float(scrub.input_value())
    page.wait_for_function("first => Number(document.getElementById('store-scrub').value) > first + 0.2", arg=first)
    expect(page.locator(".store-agent:visible").first).to_be_visible()
    page.screenshot(path="runs/demo-store.png", full_page=False)
    page.get_by_role("button", name="Pause", exact=True).click()
    # Inspect a shopper that is actually under the cursor when sprites overlap.
    shopper = page.locator(".store-agent:visible").evaluate_all("""agents => agents.find(agent => {
        const box = agent.getBoundingClientRect();
        return document.elementFromPoint(box.x + box.width / 2, box.y + box.height / 2) === agent;
    }).dataset.shopper""")
    visible = page.locator(f'.store-agent[data-shopper="{shopper}"]')
    model = int(visible.get_attribute("data-model"))
    outcome = visible.get_attribute("data-outcome")
    visible.click()
    receipt = page.locator("#store-receipt")
    expect(receipt.locator("strong")).to_have_text(feed["models"][model]["label"])
    expect(receipt.locator(".receipt-outcome")).to_have_class("receipt-outcome " + outcome)
    receipt.get_by_text("Recorded answer", exact=True).click()
    expect(receipt.get_by_role("link", name="Raw archive")).to_be_visible()
    page.locator("#store-models button").nth(model).click()
    expect(page.locator(".store-agent.dim")).to_have_count(16)
    scrub.press("End")
    assert sum(int(nodes) for nodes in page.locator(".store-totals dd").all_text_contents()) == 20
    page.get_by_role("button", name="Play", exact=True).click()
    expect(page.locator("#store-wave-number")).to_have_text("Wave 2 / 16")
    page.get_by_role("button", name="Thermal label printer").click()
    expect(page.locator("#store-product")).to_have_text("thermal label printer")
    expect(page.locator("#store-wave-number")).to_have_text("Wave 13 / 16")
    page.get_by_role("button", name="Playback speed").click()
    expect(page.get_by_role("button", name="Playback speed")).to_have_text("2×")


def main():
    url = os.environ.get("REPLAY_URL", "http://127.0.0.1:8080")
    with sync_playwright() as api:
        browser = api.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH"))
        page = browser.new_page(viewport={"width": 1440, "height": 1040})
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.goto(url)
        expect(page.get_by_role("button", name="Routing grid", exact=True)).to_have_attribute("aria-pressed", "true")
        expect(page.locator("#network .node")).to_have_count(8)
        page.get_by_role("button", name="5 offers", exact=True).click()
        expect(page.locator(".offer-tile")).to_have_count(5)
        page.locator(".offer-tile").last.click()
        expect(page.locator("#guess-result")).to_contain_text("50207")
        expect(page.locator('a[href="./research-paper.pdf"]').first).to_be_visible()
        report_path = Path(__file__).resolve().parents[1] / "data/fee-display/46930475228/summary.json"
        report = json.loads(report_path.read_text())
        for key, label in {"falcon": "Falcon3 1B", "granite": "Granite 3.3 2B",
                           "mistral": "Mistral 7B v0.3", "qwen": "Qwen2.5 0.5B",
                           "stablelm": "StableLM Zephyr 3B"}.items():
            row = page.locator("#fees tbody tr").filter(has_text=label)
            expected = [str(report[key]["conditions"][d]["correct"]) for d in ("total", "split", "split_total")]
            expect(row.locator("td")).to_have_text(expected)
        response = page.request.get(url + "/research-paper.pdf")
        assert response.ok and response.body().startswith(b"%PDF-")
        page.goto(url + "/supermarket.html")
        verify_store(page, url)
        expect(page.locator("#trial")).to_be_visible()
        expect(page.locator(".bar-heading strong").first).to_have_text("3%")
        expect(page.locator(".card.selected")).to_have_count(0)
        expect(page.locator(".stock")).to_have_count(1)
        expect(page.locator(".stockroom-item")).to_have_count(10)
        assert page.locator(".product-view img").first.evaluate("(image) => image.decode().then(() => image.naturalWidth)") > 0
        expect(page.locator("select")).to_have_count(0)
        page.screenshot(path="runs/demo-desktop.png", full_page=True)

        page.locator('.card[data-letter="A"]').drag_to(page.locator("#scanner-screen"))
        expect(page.locator("#receipt")).to_be_visible()
        expect(page.locator(".card.selected")).to_have_count(1)
        expect(page.locator("#verdict-detail")).to_contain_text("You picked A")
        expect(page.locator("#trial-meta")).to_contain_text("Trial ID")
        page.get_by_role("button", name="Play next round").click()
        expect(page.locator("#round")).to_have_text("2 / 6")
        expect(page.locator("#receipt")).to_be_hidden()
        page.get_by_role("button", name="Previous round").click()
        expect(page.locator("#round")).to_have_text("1 / 6")
        page.get_by_role("radio", name="No warning").check()
        expect(page.locator(".stock")).to_have_count(0)
        page.get_by_role("radio", name="Shop itself").check()
        expect(page.locator(".bar-heading strong").first).to_have_text("13%")
        page.get_by_role("button", name="Coffee mugs").click()
        expect(page.locator("#scenario")).to_have_text("ceramic coffee mug set (4)")
        expect(page.locator('.card[data-letter="A"]')).to_be_focused()
        page.keyboard.press("Enter")
        expect(page.locator("#receipt")).to_be_visible()
        before = page.locator("#trial-meta").inner_text()
        page.get_by_role("button", name="Shuffle trial").click()
        expect(page.locator("#receipt")).to_be_hidden()
        page.get_by_role("button", name="Just show AI’s pick").click()
        expect(page.locator("#verdict")).to_contain_text("The model picked")
        assert page.locator("#trial-meta").inner_text() != before
        expect(page.locator(".model-row")).to_have_count(5)
        expect(page.locator("#model-results .model-note")).to_contain_text("Standing desk")
        expect(page.locator(".model-track span")).to_have_count(320)
        page.get_by_role("button", name="Declined").click()
        expect(page.locator(".model-track span.decline.muted")).to_have_count(0)
        expect(page.locator(".model-track span.within.muted").first).to_be_visible()
        page.get_by_role("button", name="Four original holdout products").click()
        expect(page.locator("#model-results .model-note")).to_contain_text("hand blender")
        expect(page.get_by_role("button", name="Declined")).to_have_attribute("aria-pressed", "true")
        expect(page.locator(".model-counts").first).to_contain_text("Unscorable")

        phone = browser.new_page(viewport={"width": 375, "height": 812}, is_mobile=True, has_touch=True, reduced_motion="reduce")
        phone.on("pageerror", lambda error: errors.append(str(error)))
        phone.goto(url)
        expect(phone.locator("#run")).to_contain_text("Play")
        assert phone.locator("body").evaluate("(el) => el.scrollWidth") == 375
        phone.goto(url + "/supermarket.html")
        expect(phone.locator("#store-play")).to_have_text("Play")
        expect(phone.locator(".store-agent:visible").first).to_be_visible()
        phone.screenshot(path="runs/demo-store-mobile.png", full_page=False)
        expect(phone.locator("#trial")).to_be_visible()
        assert phone.locator("body").evaluate("(el) => el.scrollWidth") == 375
        phone.screenshot(path="runs/demo-mobile.png", full_page=True)
        phone.locator('.card[data-letter="B"]').tap()
        expect(phone.locator("#verdict-detail")).to_contain_text("You picked B")
        assert not errors, errors
        page.route("**/replay-data.json", lambda route: route.fulfill(status=404, body="missing"))
        page.reload()
        expect(page.locator("#load-message")).to_contain_text("Could not load")
        phone.goto(url + "/checkout-preview.html")
        expect(phone.locator("#play")).to_have_text("Play")
        expect(phone.locator("#receipt")).to_contain_text("₹1,569")
        expect(phone.locator("#counts tr")).to_have_count(8)
        for key, expected in [("Llama", ["55", "71", "83", "91"]), ("Mistral", ['43', '21', '47', '54'])]:
            expect(phone.locator("#counts tr").filter(has_text=key).locator("td")).to_have_text(expected)
        expect(phone.locator("#model option")).to_have_count(8)
        phone.locator("#model").select_option("phi")
        expect(phone.locator("#receipt")).to_contain_text("Final outcome")
        phone.locator("#policy").select_option("total")
        phone.locator("#model").select_option("qwen7")
        phone.locator("#aff").check()
        phone.locator("#next").click()
        expect(phone.locator("#seek")).to_have_attribute("max", "95")
        assert phone.locator("body").evaluate("(el) => el.scrollWidth") == 375
        page.goto(url + "/checkout-preview.html")
        page.locator("#play").click()
        expect(page.locator("#play")).to_have_text("Play")
        page.locator("#offerbox summary").click()
        expect(page.locator("#offers")).to_contain_text("₹")
        assert not errors, errors
        print("Replay verified on desktop and mobile, including autoplay, receipts, drag, tap, keyboard, chart filters and missing data")


if __name__ == "__main__":
    main()
