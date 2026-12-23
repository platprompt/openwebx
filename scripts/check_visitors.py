"""Exercise guide navigation and the most recent visual regressions in a browser."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1] / "docs" / "demos"


def check():
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel=os.getenv("BROWSER_CHANNEL"))
        p = browser.new_page()
        p.set_default_timeout(5000)
        errors = []
        p.on("pageerror", lambda e: errors.append((p.url, str(e))))
        for guide in ROOT.glob("*/guide.html"):
            p.goto(guide.as_uri())
            assert p.evaluate("""async()=>{const i=new Image();i.src=document.querySelector('link[rel=icon]').href;await i.decode();return i.naturalWidth>0}""")
            for route in ("faq", "contact", "privacy", "terms", "about"):
                p.locator('nav a[href="#'+route+'"]').click()
                p.locator('#'+route+' h1').wait_for()
                for w in (320, 1440):
                    p.set_viewport_size(dict(width=w,height=900))
                    assert p.evaluate("document.documentElement.scrollWidth<=innerWidth"), (guide,route,w)
        print("Visitor routes OK", flush=True)
        p.goto((ROOT/"rill/index.html").as_uri())
        p.locator("#visual").scroll_into_view_if_needed()
        p.evaluate("""()=>{window.loops=0;const original=draw;let prev=0;draw=t=>{if(prev>3 && t<.2)window.loops++;prev=t;original(t)}}""")
        p.wait_for_function("window.loops >= 2",timeout=11500)
        p.locator("#loop").click()
        t=p.evaluate("phase")
        p.wait_for_timeout(250)
        assert p.evaluate("phase")==t
        p.locator("#loop").click()
        p.wait_for_function("v=>phase!==v",arg=t)
        p.emulate_media(reduced_motion="reduce")
        p.locator("#loop").wait_for(state="hidden")
        p.locator("#spark").click()
        assert p.locator("#kind").text_content()=="SPARKLING"
        p.goto((ROOT/"driftline/index.html").as_uri()+"#river")
        for i in range(3):
            p.locator(".trip-link").nth(i).click()
            p.reload()
            p.locator("#outing button").click()
            p.locator("#n").select_option("2")
            assert p.evaluate("""()=>{const a=document.querySelector('#review').getBoundingClientRect(),b=document.querySelector('dialog button:last-child').getBoundingClientRect();return b.top-a.bottom>=12}""")
            p.locator("#review").click()
            p.locator("#save").click()
            p.locator("#save").click()
            p.keyboard.press("Escape")
            p.locator('#outing a[href="#river"]').click()
        p.goto((ROOT/"silica/index.html").as_uri())
        for g,count in enumerate((4,3,3,3)):
            for a in range(count):
                b=(a+1)%count
                p.evaluate("id=>location.hash='compare/'+id",f"{g}-{a}-{b}-0")
                p.locator(f'.legend .box:first-child img[src$="-{a}.webp"]').wait_for()
                images=p.locator(".legend img")
                before=images.evaluate_all("async imgs=>Promise.all(imgs.map(async i=>{await i.decode();return i.src}))")
                assert len(set(before))==2
                p.locator(".swap").click()
                p.locator(f'.legend .box:first-child img[src$="-{b}.webp"]').wait_for()
                assert images.evaluate_all("imgs=>imgs.map(i=>i.src)")==before[::-1]
        p.goto((ROOT/"radial/index.html").as_uri()+"#study")
        for i in range(4):
            p.locator("[data-view]").nth(i).click()
            assert p.locator("[data-view]").nth(i).get_attribute("aria-pressed")=="true"
        p.locator('a[href="#drawing"]').click()
        p.locator("#explode").click()
        assert p.locator("#gaps").input_value()=="100"
        p.locator("#explode").click()
        assert p.locator("#gaps").input_value()=="0"
        assert not errors,errors
        browser.close()
        print("Rill, Driftline, Silica, Radial OK")


if __name__ == "__main__":
    check()
