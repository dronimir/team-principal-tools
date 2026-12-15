from pathlib import Path
import re
import zipfile
import hashlib
import sys

out = Path("hosted" if sys.argv[1:] == ["--github"] else "public")
out.mkdir(exist_ok=True)


def read(name):
    data = Path(name).read_bytes()
    assert not re.search(
        rb"(?i)[\w.+-]+@|https?://|/home/|/mnt/|[a-z]:\\|[\\/]users[\\/]|onimir\d|mailto:|tel:",
        data,
    ), name
    assert b"Onimir" in data
    return data


page = read("index.html")
source = "Onimir-Source.zip"
if sys.argv[1:] == ["--github"]:
    page = page.replace(
        b'download href="Onimir-Source.zip">Download full source ZIP',
        b'href="https://github.com/dronimir/team-principal-tools">View full source on GitHub',
    )
    url = b"https://dronimir.github.io/team-principal-tools/"
    page = page.replace(
        b"<style>",
        b'<link rel="canonical" href="'
        + url
        + b'">\n<meta property="og:url" content="'
        + url
        + b'">\n<style>',
    )
    assert b"View full source on GitHub" in page and page.count(url) == 2
elif sys.argv[1:]:
    raise SystemExit("Use --github only after checking the public repository.")
(out / "index.html").write_bytes(page)
for kind, files in [
    ("Career-Editor", ["CareerEditor.html", "Editor.txt"]),
    ("Cheat-Table", ["TeamPrincipal-EN.CT", "Table.txt"]),
]:
    dest = out / f"Onimir-{kind}.zip"
    with zipfile.ZipFile(dest, "w") as archive:
        for name in files:
            meta = zipfile.ZipInfo(name)
            meta.create_system = 0
            archive.writestr(meta, read(name), compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(dest) as z:
        assert z.namelist() == files and not z.comment
        for item in z.infolist():
            assert (
                not item.extra
                and not item.comment
                and z.read(item) == read(item.filename)
            )
    print(hashlib.sha256(dest.read_bytes()).hexdigest(), dest)
if len(sys.argv) == 1:
    with zipfile.ZipFile(out / source, "w") as archive:
        for name in (
            "CareerEditor.html",
            "Editor.txt",
            "TeamPrincipal-EN.CT",
            "Table.txt",
            "index.html",
            "README.md",
            "check.py",
            "test_editor.py",
            "release.py",
            ".gitignore",
        ):
            archive.writestr(
                zipfile.ZipInfo(name),
                Path(name).read_bytes(),
                compress_type=zipfile.ZIP_DEFLATED,
            )
assert {p.name for p in out.iterdir()} == (
    {source} if len(sys.argv) == 1 else set()
) | {
    "index.html",
    "Onimir-Career-Editor.zip",
    "Onimir-Cheat-Table.zip",
}
