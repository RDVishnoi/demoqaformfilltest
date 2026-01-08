from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://demoqa.com/text-box")

    page.locator("#userName").fill("Ram Kumar")
    page.locator("#userEmail").fill("ram@test.com")
    page.locator("#currentAddress").fill("Delhi, India")
    page.locator("#permanentAddress").fill("Rajasthan, India")

    page.locator("#submit").click()

    page.wait_for_timeout(5000)
    browser.close()

