[![Team Principal career tools by Onimir](assets/preview.png)](https://dronimir.github.io/team-principal-tools/)

# Team Principal: A Racing Manager — Career Editor and Cheat Engine table

[Open Career Editor](https://dronimir.github.io/team-principal-tools/CareerEditor.html) · [Full features list](#full-features-list) · [Downloads and guides](https://dronimir.github.io/team-principal-tools/) · [SHA-256 checksums](https://dronimir.github.io/team-principal-tools/SHA256SUMS.txt)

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

**Sponsor prestige fix** — If you downloaded an earlier table, replace it with the [updated .CT](https://dronimir.github.io/team-principal-tools/TeamPrincipal-EN.CT). The command now reports how many requirements it removed. Tested with the game’s contract checks and save loader in isolation.

1. On Windows, install [Cheat Engine from its official site](https://www.cheatengine.org/downloads.php) if needed. The game supplies its own runtime.
2. Load a single-player career. Open TeamPrincipal-EN.CT in a fresh Cheat Engine session. Review the Lua prompt. The table runs scripts in the game. Only approve trusted files.
3. Enable live sync, check Active team and wait for Status 1. Edit or freeze numeric values. Run one action at a time and check Last action.
4. The table covers finances, reputation, session chassis stats, HQ, development, production, parts, drivers, staff, contracts, morale, sponsors and negotiations. For S+ setup, select your Formula driver in the pits, enable S+ and open chief mechanic advice.
5. Unfreeze values and turn off S+ and live sync before switching careers or closing the tools. Completed changes remain until you restore a backup.

[Full command list](https://dronimir.github.io/team-principal-tools/#table-guide). Live play and in-game reloading are unverified.

## Full features list

**Both** means the Career Editor and the Cheat Engine table. **Table only** requires Cheat Engine on Windows. Use one tool at a time and back up your manual save first.

### 💰 Finances & Reputation

- **Both** — Edit cash, season budget, team prestige and board confidence.
- **Both** — Clear loans and reset the negative balance streak.
- **Table only** — Freeze any of these four values. The game may recalculate budget and prestige.
- **Table only** — Add $100 million or $500 million, or set your balance to $1 billion.

### 🏢 Headquarters & Facilities

- **Both** — Reset facility wear.
- **Table only** — Upgrade every facility by one level or maximize all levels. Both options exclude the engine plant.
- **Table only** — Finish current construction immediately.

### 🏎️ Car Performance

- **Both** — Repair owned car, engine, supplier and ERS parts to 100%, including destroyed parts with condition data.
- **Table only** — Edit or freeze pace, braking, acceleration, tyre management and chassis reliability for the current session.
- **Table only** — Add 5 points to all chassis stats for a lasting upgrade, capped at 100.

### ⚙️ Engine & Development

- **Both** — Add 5 points to power, reliability and fuel efficiency on owned engines, capped at 100.
- **Table only** — Finish the current or future chassis project.
- **Table only** — Complete all aerodynamic projects in the design phase.
- **Table only** — Finish the factory production queue.
- **Table only** — Maximize ERS research and create a new design.

### 🏁 Race Setup

- **Table only** — Enable automatic S+ setup for the selected Formula driver in the pits.
- **Table only** — Ask the chief mechanic for advice during practice, testing or qualifying to apply the recommended setup.

### 👨‍✈️ Drivers

- **Both** — Maximize cornering, braking, consistency, smoothness and control at 20. Set talent to 100.
- **Both** — Set annual pay to $100,000 per driver.
- **Table only** — Raise driving skills by 1 point and talent by 5.
- **Table only** — Boost long-term morale.
- **Table only** — Extend contracts by two years and cancel deals with other teams.

### 👨‍🔧 Staff

- **Both** — Maximize staff skills and talent at 20.
- **Both** — Set annual pay to $100,000 per staff member.
- **Table only** — Raise skills and talent by 1 point.
- **Table only** — Boost long-term morale.
- **Table only** — Extend contracts by two years and cancel deals with other teams.

### 🤝 Sponsors & Negotiations

- **Table only** — Extend sponsor agreements by two seasons.
- **Table only** — Double current sponsor payments.
- **Table only** — Maximize sponsor happiness and unblock sponsors.
- **Table only** — Remove minimum prestige requirements across the sponsor market in the base game or the 2026 Realistic Season Mod. Other contract rules still apply.
- **Table only** — Reset cooldowns and irritation in unresolved personnel negotiations. Restore attempts unless talks have failed.

### 🛠️ Additional Features

- **Editor only** — Edit a manual Formula save locally in your browser, online or offline.
- **Editor only** — Reset your edits or export a new copy without overwriting the original.
- **Table only** — Detect the active team, edit values in real time and freeze numeric values.
- **Both** — Free to use, with publicly available source code and no separate Python installation.

The editor changes current contracts only. The table can also affect future signings. Both tools are unofficial single-player previews. Live gameplay and reloading edited saves in the game remain unverified.

## For developers only

The source includes the editor, the readable table, the installer and the packaging and test tools. The published files are in docs. Players can skip this section.

* On Windows with the .NET Framework compiler, or WSL with Windows interop, run `python -B release.py --github` using Python 3.10+ to generate hosted. Omit the flag for a local preview with source ZIP. The compiler embeds the same CareerEditor.html. Independent builds can have different EXE hashes.
* Run `python check.py TeamPrincipal-EN.CT` with lupa. Run `python test_release.py` and `python test_editor.py path/to/manual.json` with Playwright and Chromium. Use local saves only.
* Compare downloaded files with SHA256SUMS.txt using `Get-FileHash` in PowerShell. A matching SHA-256 confirms matching bytes, not publisher identity or safety.


## Support Onimir

Both tools and all guides are free. If they saved you time, a coffee helps me test updates and keep the instructions current.

[![Buy me a coffee](assets/coffee.svg)](https://buymeacoffee.com/onimir)
