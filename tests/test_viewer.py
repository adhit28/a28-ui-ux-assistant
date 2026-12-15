"""Optional offline browser checks. Requires Playwright and Chromium headless shell."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from PIL import Image

try:
    from playwright.sync_api import expect, sync_playwright
except ImportError:
    sync_playwright = None


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "generate_comparison.py"
with patch.object(sys, "path", [str(SCRIPT.parent), *sys.path]):
    import generate_improvement_summary as summary


@unittest.skipUnless(sync_playwright, "Playwright is optional")
class OfflineViewer(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pw = sync_playwright().start()
        cls.addClassCleanup(pw.stop)
        cls.browser = pw.chromium.launch(chromium_sandbox=True)
        cls.addClassCleanup(cls.browser.close)

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name) / "example"
        self.project.mkdir()
        self.page = self.browser.new_page(offline=True)
        self.page.set_default_timeout(4000)
        self.addCleanup(self.page.close)
        self.errors = []
        self.page.on("pageerror", lambda exc: self.errors.append(str(exc)))
        self.page.on("console", lambda m: self.errors.append(m.text) if m.type == "error" else None)
        self.page.on("request", lambda r: self.errors.append(r.url) if not r.url.startswith(("file:", "data:")) else None)

    def tearDown(self):
        self.assertEqual(self.errors, [])


class SummaryViewerTest(OfflineViewer):
    def generate(self, count):
        groups = [dict(title="Review orders", text="Keep edits after a retry.")]
        if count > 1:
            groups.append(dict(title="Order notes", text="Return to a saved note."))
        for i in range(count):
            size = (390, 790) if i == 0 else (1200, 700)
            for color in ("red", "blue"):
                Image.new("RGB", size, color).save(self.project / f"{color}{i}.png")
            groups[i]["pairs"] = [dict(label=f"Screen {i}", before=f"red{i}.png", after=f"blue{i}.png",
                                       captions={"before": f"Old {i}", "after": f"New {i}"})]
        data = dict(project="Sample", author="Alex", start="2025-05-01", end="2025-05-03",
                    summary="<b>Review orders</b>", groups=groups,
                    releases=[dict(title="New version", text="Retry", date="2025-05-03",
                                   source="Release notes", commits=["aaaaaaaa"])],
                    commitTitles={"aaaaaaaa": "Preserve order edits"},
                    checks=[dict(kind="test", status="failed", text="Retry failed", source="Job 4"),
                            dict(kind="browser", status="skipped", text="Preview unavailable")])
        if count:
            data["logo"] = "red0.png"
        brief = self.project / "input.json"
        brief.write_text(json.dumps(data))
        report = self.project.parent / "update.html"
        rows = [{"date": "2025-05-01", "hash": "a" * 40}]
        with patch.object(summary, "collect_history", return_value=(rows, "")), patch.object(
            sys, "argv", ["generate_improvement_summary.py", "--approved", "--input", str(brief),
                          "--project-root", str(self.project), "--reports-dir", str(report.parent),
                          "--out", str(report)]
        ), patch("builtins.print"):
            summary.main()
        self.page.goto(report.as_uri())

    def test_summary_navigation_zoom_and_print(self):
        self.generate(2)
        p = self.page
        expect(p.locator("#intro")).to_have_text("<b>Review orders</b>")
        expect(p.locator(".brand img")).to_be_visible()
        for width in (320, 390, 768, 1440):
            p.set_viewport_size({"width": width, "height": 790})
            self.assertEqual(p.evaluate("document.documentElement.scrollWidth"), width)
            p.locator(".link").last.click()
            expect(p.locator("#choose")).to_have_value("1")
            expect(p.locator("#pair")).to_contain_text("New 1")
            self.assertTrue(p.locator("#viewer").evaluate("el => el.scrollWidth <= el.clientWidth"))
            p.click("#prev")
            expect(p.locator("#counter")).to_have_text("1 / 2")
            p.keyboard.press("ArrowRight")
            expect(p.locator("#pair")).to_contain_text("New 1")
            p.select_option("#choose", "0")
            p.locator(".imageBtn").last.click()
            expect(p.locator("#big")).to_have_js_property("naturalWidth", 390)
            expect(p.locator("#zoomTitle")).to_have_text("After · Screen 0")
            p.keyboard.press("Escape")
            expect(p.locator(".imageBtn").last).to_be_focused()
            p.keyboard.press("Escape")
            expect(p.locator(".link").last).to_be_focused()
        p.locator("summary").focus()
        p.keyboard.press("Enter")
        expect(p.locator("li")).to_contain_text("Preserve order edits")
        p.evaluate("window.print = () => window.printed = true")
        p.click("#print")
        self.assertTrue(p.evaluate("window.printed"))
        p.click("#featured")
        p.emulate_media(media="print")
        for selector in ("#viewer", "#print", ".link", "#all"):
            self.assertFalse(p.is_visible(selector))
        for selector in ("#example img", "li", "#evidence"):
            self.assertTrue(p.is_visible(selector))
        self.assertTrue(p.pdf(prefer_css_page_size=True).startswith(b"%PDF"))

    def test_summary_without_captures(self):
        self.generate(0)
        p = self.page
        for selector in ("#featured", "#all", ".link", "img"):
            self.assertFalse(p.is_visible(selector))
        self.assertEqual(p.locator(".status").all_text_contents(), ["Failed", "Skipped", "Unknown"])
        self.assertNotIn("Deployed", p.inner_text(".profile"))
        p.emulate_media(media="print")
        self.assertFalse(p.is_visible("#printExample"))

    def test_summary_one_pair_prints_once(self):
        self.generate(1)
        self.page.click("#all")
        self.assertTrue(self.page.is_disabled("#prev") and self.page.is_disabled("#next"))
        self.page.keyboard.press("Escape")
        self.page.emulate_media(media="print")
        self.assertEqual(self.page.locator("main img:visible").count(), 2)


class ViewerTest(OfflineViewer):
    def generate(self, count):
        args = [sys.executable, str(SCRIPT), "--approved", "--title", "Example",
                "--change", "Spacing", "--check", "Rendered", "--limit", "Offline"]
        sizes = [(1280, 800), (768, 1024), (390, 2400)]
        for width, height in sizes:
            for color in ("red", "blue"):
                Image.new("RGB", (width, height), color).save(self.project / f"{width}-{color}.png")
        for index in range(count):
            label = f"Screen {index}"
            width, _ = sizes[index % 3]
            args.extend(["--pair", label, f"{width}-red.png", f"{width}-blue.png"])
            if count > 1:
                args.extend(["--captions", label, f"Old state {index}", f"New state {index}"])
                args.extend(["--view", label, f"Page {index // 3}", ("Desktop", "Tablet", "Mobile")[index % 3]])
        if count > 1:
            args.extend(["--view-change", "Screen 2", "Larger controls", "--view-check", "Screen 2", "<b>Checked</b>"])
        report = subprocess.check_output(args, cwd=self.project, text=True).strip()
        self.page.goto(Path(report).as_uri())

    def test_single_legacy_pair_and_responsive_layout(self):
        p = self.page
        self.generate(1)
        for width in (320, 390, 768, 1440):
            with self.subTest(width=width):
                p.set_viewport_size({"width": width, "height": 820})
                self.assertEqual(p.locator("article:visible").count(), 1)
                self.assertEqual(p.evaluate("document.documentElement.scrollWidth"), width)
                p.click(".preview")
                self.assertTrue(p.is_disabled("#prev") and p.is_disabled("#next"))
                for mode in ("slider", "paired"):
                    p.click("#" + mode)
                    self.assertEqual(p.locator("dialog").evaluate("el => el.scrollWidth"), width)
                    self.assertTrue(p.is_visible("#local") == (mode == "slider"))
                    self.assertTrue(p.evaluate("""async () => {
                      const images = [...document.querySelectorAll('.pane img')];
                      await Promise.all(images.map(img => img.decode()));
                      return images.every((img, i) => img.naturalWidth === 1280 &&
                        document.querySelectorAll('a[download]')[i].href === img.src && document.querySelectorAll('a[download]')[i].download);
                    }"""))
                p.keyboard.press("Escape")
                self.assertFalse(p.is_visible("dialog"))
        p.click("#notesToggle")
        self.assertEqual(p.locator("#notes li").all_text_contents(), ["Spacing", "Rendered", "Offline"])

    def test_compact_toolbar_and_tooltips(self):
        p = self.page
        self.generate(3)
        p.locator("#compare").hover()
        expect(p.locator("#compareHint")).to_be_visible()
        p.keyboard.press("Escape")
        expect(p.locator("#compareHint")).to_be_hidden()
        p.locator("#overview").focus()
        p.keyboard.press("Tab")
        expect(p.locator("#compareHint")).to_be_visible()
        p.keyboard.press("Escape")
        for width in (1440, 1081, 960, 768, 631, 630, 390, 360, 320):
            with self.subTest(width=width):
                p.set_viewport_size({"width": width, "height": 800})
                for mode, control in (("compare", "#shared"), ("overview", "#sides")):
                    if width <= 630:
                        p.click("#switchMode")
                    p.click("#" + mode)
                    rect = p.locator(control).bounding_box()
                    self.assertAlmostEqual(rect["x"] + rect["width"] / 2, width / 2, delta=1)
                    self.assertLessEqual(p.locator(".toolbar").bounding_box()["height"], 74)
                    self.assertEqual(p.evaluate("document.documentElement.scrollWidth"), width)
                    self.assertTrue(p.evaluate("""() => {
                        const items = [...document.querySelector('.deck').children]
                          .filter(el => el.offsetWidth).map(el => el.getBoundingClientRect());
                        return items.length === 3 && items[0].right <= items[1].left &&
                          items[1].right <= items[2].left;
                    }"""))
        p.click("#filterToggle")
        p.fill("#search", "Missing")
        p.keyboard.press("Escape")
        self.assertFalse(p.is_visible("#filters"))
        p.click("#clear")
        self.assertTrue(p.is_visible("#search"))
        p.select_option("#device", "Tablet")
        p.click("#density")
        p.click("#filterToggle")
        self.assertEqual(p.locator("article:visible").count(), 1)
        p.click("#switchMode")
        p.click("#focus")
        self.assertEqual(p.input_value("#picker"), "Screen 1")
        p.keyboard.press("Escape")
        expect(p.locator("#switchMode")).to_be_focused()

    def test_compare_handle_sync_and_mobile_overview_order(self):
        p = self.page
        self.generate(3)
        p.set_viewport_size({"width": 390, "height": 844})
        card = p.locator("article").first
        before, after = [card.locator(".shots img").nth(i).bounding_box() for i in (0, 1)]
        caption = card.locator(".descriptions p").first.bounding_box()
        self.assertLessEqual(before["y"] + before["height"], caption["y"])
        self.assertLess(caption["y"], after["y"])
        p.click("#switchMode")
        p.click("#compare")
        for width in (390, 1280):
            with self.subTest(width=width):
                p.set_viewport_size({"width": width, "height": 844})
                heights = p.eval_on_selector_all(".viewport", "frames => frames.map(frame => frame.clientHeight)")
                self.assertEqual(len(set(heights)), 1)
                self.assertGreater(heights[0], 200)
                for index, fraction in [(0, .75), (2, .25)]:
                    row = p.locator("article").nth(index)
                    grip = row.locator(".grip")
                    grip.scroll_into_view_if_needed()
                    handle = grip.bounding_box()
                    frame = row.locator(".shots").bounding_box()
                    y = handle["y"] + handle["height"] / 2
                    p.mouse.move(handle["x"] + handle["width"] / 2, y)
                    p.mouse.down()
                    p.mouse.move(frame["x"] + frame["width"] * fraction, y, steps=5)
                    p.mouse.up()
                    self.assertFalse(p.is_visible("dialog"))
                    value = p.input_value("#global")
                    self.assertAlmostEqual(int(value), fraction * 100, delta=2)
                    self.assertTrue(p.eval_on_selector_all(".shots img:last-child",
                        "(images, percent) => images.length === 3 && images.every(img => "
                        "getComputedStyle(img).clipPath.endsWith(' ' + percent + '%)'))", value))
                self.assertEqual(p.locator(".more:visible").count(), 3)
                self.assertIn("Old state 0", card.inner_text())
                self.assertIn("New state 0", card.inner_text())
        card.locator(".shots img").first.click(position={"x": 8, "y": 10})
        self.assertTrue(p.is_visible("#viewer"))
        self.assertEqual(p.input_value("#local"), "50")

    def test_focus_compact_controls_and_download_row(self):
        p = self.page
        self.generate(3)
        p.click("#focus")
        for width in (320, 390, 768, 871, 1440):
            with self.subTest(width=width):
                p.set_viewport_size({"width": width, "height": 844})
                bar = p.locator(".focus-bar").bounding_box()
                self.assertLessEqual(bar["height"], 114 if width <= 870 else 68)
                for name in ["Slider", "Side by side", "Fit width"]:
                    control = p.get_by_role("button", name=name, exact=True)
                    p.mouse.move(0, 0)
                    control.hover()
                    expect(control.locator(".hint")).to_be_visible()
                    tooltip = control.locator(".hint").bounding_box()
                    self.assertGreaterEqual(tooltip["x"], 0)
                    self.assertLessEqual(tooltip["x"] + tooltip["width"], width)
                    control.click()
                p.click("#slider")
                footer = [p.locator("#" + key).bounding_box() for key in ("left", "local", "right")]
                self.assertAlmostEqual(footer[0]["y"], footer[1]["y"], delta=2)
                self.assertAlmostEqual(footer[1]["y"], footer[2]["y"], delta=2)
                self.assertGreater(footer[1]["width"], 70)
                self.assertIn("Old state 0", p.inner_text("#reading"))
                self.assertIn("New state 0", p.inner_text("#reading"))
                self.assertTrue(p.evaluate("""() => [...document.querySelectorAll('.focus-bar button')]
                    .every(el => el.clientWidth >= 40 && el.clientHeight >= 40)"""))
        p.locator("#slider").focus()
        p.keyboard.press("Tab")
        expect(p.locator("#paired .hint")).to_be_visible()
        p.keyboard.press("Escape")
        expect(p.locator("#paired .hint")).to_be_hidden()
        expect(p.locator("dialog")).to_be_visible()
        p.keyboard.press("Escape")
        expect(p.locator("dialog")).to_be_hidden()

    def test_gallery_filtering_lazy_loading_and_shared_split(self):
        p = self.page
        self.generate(30)
        self.assertEqual(p.locator("details[open]").count(), 10)
        self.assertEqual(p.locator("article:visible").count(), 30)
        p.wait_for_selector(".shots img[src]")
        self.assertLess(p.locator(".shots img[src]").count(), 60)
        p.click("summary")
        self.assertEqual(p.locator("article:visible").count(), 27)
        p.click("summary")
        p.click("#density")
        self.assertGreater(p.locator("article").nth(1).bounding_box()["x"], p.locator("article").first.bounding_box()["x"])
        for side in ("before", "after", "both"):
            p.click(f'[data-side="{side}"]')
            self.assertEqual(p.locator(".shots img:visible").count(), 60 if side == "both" else 30)
        p.click("#compare")
        p.locator("#global").press("Home")
        p.locator("#global").press("ArrowRight")
        self.assertTrue(p.eval_on_selector_all(".shots img:last-child",
            "all => all.every(img => getComputedStyle(img).clipPath.endsWith(' 1%)'))"))
        p.click("#allBefore")
        self.assertEqual(p.input_value("#global"), "100")
        p.click("#allAfter")
        self.assertEqual(p.input_value("#global"), "0")
        p.select_option("#device", "Mobile")
        self.assertEqual(p.locator("article:visible").count(), 10)
        p.fill("#search", "larger")
        self.assertEqual(p.locator("article:visible").count(), 1)
        p.locator("article:visible .more").hover()
        self.assertIn("<b>Checked</b>", p.inner_text("#tip"))
        self.assertEqual(p.locator("#tip b").count(), 0)
        p.keyboard.press("Escape")
        p.click("#focus")
        self.assertEqual(p.locator("#picker option").count(), 1)
        p.click("#close")
        p.fill("#search", "missing")
        self.assertTrue(p.is_disabled("#focus"))
        p.click("#clear")
        self.assertEqual(p.locator("article:visible").count(), 30)
        p.locator(".preview").last.scroll_into_view_if_needed()
        expect(p.locator('[data-index="29"]').first).to_have_js_property("naturalWidth", 390)
        self.assertEqual(p.locator(".toolbar").bounding_box()["y"], 0)

    def test_explanations_follow_the_selected_screen(self):
        p = self.page
        self.generate(6)
        self.assertEqual(p.locator("#index a").count(), 2)
        p.click("summary")
        p.locator("#index a").first.click()
        self.assertTrue(p.locator("details").first.evaluate("el => el.open"))
        p.fill("#search", "Old state 2")
        card = p.locator("article:visible")
        self.assertEqual(card.count(), 1)
        self.assertIn("New state 2", card.inner_text())
        self.assertIn("Larger controls", card.inner_text())
        p.click('[data-side="before"]')
        self.assertNotIn("New state 2", card.inner_text())
        p.click("#compare")
        self.assertIn("Old state 2", card.inner_text())
        self.assertIn("New state 2", card.inner_text())
        button = card.locator(".more")
        button.hover()
        expect(p.locator("#tip")).to_be_visible()
        self.assertIn("Larger controls", p.inner_text("#tip"))
        p.keyboard.press("Escape")
        expect(p.locator("#tip")).to_be_hidden()
        p.mouse.move(0, 0)
        card.locator(".card-head").focus()
        p.keyboard.press("Tab")
        expect(p.locator("#tip")).to_be_visible()
        p.keyboard.press("Escape")
        p.fill("#search", "")
        p.click("#focus")
        p.select_option("#picker", "Screen 2")
        self.assertIn("Old state 2", p.inner_text("#reading"))
        self.assertIn("<b>Checked</b>", p.inner_text("#reading"))
        p.click("#next")
        self.assertIn("New state 3", p.inner_text("#reading"))
        self.assertNotIn("Old state 2", p.inner_text("#reading"))

    def test_focus_navigation_zoom_pan_and_download(self):
        p = self.page
        self.generate(3)
        p.click("#compare")
        p.click("#focus")
        p.keyboard.press("ArrowRight")
        self.assertEqual(p.input_value("#picker"), "Screen 1")
        p.click("#next")
        self.assertEqual(p.input_value("#picker"), "Screen 2")
        p.locator("#local").press("Home")
        p.locator("#local").press("ArrowRight")
        self.assertEqual(p.input_value("#local"), "1")
        self.assertEqual(p.input_value("#global"), "50")
        handle = p.locator("#handle").bounding_box()
        rect = p.locator("#canvas").bounding_box()
        p.mouse.move(handle["x"] + 22, handle["y"] + 22)
        p.mouse.down()
        p.mouse.move(rect["x"] + rect["width"] * .75, handle["y"] + 22)
        p.mouse.up()
        self.assertAlmostEqual(int(p.input_value("#local")), 75, delta=1)
        p.click("#paired")
        p.click("#plus")
        self.assertEqual(p.inner_text("#zoomValue"), "200%")
        panes = p.locator(".pane")
        panes.last.evaluate("el => el.scrollTo(90, 320)")
        expect(panes.first).to_have_js_property("scrollTop", 320)
        box = panes.first.bounding_box()
        p.mouse.move(box["x"] + 180, box["y"] + 200)
        p.mouse.down()
        p.mouse.move(box["x"] + 130, box["y"] + 80)
        p.mouse.up()
        for pane in (panes.first, panes.last):
            expect(pane).to_have_js_property("scrollTop", 440)
            expect(pane).to_have_js_property("scrollLeft", 140)
        p.click("#fit")
        self.assertEqual(p.inner_text("#zoomValue"), "100%")
        with p.expect_download() as event:
            p.click("#right")
        with Image.open(event.value.path()) as image:
            self.assertEqual(image.size, (390, 2400))
            self.assertEqual(image.getpixel((0, 0)), (0, 0, 255))
        p.select_option("#picker", "Screen 0")
        self.assertTrue(p.is_disabled("#prev"))
        p.keyboard.press("Escape")
        self.assertTrue(p.is_visible("#shared"))
