"""Build the download page, including its feature list from the actual table."""

from pathlib import Path
from html import escape
from hashlib import sha256
from xml.etree import ElementTree
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import re
import sys
from shutil import copyfile
from windows import build_installer

if sys.argv[1:] not in ([], ["--github"]):
    raise SystemExit("Use release.py [--github]")
hosted = len(sys.argv) > 1
out = Path("hosted" if hosted else "public")
out.mkdir(exist_ok=True)
editor = "CareerEditor.html"
table = "TeamPrincipal-EN.CT"
installer = "Onimir-Career-Editor.exe"


def check(data):
    for text in (data, data.decode("utf-16-le", errors="ignore").encode()):
        assert not re.search(
            rb"(?i)[\w.+-]+@|/home/|/mnt/|[a-z]:\\|[\\/]users[\\/]|onimir\d|mailto:|tel:",
            text,
        )


def fingerprint(files):
    digest = sha256()
    for path in sorted(files):
        data = Path(path).read_bytes()
        if Path(path).suffix in {".svg", ".webmanifest"}:
            data = data.replace(b"\r\n", b"\n")
        digest.update(sha256(data).digest())
    return digest.hexdigest()


def archive(filename, files):
    with ZipFile(out / filename, "w") as z:
        for name in files:
            meta = ZipInfo(name)
            meta.create_system = 0
            z.writestr(meta, Path(name).read_bytes(), compress_type=ZIP_DEFLATED)
    with ZipFile(out / filename) as z:
        assert z.namelist() == files and not z.comment
        for item in z.infolist():
            assert (
                not item.extra
                and not item.comment
                and z.read(item) == Path(item.filename).read_bytes()
            )


def label(row):
    return escape(row.findtext("Description").strip('"'))


root = ElementTree.parse(table).find("CheatEntries/CheatEntry")
groups = {"Live sync, status and S+ setup": [label(root)]}
for row in root.findall("CheatEntries/CheatEntry"):
    if row.findtext("GroupHeader") == "1":
        groups[label(row)] = [label(r) for r in row.findall("CheatEntries/CheatEntry")]
    else:
        groups["Live sync, status and S+ setup"].append(label(row))
entries = "\n".join(
    f"<details><summary>{title}</summary><ul>"
    + "".join(f"<li>{value}</li>" for value in values)
    + "</ul></details>"
    for title, values in groups.items()
)
coffee = (
    '<a href="https://buymeacoffee.com/onimir" target="_blank" rel="noopener noreferrer">'
    '<img src="assets/coffee.svg" alt="Buy me a coffee" width="192" height="46"></a>'
)
page = (
    Path("index.html")
    .read_text(encoding="utf-8")
    .replace("<!-- TABLE ENTRIES -->", entries)
    .replace("<!-- SUPPORT TOP -->", coffee)
    .replace("<!-- SUPPORT BOTTOM -->", coffee)
)
downloads = [
    editor,
    table,
    installer,
    "Onimir-Career-Editor.zip",
    "Onimir-Cheat-Table.zip",
]
assets = [
    "assets/" + name
    for name in (
        "manifest.webmanifest",
        "icon-192.png",
        "icon-512.png",
        "icon-512-maskable.png",
        "apple-touch-icon.png",
        "favicon.ico",
        "coffee.svg",
        "mark.svg",
        "formula.svg",
        "finances.png",
        "repairs.png",
        "preview.png",
    )
]
# Recheck images and metadata for personal information before approving new artwork.
if (
    fingerprint(assets)
    != "2191f50bc11f5dc3fdd1205ed32315fb4014cff9b9397fb0e2550917a8d43f53"
):
    raise ValueError(
        "Review artwork and metadata before updating the asset fingerprint"
    )
(out / "assets").mkdir(exist_ok=True)
for name in assets:
    copyfile(name, out / name)
assert set((out / "assets").iterdir()) == {out / a for a in assets}
if hosted:
    url = "https://dronimir.github.io/team-principal-tools/"
    page = page.replace(
        "<style>",
        f'<meta property="og:image" content="{url}assets/preview.png">\n'
        '<meta property="og:image:width" content="1200">\n'
        '<meta property="og:image:height" content="630">\n'
        '<meta property="og:image:alt" content="Team Principal career tools by Onimir with a blue Formula car">\n'
        '<meta name="twitter:card" content="summary_large_image">\n'
        f'<link rel="canonical" href="{url}">\n<meta property="og:url" content="{url}">\n<style>',
    )
else:
    page = page.replace(
        "</footer>",
        '<a download href="Onimir-Source.zip">Download full source ZIP</a></footer>',
    )
    downloads.append("Onimir-Source.zip")
    archive(
        downloads[-1],
        [
            editor,
            "Editor.txt",
            table,
            "Table.txt",
            "index.html",
            "README.md",
            "check.py",
            "test_editor.py",
            "test_release.py",
            "release.py",
            "windows.py",
            "CareerInstaller.cs",
            "TestInstaller.cs",
            ".gitignore",
            *assets,
        ],
    )
for name in (editor, table, "Table.txt", "Editor.txt"):
    data = Path(name).read_bytes()
    check(data)
    assert b"Onimir" in data
    if hosted and name == editor:
        # Keep the downloadable ZIP and scanned installer self-contained.
        data = (
            data.decode()
            .replace("style-src", "img-src 'self'; style-src")
            .replace(
                "<main>",
                '<main><nav style="display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap;margin-bottom:16px"><a href="index.html">← Tools and guides</a>'
                + coffee
                + "</nav>",
            )
            .replace(
                "</main>",
                '<div style="text-align:center"><p>Enjoying the editor? Support Onimir.</p>'
                + coffee
                + "</div></main>",
            )
            .encode()
        )
        check(data)
    if name in (editor, table):
        (out / name).write_bytes(data)
# Preserve the scanned installer during website-only releases.
binary = out / installer
if (
    not binary.is_file()
    or sha256(binary.read_bytes()).hexdigest()
    != "685e8d569db75527e40f8bba558bf8ead95fe7a7b730475e3b8cb20a38ff0adf"
    or fingerprint(["CareerInstaller.cs", "TestInstaller.cs", "windows.py", editor])
    != "7ac1de91de74811b4fcf37b34e8dd1241f1f988258521d0122827f0f0ca75baa"
    or Path(editor).read_bytes() not in binary.read_bytes()
):
    build_installer(out)
archive("Onimir-Career-Editor.zip", [editor, "Editor.txt"])
archive("Onimir-Cheat-Table.zip", [table, "Table.txt"])
check(page.encode())
(out / "index.html").write_bytes(page.encode())
sums = []
for name in downloads:
    data = (out / name).read_bytes()
    if name == installer:
        check(data)
    sums.append(f"{sha256(data).hexdigest()}  {name}\n")
(out / "SHA256SUMS.txt").write_bytes("".join(sums).encode())
assert {p.name for p in out.iterdir()} == set(downloads) | {
    "SHA256SUMS.txt",
    "index.html",
    "assets",
}
print("".join(sums))
