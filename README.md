# network-shortcuts

A collection of Apple Shortcuts (and the macOS scripts behind them) for the
Liquid Networx network team. Each tool lives in its own folder with its
script, a README, and — when exported — its `.shortcut` file.

Everything is stdlib-only Python 3 (`/usr/bin/python3`, Xcode Command Line
Tools). Nothing to install. macOS-only for the clipboard/pbpaste paths.

## Tools

| Tool | Status | What it does |
|------|--------|--------------|
| [wtp-table](wtp-table/) | Working + exported | AP status table from managed-FortiAP CLI output |
| [subnet-cheatsheet](subnet-cheatsheet/) | Shortcut exported, script TBD | CIDR/mask/wildcard cheat sheet |
| [password-generator](password-generator/) | Shortcut exported, script TBD | Fortinet-friendly admin password generator |
| File Hash | Shortcut exported, not yet in repo | Hash a file |

## Repository layout

```
wtp-table/           # one folder per tool
  wtp_table.py
  README.md
subnet-cheatsheet/
password-generator/
shortcuts/           # exported .shortcut files for team distribution
```

## Sharing with the team

- Scripts: clone this repo.
- Shortcuts: grab the exported `.shortcut` from `shortcuts/`, AirDrop or open
  it. First import of an outside shortcut requires System Settings → Privacy &
  Security → Shortcuts → **Allow Untrusted Shortcuts**.

## Contributing

Keep tools self-contained (one folder, one script, one README), stdlib-only,
and macOS-friendly. Don't commit customer CLI output — `.gitignore` already
blocks `*.log` and `captures/`.
