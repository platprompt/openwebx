"""Exercise both dashboard tasks locally or on the published demo site."""
import os
from pathlib import Path
import sys
from playwright.sync_api import sync_playwright

base = (Path(__file__).resolve().parents[1] / "docs/demos").as_uri()
live = "--live" in sys.argv
if live:
    base = "https://platprompt.github.io/openwebx/demos"


def check_layout(page):
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth"), page.url


def csv(page, selector):
    with page.expect_download() as pending:
        page.locator(selector).click()
    return pending.value.path().read_text(encoding="utf-8-sig").splitlines()


def bayline(page):
    page.goto(f"{base}/bayline/index.html")
    check_layout(page)
    assert page.locator(".plan svg a").count() == 6
    alerts = page.locator(".binrows .alert").count()
    link = page.locator(".binrows .alert").first.get_attribute("href")
    page.locator(f'.plan svg a[href="{link}"]').press("Enter")
    field = page.locator("[name=units]")
    field.wait_for()
    check_layout(page)
    page.select_option("#permission", label="Viewer")
    assert field.is_disabled()
    page.select_option("#permission", label="Operator")
    field.fill("8")
    page.locator("form button.primary").click()
    page.locator('nav a[href="#overview"]').click()
    page.locator(".binrows").wait_for()
    assert page.locator(".binrows .alert").count() == alerts - 1
    page.reload()
    assert page.locator(".binrows .alert").count() == alerts - 1
    page.locator('nav a[href="#inventory"]').click()
    page.locator("a.row.stock").first.wait_for()
    check_layout(page)
    assert len(csv(page, "#csv")) == 7


def pulse(page):
    page.goto(f"{base}/pulse/index.html")
    for period in (30, 7, 24):
        page.locator(f'[data-range="{period}"]').click()
        assert page.locator("#matrix i").count() == 4 * period
        check_layout(page)
    page.locator("#matrix a").first.click()
    page.wait_for_url("**#rooms/led")
    page.locator("#plot").press("ArrowRight")
    assert page.locator("#tooltip").is_visible()
    for state in ("No readings", "Offline"):
        page.select_option("#sample-state", label=state)
        assert all(page.locator("#" + name).is_hidden() for name in ("readings", "analytics", "summary"))
        page.locator("#retry-data").click()
        assert page.locator("#matrix").is_visible()
    page.locator('[data-view="reports"]').click()
    assert len(csv(page, "#download-report")) == 5
    check_layout(page)
    page.locator('[data-view="settings"]').click()
    page.select_option("#default-range", value="7")
    page.locator("#settings-view button").first.click()
    page.reload()
    assert page.locator("#default-range").input_value() == "7"
    check_layout(page)


if __name__ == "__main__":
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel=os.getenv("BROWSER_CHANNEL") or None)
        for test in (bayline, pulse):
            for width in (320, 390, 768, 1024, 1440):
                p = browser.new_page(viewport={"width": width, "height": 960}, offline=not live)
                errors = []
                p.on("pageerror", lambda error: errors.append(str(error)))
                p.set_default_timeout(7000)
                test(p)
                assert not errors, errors
                p.close()
                print(test.__name__, width, "OK", flush=True)
        browser.close()
