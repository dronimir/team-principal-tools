"""Run after building the hosted download page."""

from pathlib import Path
from hashlib import sha256
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from zipfile import ZipFile
from xml.etree import ElementTree
from playwright.sync_api import sync_playwright

root = Path("hosted").resolve()
checks = (root / "SHA256SUMS.txt").read_text().splitlines()
assert len(checks) == 5
for line in checks:
    digest, name = line.split("  ")
    assert Path(name).name == name
    assert sha256((root / name).read_bytes()).hexdigest() == digest
installer = root / "Onimir-Career-Editor.exe"
editor = Path("CareerEditor.html").read_bytes()
online = (root / "CareerEditor.html").read_bytes()
assert online.split(b"<script>")[1] == editor.split(b"<script>")[1]
coffee = "https://buymeacoffee.com/onimir"
assert Path("README.md").read_text(encoding="utf-8").count(coffee) == 2


def check_support(page):
    links = page.locator(f'a[href="{coffee}"]')
    assert links.count() == 2
    for link in links.all():
        assert link.get_attribute("rel") == "noopener noreferrer"
        assert link.locator("img").evaluate("img => img.naturalWidth === 192")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")


assert installer.read_bytes().count(editor) == 1
assert (root / "TeamPrincipal-EN.CT").read_bytes() == Path(
    "TeamPrincipal-EN.CT"
).read_bytes()
for suffix, names in [
    ("Career-Editor", ["CareerEditor.html", "Editor.txt"]),
    ("Cheat-Table", ["TeamPrincipal-EN.CT", "Table.txt"]),
]:
    with ZipFile(root / ("Onimir-" + suffix + ".zip")) as z:
        assert z.namelist() == names
        for name in names:
            assert z.read(name) == Path(name).read_bytes()
handler = partial(SimpleHTTPRequestHandler, directory=str(root))
with ThreadingHTTPServer(("127.0.0.1", 0), handler) as server, sync_playwright() as pw:
    Thread(target=server.serve_forever, daemon=True).start()
    browser = pw.chromium.launch()
    page = browser.new_page()
    page.goto((root / "index.html").as_uri())
    page.locator("nav a").first.click()
    assert page.url == (root / "index.html").as_uri() + "#top"
    for width in (320, 360, 768, 1024, 1440):
        page.set_viewport_size(dict(width=width, height=820))
        page.goto(f"http://127.0.0.1:{server.server_port}/")
        check_support(page)
        assert page.locator("a[download]").count() == 4
        for link in page.locator("a[download]").all():
            with page.expect_download(timeout=4000) as down:
                link.click()
            assert (
                down.value.path().read_bytes()
                == (root / link.get_attribute("href")).read_bytes()
            )
        for shot in page.locator(".shots a").all():
            shot.click()
            assert page.locator("img").evaluate("img => img.naturalWidth") == 764
            page.go_back()
        assert page.locator(".shots img").count() == 2
        assert page.locator("header img").evaluate("img => img.naturalWidth > 0")
        for guide in ["career-guide", "table-guide"]:
            page.locator('a[href="#' + guide + '"]').click()
            assert page.url.endswith("#" + guide)
        for details in page.locator("details").all():
            if not details.evaluate("d=>d.open"):
                details.locator("summary").click()
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        assert "No Python installation" in page.locator("body").inner_text()
        assert (
            page.locator(
                'a[href="https://github.com/dronimir/team-principal-tools"]'
            ).count()
            == 1
        )
        table = page.locator("#table-guide").inner_text()
        for entry in ElementTree.parse("TeamPrincipal-EN.CT").iter("CheatEntry"):
            assert entry.findtext("Description").strip('"') in table
        page.locator('a[href="CareerEditor.html"]').click()
        assert page.locator("#file").is_visible()
        check_support(page)
    browser.close()
    server.shutdown()
print("Downloads, guides, all table entries and direct editor passed on all layouts")
