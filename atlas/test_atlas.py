"""Run with Playwright for Python, optionally passing the original WebP path."""
import os
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parent
errors = []
with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.getenv("CHROMIUM"))
    for width, height in [(1380, 860), (393, 852)]:
        mobile = width < 760
        page = browser.new_page(viewport=dict(width=width, height=height),
                                has_touch=mobile, is_mobile=mobile)
        page.on("pageerror", lambda error: errors.append(str(error)))
        page.on("request", lambda req: errors.append(req.url) if req.url.startswith("http") else None)
        page.goto((root / "index.html").as_uri()+"#alignment")
        page.wait_for_function("views.every(v => v.hits?.length)")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        assert "491.0 m" in page.inner_text("#statsA")
        assert "370.3 m" in page.inner_text("#statsB")
        page.click("#findPlace")
        assert page.locator("#results button").count() == 33
        for term, count in [("Chateau",2), ("Aleksink",2), ("Полибино",1), ("xyz",0)]:
            page.fill("#query",term)
            assert page.locator("#results button").count() == count
            if term == "Полибино":
                assert not page.locator("#placeRecord button").count()
        page.fill("#query","Kniaskovo")
        page.locator("#placeRecord button").filter(has_text="D17").click()
        assert page.input_value("#points") == "D17"
        assert "M02 WebP" in page.inner_text("#coord")
        page.click("#findPlace")
        page.fill("#query","Rotovo")
        assert "1815 copy only" in page.inner_text("#placeRecord")
        page.fill("#query","Шевардино")
        assert "Aleksinky" in page.inner_text("#placeRecord")
        page.click("#placeRecord button")
        assert "G06" in page.inner_text("#placeBanner")
        assert page.evaluate("views.every(v => distance(minus(v.center,placePin.proxy)) < .01)")
        page.click("#placeBanner button")
        page.click("#reset")
        page.set_input_files("#fileInput", root / "index.html")
        page.wait_for_function("notice.textContent.includes('Wrong reproduction')")
        if len(sys.argv) > 1:
            page.set_input_files("#fileInput", Path(sys.argv[1]).resolve())
            page.wait_for_function("image?.naturalWidth === 1373")
        page.locator("input[type=range]").first.press("Home")
        assert page.evaluate("views[0].alpha === 0 && views[1].alpha === .85")
        page.click("#layersButton")
        page.select_option("#factor", "5")
        page.check("#damage")
        page.check("#modern")
        assert page.locator("#drainList option").count() == 38
        page.select_option("#drainList", "D35")
        assert "KO3 (+)" in page.inner_text("#review")
        assert "Fig. 145" not in page.inner_text("#review")
        page.select_option("#drainList", "D33")
        assert "KO3" not in page.inner_text("#review")
        page.select_option("#drainList", "D31")
        assert "Fig. 145" in page.inner_text("#review")
        page.select_option("#drainList", "D01")
        assert "Fig. 145" not in page.inner_text("#review")
        assert "no ground fix" in page.inner_text("#review")
        assert page.evaluate("survey.drainage.every(d => !points[d.id] && !checks.includes(d.id))")
        assert page.locator("#targetList option").count() == 10
        page.select_option("#targetList", "T04")
        assert page.input_value("#drainList") == ""
        assert "177 m" in page.inner_text("#review")
        assert page.evaluate("survey.targets.every(t => !points[t.id] && !checks.includes(t.id))")
        page.select_option("#targetList", "")
        page.click("#layersDialog button")
        assert page.inner_text("#scaleNote") == "5× arrows"
        page.wait_for_function("views[1].hits[0].dy > 0")
        x, y = page.evaluate("""() => {
          const v = views[1], r = v.canvas.getBoundingClientRect();
          const h = v.hits.find(h => h.k === 'FR07');
          return [r.left+h.x, r.top+h.y];
        }""")
        (page.touchscreen.tap if mobile else page.mouse.click)(x, y)
        assert page.input_value("#points") == "FR07"
        page.select_option("#points", "GH")
        page.select_option('[aria-label="Alignment B"]', "addGH_area")
        assert "Control" in page.inner_text("#statsB")
        assert "Canopy check" in page.inner_text("#statsA")
        page.click("#details")
        assert "Native WebP" in page.inner_text("#evidence")
        page.click("#detailDialog button")
        page.click("#focus")
        page.locator("canvas").first.press("ArrowUp")
        together = "views[0].center[1] === views[1].center[1] && views[0].scale === views[1].scale"
        assert page.evaluate(together)
        page.click("#linked")
        page.click("#plus")
        assert not page.evaluate(together)
        page.click("#linked")
        assert page.evaluate(together)
        page.click("#reset")
        assert not errors, errors
        print(width, height, "passed")
    browser.close()
