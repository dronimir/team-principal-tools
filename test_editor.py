from playwright.sync_api import sync_playwright
from pathlib import Path
import json
import sys
import tempfile

p = Path(sys.argv[1])
raw = p.read_bytes()
d = json.loads(raw)
key = d["player_team"]
with sync_playwright() as pw, tempfile.TemporaryDirectory() as temp:
    b = pw.chromium.launch()
    page = b.new_page(offline=True)
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.goto(Path("CareerEditor.html").resolve().as_uri())
    page.set_default_timeout(2500)
    page.locator("#file").set_input_files(p)
    page.wait_for_selector("#team")
    assert page.locator("#team").inner_text() == key
    page.locator("#balance_m").fill("425.5")
    for box in page.locator("[type=checkbox]").all():
        box.check()
    with page.expect_download() as save:
        page.locator("#export").click()
    out = Path(temp) / "copy.json"
    save.value.save_as(out)
    data = json.loads(out.read_bytes())
    assert data["teams"][key]["balance_m"] == 425.5
    for k, t in d["teams"].items():
        if k != key:
            assert data["teams"][k] == t
    for k in d.keys() - {"teams", "drivers", "staff"}:
        assert d[k] == data[k]
    for k in ("drivers", "staff"):
        for old, new in zip(d[k], data[k], strict=True):
            if (old.get("contract") or {}).get("team") != key:
                assert new == old
            else:
                assert new["contract"]["salary_m"] == 0.1
    page.evaluate(
        "() => {window.originalCreate = URL.createObjectURL; URL.createObjectURL = () => { throw Error() }}"
    )
    page.locator("#export").click()
    assert page.locator("#error").inner_text()
    assert not page.locator("#notice").inner_text()
    page.evaluate("() => {URL.createObjectURL = window.originalCreate}")
    with page.expect_download():
        page.locator("#export").click()
    assert not page.locator("#error").inner_text()
    page.locator("#reset").click()
    assert (
        float(page.locator("#balance_m").input_value()) == d["teams"][key]["balance_m"]
    )
    assert not page.locator(":checked").count()
    page.set_viewport_size(dict(width=360, height=800))
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    for bad in [
        b'{"schema_version":3,"player_team":"A","game_mode":"formula","teams":{"A":{"balance_m":0,"balance_m":1}}}',
        b'{"schema_version":3,"player_team":"A","game_mode":"formula","teams":{"A":{"balance_m":0,"x":1e-500}}}',
        b"{}",
        b"x",
        b'{"schema_version":3,"player_team":"__proto__","teams":{}}',
    ]:
        page.locator("#file").set_input_files(
            dict(name="bad.json", mimeType="application/json", buffer=bad)
        )
        page.wait_for_selector("#error:not(:empty)")
        assert not page.locator("#export").is_visible()
    assert not errors, errors
    assert raw == p.read_bytes()
    b.close()
    print(
        "offline import, all actions, rival isolation, reset, invalid files, mobile and export OK"
    )
