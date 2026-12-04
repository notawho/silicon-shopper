"""Exercise the standalone preview in Chrome using the CI runner's browser."""
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
options = webdriver.ChromeOptions()
for arg in ["--headless", "--no-sandbox", "--disable-dev-shm-usage"]:
    options.add_argument(arg)
browser = webdriver.Chrome(options=options)
try:
    browser.get((Path(__file__).parent / "launch-rehearsal.html").resolve().as_uri())
    id_ = lambda name: browser.find_element(By.ID, name)
    tab = lambda name: browser.find_element(By.XPATH, f"//nav/button[text()='{name}']").click()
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
finally:
    browser.quit()
