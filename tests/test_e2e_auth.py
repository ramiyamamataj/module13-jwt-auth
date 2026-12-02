from playwright.sync_api import sync_playwright


def test_e2e_register_login_positive_and_negative(live_server):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        page.goto(f"{live_server}/dashboard")
        page.wait_for_url("**/login")

        page.goto(f"{live_server}/register")
        page.fill("#username", "ramiya_m13")
        page.fill("#email", "ramiya13@example.com")
        page.fill("#password", "123")
        page.fill("#confirm-password", "123")
        page.click("#register-submit")
        page.wait_for_selector("#alert-box:not(.hidden)")
        assert "at least 6 characters" in page.inner_text("#alert-box")

        page.fill("#password", "StrongPass123")
        page.fill("#confirm-password", "StrongPass123")
        page.click("#register-submit")
        page.wait_for_url("**/login")

        page.fill("#username", "ramiya_m13")
        page.fill("#password", "WrongPass999")
        page.click("#login-submit")
        page.wait_for_selector("#alert-box:not(.hidden)")
        assert "Invalid" in page.inner_text("#alert-box")

        page.fill("#password", "StrongPass123")
        page.click("#login-submit")
        page.wait_for_url("**/dashboard")
        token = page.evaluate("() => localStorage.getItem('access_token')")
        assert token is not None and len(token) > 20
        page.wait_for_selector("#profile-username:has-text('ramiya_m13')")

        browser.close()
