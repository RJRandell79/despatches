"""Exercise the public checkout or either offline export with Python Playwright."""

import os
from pathlib import Path
import sys

from playwright.sync_api import sync_playwright

path = (
    Path(sys.argv[1]).resolve()
    if len(sys.argv) > 1
    else Path(__file__).with_name("index.html").resolve()
)
errors = []


def pinch(page, rect):
    session = page.context.new_cdp_session(page)
    x, y = rect["x"] + rect["width"] / 2, rect["y"] + rect["height"] / 2
    for event, d in [
        ("touchStart", 35),
        ("touchMove", 55),
        ("touchMove", 72),
        ("touchEnd", 0),
    ]:
        session.send(
            "Input.dispatchTouchEvent",
            dict(
                type=event,
                touchPoints=(
                    [dict(x=x + i * d, y=y, id=i + 1) for i in (-1, 1)] if d else []
                ),
            ),
        )
    page.wait_for_timeout(120)


with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.getenv("CHROMIUM"))
    for w, h in [(1380, 860), (393, 852)]:
        phone = w < 500
        page = browser.new_page(
            viewport=dict(width=w, height=h),
            is_mobile=phone,
            has_touch=phone,
            device_scale_factor=2 if phone else 1,
        )
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on(
            "request",
            lambda r: errors.append(r.url) if r.url.startswith("http") else None,
        )
        page.goto(path.as_uri())
        page.wait_for_function("survey.land && paper.width>100")
        if page.evaluate("!!survey.image"):
            page.wait_for_function("image && Object.keys(plates).length===31")
            assert page.evaluate("!!(plates[96] && plates[86] && plates[72] && !plates[90] && !plates[91])")
        assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
        if os.getenv("ATLAS_TIMING"):
            print(page.evaluate("""async () => {
              const stamps=[];
              for(let i=0; i<40; i++){
                const now=await new Promise(requestAnimationFrame);
                if(i>=5) stamps.push(now);
                document.getElementById('paper').dispatchEvent(new KeyboardEvent('keydown',
                   {key:i%10<5?'ArrowRight':'ArrowLeft'}));
              }
              const dt=stamps.slice(1).map((n,i)=>n-stamps[i]).sort((a,b)=>a-b);
              return {medianMs:dt[17],p95Ms:dt[32],fps:34000/(stamps.at(-1)-stamps[0])}
            }"""))
            page.click("#home")
        canvas = page.locator("#paper")
        click = page.touchscreen.tap if phone else page.mouse.click
        box = canvas.bounding_box()

        def hit(x, y):
            click(box["x"] + box["width"] * x, box["y"] + box["height"] * y)

        if phone:
            before = canvas.screenshot()
            pinch(page, box)
            assert before != canvas.screenshot()
            page.click("#home")
        # Capture painted label centres in CSS pixels, including rotation and DPR.
        page.evaluate("""() => {
          const proto = CanvasRenderingContext2D.prototype;
          const write = proto.fillText;
          window.captions = {};
          proto.fillText = function (text, x, y, ...args) {
            if (this.canvas.id === "paper") {
              const p = new DOMPoint(x,y).matrixTransform(this.getTransform());
              const rect = this.canvas.getBoundingClientRect();
              window.captions[text] = [rect.x + p.x * rect.width / this.canvas.width,
                                        rect.y + p.y * rect.height / this.canvas.height];
            }
            return write.call(this, text, x, y, ...args);
          };
        }""")
        for sector, labels in [
            ("south", [("Redoubt · A", "FT01"), ("B · Sorbier", "FT02"),
                       ("B · Fouché", "FT02a"), ("Shevardino", "ST04")]),
            ("maslovo", [("Maslovo works", "FT16")]),
            ("voinka", [("Bezzubovo", "ST13")]),
            ("estates", [("Tatarinovo", "ST23")]),
            ("marsh", [("Mzhut headwater marsh", "WA06")]),
            ("overview", [("Redoubt · A", "FT01"), ("Mzhut marsh", "WA06")]),
        ]:
            page.evaluate("window.captions = {}")
            page.select_option("#sector", sector)
            for label, record in labels:
                page.wait_for_function("label => window.captions[label]", arg=label, timeout=3000)
                click(*page.evaluate("label => window.captions[label]", label))
                page.wait_for_selector("#content", timeout=2000)
                content = page.inner_text("#content")
                assert record.lower() + " ·" in content.lower(), (sector, label, content[:100])
                page.click("#shut")
        for sector in ("central", "west", "south", "forest", "approach", "ridge",
                       "north", "fords", "moskva", "east"):
            page.select_option("#sector", sector)
            assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
        assert page.evaluate("""() => {
            const [a,b] = survey.land.filter(f=>f.crown).map(f=>f.crown);
            return Math.abs(Math.hypot(a[0]-b[0], a[1]-b[1])-162.4)<0.05;
        }""")
        if phone:
            assert not page.locator("#foot span").first.is_visible()
        page.select_option("#sector", "overview")
        page.click("#measure")
        hit(0.30, 0.4)
        hit(0.52, 0.55)
        assert "m ·" in page.inner_text("#readout")
        page.click("#measure")
        page.click("#key")
        assert page.locator("#drawer input[type=checkbox]").count() == 17
        page.locator("#drawer input[type=checkbox]").first.uncheck()
        page.locator("#drawer input[type=checkbox]").first.check()
        page.locator("#drawer input[type=range]").press("End")
        page.locator("#drawer input[type=range]").press("Home")
        page.click("#shut")
        for term, ref in [
            ("Stara Selnia", "PS30"),
            ("Ponts · west", "K01"),
            ("FT16", "R16A"),
            ("CR47", "K08"),
            ("ST22", "PS17"),
            ("CR50", "D33"),
            ("RL30", "UW"),
            ("RD14", "Retraite des Russes"),
        ]:
            page.click("#findLand")
            page.fill("#searchLand", term)
            page.locator("#landResults button").first.click()
            assert ref in page.inner_text("#content")
            if term == "RD14" and page.evaluate("!!survey.image"):
                assert page.evaluate("plates[67].left === 504 && !plates[75]")
                page.get_by_text("Compare detail · fig. 70", exact=True).click()
                assert page.is_visible("#other")
                page.click("#compare")
            else:
                page.click("#shut")
        page.click("#findLand")
        page.fill("#searchLand", "Barodina")
        page.locator("#landResults button").first.click()
        assert "PS05" in page.inner_text("#content")
        page.click("#shut")
        page.wait_for_timeout(200)
        hit(0.5, 0.5)
        assert page.locator("#drawer").is_visible()
        page.click("#shut")
        page.click("#compare")
        page.wait_for_timeout(160)
        assert page.is_visible("#other")
        assert page.is_visible("#missing") != page.evaluate("!!survey.image")
        page.select_option("#reference", "modern")
        other = page.locator("#other")
        before = other.screenshot()
        canvas.press("ArrowRight")
        assert before != other.screenshot()
        page.click("#compare")
        for mode in ["risk", "modern", "plan", "map"]:
            page.select_option("#mode", mode)
            page.wait_for_timeout(80)
        page.click("#home")
        page.click("#foot a" if phone else "#workbench")
        page.wait_for_function("views.every(v=>v.hits.length)")
        page.wait_for_selector("#maps", timeout=2000)
        page.click('header a[href="#field"]')
        canvas.wait_for(timeout=2000)
        assert not errors, errors
        print(path.name, w, h, "passed")
        page.close()
    browser.close()
