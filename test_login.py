from playwright.sync_api import Page, expect

URL = "https://the-internet.herokuapp.com/login"


def test_successful_login(page: Page):
    page.goto(URL)
    page.fill("#username", "tomsmith")
    page.fill("#password", "SuperSecretPassword!")
    page.click("button[type='submit']")
    expect(page.locator("#flash")).to_contain_text("You logged into a secure area!")


def test_wrong_password(page: Page):
    page.goto(URL)
    page.fill("#username", "tomsmith")
    page.fill("#password", "wrongpass")
    page.click("button[type='submit']")
    expect(page.locator("#flash")).to_contain_text("Your password is invalid!")


def test_wrong_username(page: Page):
    page.goto(URL)
    page.fill("#username", "nobody")
    page.fill("#password", "SuperSecretPassword!")
    page.click("button[type='submit']")
    expect(page.locator("#flash")).to_contain_text("Your username is invalid!")


def test_empty_fields(page: Page):
    page.goto(URL)
    page.click("button[type='submit']")
    expect(page.locator("#flash")).to_contain_text("Your username is invalid!")

def test_logout(page: Page):
    page.goto(URL)
    page.fill("#username", "tomsmith")
    page.fill("#password", "SuperSecretPassword!")
    page.click("button[type='submit']")
    page.click("a.button.secondary")
    expect(page.locator("#flash")).to_contain_text("You logged out of the secure area!")