[![Team Principal career tools by Onimir](assets/preview.png)](https://dronimir.github.io/team-principal-tools/)

# Team Principal: A Racing Manager — Career Editor and Cheat Engine table

[Open Career Editor](https://dronimir.github.io/team-principal-tools/CareerEditor.html) · [Downloads and all features](https://dronimir.github.io/team-principal-tools/) · [SHA-256 checksums](https://dronimir.github.io/team-principal-tools/SHA256SUMS.txt)

[![Buy me a coffee](assets/coffee.svg)](https://buymeacoffee.com/onimir)

**No Python installation is needed to play.** Both tools are free, unofficial English previews by Onimir. Make a manual backup and use one tool at a time.

> **Windows warning** — The optional EXE is unsigned because this free project has not purchased a code-signing certificate. Microsoft Defender SmartScreen may report an unknown publisher or an unfamiliar download. A reputation warning alone does not mean malware was found. New files can trigger it even when signed. If warned, cancel and use [Open Career Editor](https://dronimir.github.io/team-principal-tools/CareerEditor.html) for the same features. Keep security protections enabled. Stop if your antivirus reports a threat. [How Microsoft explains reputation](https://learn.microsoft.com/en-us/windows/apps/package-and-deploy/smartscreen-reputation)

Microsoft Defender found no threats on 15 December 2026 in the installer with SHA-256 `685e8d569db75527e40f8bba558bf8ead95fe7a7b730475e3b8cb20a38ff0adf`. The result applies only to this file and does not guarantee safety.

## Choose a tool

| What you want to do | Open or download | Requirements |
| --- | --- | --- |
| Edit a saved career | [Open in browser](https://dronimir.github.io/team-principal-tools/CareerEditor.html) | A manual Formula save |
| Work offline | [Career Editor ZIP](https://dronimir.github.io/team-principal-tools/Onimir-Career-Editor.zip) | Extract and open the HTML file |
| Change a live session | [Cheat Engine table and guide](https://dronimir.github.io/team-principal-tools/Onimir-Cheat-Table.zip) | Windows and Cheat Engine |

## Career Mode · [Full guide](Editor.txt)

1. Close the game. Open the editor in your browser, extract the ZIP and open CareerEditor.html, or run the optional Windows installer once. It opens the editor and places an offline HTML file on your desktop. Remove that file to uninstall.
2. In Steam, right-click Team Principal → Manage → Browse local files → saves. Select a manual Formula JSON save (schema 3) in the editor. Check your team.
3. Edit cash, budget, prestige or board confidence. Clear debt, restore facilities, repair parts, upgrade engines, maximize current driver and staff skills or reduce their salaries.
4. Download the edited copy. Move it into saves under a new name. Check the loaded career before continuing. Keep the original backup.

![Apex Racing example budget in the Career Editor](assets/finances.png)

![Team actions with repairs selected](assets/repairs.png)

*Screenshots use a fictional team.*

## Cheat Engine · [Full guide and status codes](Table.txt)

1. On Windows, install [Cheat Engine from its official site](https://www.cheatengine.org/downloads.php) if needed. The game supplies its own runtime.
2. Load a single-player career. Open TeamPrincipal-EN.CT in a fresh Cheat Engine session. Review the Lua prompt. The table runs scripts in the game. Only approve trusted files.
3. Enable live sync, check Active team and wait for Status 1. Edit or freeze numeric values. Run one action at a time and check Last action.
4. The table covers finances, reputation, session chassis stats, HQ, development, production, parts, drivers, staff, contracts, morale, sponsors and negotiations. For S+ setup, select your Formula driver in the pits, enable S+ and open chief mechanic advice.
5. Unfreeze values and turn off S+ and live sync before switching careers or closing the tools. Completed changes remain until you restore a backup.

[Full command list](https://dronimir.github.io/team-principal-tools/#table-guide). Live play and in-game reloading are unverified.

## For developers only

The source includes the editor, the readable table, the installer and the packaging and test tools. The published files are in docs. Players can skip this section.

* On Windows with the .NET Framework compiler, or WSL with Windows interop, run `python -B release.py --github` using Python 3.10+ to generate hosted. Omit the flag for a local preview with source ZIP. The compiler embeds the same CareerEditor.html. Independent builds can have different EXE hashes.
* Run `python check.py TeamPrincipal-EN.CT` with lupa. Run `python test_release.py` and `python test_editor.py path/to/manual.json` with Playwright and Chromium. Use local saves only.
* Compare downloaded files with SHA256SUMS.txt using `Get-FileHash` in PowerShell. A matching SHA-256 confirms matching bytes, not publisher identity or safety.


## Support Onimir

Both tools and all guides are free. If they saved you time, a coffee helps me test updates and keep the instructions current.

[![Buy me a coffee](assets/coffee.svg)](https://buymeacoffee.com/onimir)
