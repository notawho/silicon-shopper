"""Exercise the standalone preview in Chrome using the CI runner's browser."""
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
options = webdriver.ChromeOptions()
for arg in ["--headless", "--no-sandbox", "--disable-dev-shm-usage"]:
    options.add_argument(arg)
browser = webdriver.Chrome(options=options)
try:
    browser.get((Path(__file__).parent / "launch-rehearsal.html").resolve().as_uri())
    id_ = lambda name: browser.find_element(By.ID, name)
    tab = lambda name: browser.find_element(By.XPATH, f"//nav/button[text()='{name}']").click()
    browser.set_window_size(1440,960)
    assert id_("studio").get_attribute("data-view")=="split"
    browser.save_screenshot("launch-desktop.png")
    browser.find_element(By.CSS_SELECTOR,"#network [aria-label='Client feedback'] .pin").click()
    assert id_("node-name").text=="Client feedback"
    id_("compare-launch").click()
    WebDriverWait(browser,8).until(lambda _: "of 12" in id_("comparison-note").text)
    WebDriverWait(browser,8).until(lambda _: "(1)" in id_("history-label").text)
    browser.refresh()
    WebDriverWait(browser,8).until(lambda _: "(1)" in id_("history-label").text)
    id_("history-label").click()
    id_("history-list").find_element(By.TAG_NAME,"button").click()
    assert "of 12" in id_("comparison-note").text
    browser.find_element(By.CSS_SELECTOR,".modes [data-view=graph]").click()
    assert not id_("desk").is_displayed()
    browser.find_element(By.CSS_SELECTOR,".modes [data-view=split]").click()
    browser.find_element(By.CSS_SELECTOR,"#params summary").click()
    from selenium.webdriver.support.ui import Select
    Select(id_("effort")).select_by_value("1")
    id_("baseline").click()
    assert id_("route-map").is_displayed()
    from selenium.webdriver.support.ui import Select
    Select(id_("effort")).select_by_value("2")
    assert not id_("delta").text.startswith("0 of")
    id_("baseline").click()
    assert id_("delta").text.startswith("0 of")
    Select(id_("inspect")).select_by_value("11")
    assert "Switching margin" in id_("reason").text
    assert "connect-src 'none'" in browser.find_element(By.CSS_SELECTOR, 'meta[http-equiv]').get_attribute("content")
    browser.find_element(By.XPATH,"//summary[text()='Replay a recorded AI decision']").click()
    before=id_("trace-response").text
    id_("reverse-order").click()
    assert id_("trace-response").text!=before
    browser.set_window_size(390,844)
    assert browser.execute_script("return document.documentElement.scrollWidth <= innerWidth")
    assert id_("studio").get_attribute("data-view")=="work"
    browser.find_element(By.CSS_SELECTOR,".modes [data-view=graph]").click()
    assert id_("network").is_displayed()
    browser.set_window_size(1200,900)
    browser.find_element(By.CSS_SELECTOR,"#tool-menu summary").click()
    tab("Try the example")
    id_("example").click()
    assert len(id_("surface").find_elements(By.CSS_SELECTOR, "input[type=checkbox]")) == 3
    id_("surface").find_element(By.TAG_NAME, "button").click()
    id_("surface").find_element(By.TAG_NAME, "textarea").send_keys("Change cover\nExport PDF")
    id_("surface").find_element(By.TAG_NAME, "button").click()
    assert len(id_("surface").find_elements(By.CSS_SELECTOR, "input[type=checkbox]")) == 2
    tab("Model forecasts")
    assert len(id_("results").find_elements(By.TAG_NAME, "article")) == 2
    tab("Field results")
    id_("lock").click()
    assert "Recorded A" in id_("stamp").text
    for name, value in zip(["An", "Ay", "Bn", "By"], ["10", "2", "10", "3"]):
        id_(name).send_keys(value)
    assert "10.0 percentage points" in id_("rates").text
    tab("Decision brief")
    id_("input-product").send_keys(" Edited")
    tab("Model forecasts")
    assert "no recorded model run" in id_("results").text
    tab("Field results")
    assert id_("An").get_attribute("value") == ""
    tab("Run customer test")
    id_("new-kit").click()
    WebDriverWait(browser, 8).until(lambda _: "Choose 1" in id_("kit-status").text)
    id_("kit-size").send_keys("1")
    id_("kit-window").send_keys("Recruit two eligible participants. Observe each for one day.")
    id_("new-kit").click()
    WebDriverWait(browser, 8).until(lambda _: id_("enroll").is_displayed(), id_("kit-status").text)
    id_("enroll").click()
    WebDriverWait(browser, 8).until(lambda _: id_("record-outcome").is_enabled())
    id_("record-outcome").click()
    WebDriverWait(browser, 8).until(lambda _: "Saved outcome for participant 1" in id_("kit-status").text)
    id_("enroll").click()
    WebDriverWait(browser, 8).until(lambda _: "pending outcomes" in id_("kit-effect").text)
    assert not id_("enroll").is_enabled()
    browser.refresh()
    browser.find_element(By.CSS_SELECTOR,"#tool-menu summary").click()
    tab("Run customer test")
    assert len(id_("slot").find_elements(By.TAG_NAME, "option")) == 2
    from selenium.webdriver.support.ui import Select
    Select(id_("slot")).select_by_value("2")
    Select(id_("outcome")).select_by_value("did_not_complete")
    id_("record-outcome").click()
    WebDriverWait(browser, 8).until(lambda _: "Observed B minus A" in id_("kit-effect").text, id_("kit-status").text + " | " + id_("kit-counts").text)
finally:
    browser.quit()
