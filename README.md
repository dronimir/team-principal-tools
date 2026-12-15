# Team Principal career tools by Onimir
[Download the save editor and Cheat Engine table](https://dronimir.github.io/team-principal-tools/) for Team Principal: A Racing Manager.

English preview for single-player careers. Extract one of the two downloads and read Editor.txt or Table.txt first. Always back up the original save.

* CareerEditor.html opens a Formula schema 3 JSON save in a desktop browser. It exports a separate edited copy. No installation, external libraries or network access required.
* TeamPrincipal-EN.CT is the complete, readable Cheat Engine table. It includes executable Lua, assembly and Python. Use a fresh Cheat Engine session on Windows. The table changes the running game.
* index.html is the download page. The preview links to a local source bundle until a public repository is verified.

## Reproduce the release

Use Python 3 and run `python release.py` from a clean checkout. The build uses the standard library. The public directory contains the page and downloads. For the hosted version, verify the public repository while signed out and run `python release.py --github` in a fresh checkout. The hosted directory replaces the local bundle link with the GitHub link.

## Checks

* With lupa installed, run `python check.py TeamPrincipal-EN.CT` for static checks.
* With Python Playwright and its Chromium browser installed, run `python test_editor.py path/to/manual.json` with a local Formula career. This checks an offline export and compares it with the original. Never upload personal saves or logs.

Live gameplay and in-game reloading are unverified. Results may change with game updates.
