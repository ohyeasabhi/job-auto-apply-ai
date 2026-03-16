from playwright.sync_api import sync_playwright

def start_browser():

    playwright = sync_playwright().start()

    browser = playwright.chromium.launch_persistent_context(
        user_data_dir="browser_session",
        headless=False
    )

    page = browser.pages[0] if browser.pages else browser.new_page()

    return playwright, browser, page