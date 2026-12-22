


def test_open_page(page):
    page.goto("https://www.saucedemo.com/")
    assert "Swag Labs" in page.title()
