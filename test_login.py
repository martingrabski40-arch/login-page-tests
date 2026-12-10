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

def test_tc06_username_case_sensitive(page: Page):
  page.goto(URL)
  page.fill("#username", "TomSmith")
  page.fill("#password", "SuperSecretPassword!")
  page.click("button[type='submit']")
  expect(page.locator("#flash")).to_contain_text("Your username is invalid!")


def test_tc07_password_case_sensitive(page: Page):
  page.goto(URL)
  page.fill("#username", "tomsmith")
  page.fill("#password", "supersecretpassword!")
  page.click("button[type='submit']")
  expect(page.locator("#flash")).to_contain_text("Your password is invalid!")


def test_tc08_password_field_masks_input(page: Page):
  page.goto(URL)
  page.fill("#password", "SuperSecretPassword!")
  expect(page.locator("#password")).to_have_attribute("type", "password")


def test_tc09_username_with_leading_trailing_spaces(page: Page):
  page.goto(URL)
  page.fill("#username", " tomsmith ")
  page.fill("#password", "SuperSecretPassword!")
  page.click("button[type='submit']")
  expect(page.locator("#flash")).to_contain_text("Your username is invalid!")


def test_tc10_only_username_filled(page: Page):
  page.goto(URL)
  page.fill("#username", "tomsmith")
  page.click("button[type='submit']")
  expect(page.locator("#flash")).to_contain_text("Your password is invalid!")


def test_tc11_only_password_filled(page: Page):
  page.goto(URL)
  page.fill("#password", "SuperSecretPassword!")
  page.click("button[type='submit']")
  expect(page.locator("#flash")).to_contain_text("Your username is invalid!")


def test_tc12_very_long_input(page: Page):
  long_text = "a" * 500
  page.goto(URL)
  page.fill("#username", long_text)
  page.fill("#password", long_text)
  page.click("button[type='submit']")
  expect(page.locator("#flash")).to_contain_text("Your username is invalid!")


def test_tc13_special_characters_and_sql_like_input(page: Page):
  sql_payload = "' OR '1'='1"
  page.goto(URL)
  page.fill("#username", sql_payload)
  page.fill("#password", sql_payload)
  page.click("button[type='submit']")
  expect(page.locator("#flash")).to_contain_text("Your username is invalid!")


def test_tc14_secure_area_not_accessible_without_login(page: Page):
  page.goto("https://the-internet.herokuapp.com/secure")
  expect(page).to_have_url(URL)
  expect(page.locator("#flash")).to_contain_text(
      "You must login to view the secure area!"
  )


def test_tc15_flash_message_can_be_closed(page: Page):
  page.goto(URL)
  page.click("button[type='submit']")
  flash = page.locator("#flash")
  expect(flash).to_be_visible()
  flash.locator("a.close").click()
  expect(flash).to_be_hidden()