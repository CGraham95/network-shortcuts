# network-shortcuts

A collection of Apple Shortcuts for the Liquid Networx network team. Where a
tool needs a macOS script, it lives in its own folder with that script and a
README; otherwise the `.shortcut` file in `shortcuts/` is self-contained.

Everything is stdlib-only Python 3 (`/usr/bin/python3`, Xcode Command Line
Tools). Nothing to install. macOS-only for the clipboard/pbpaste paths.

## Tools

| Tool | Status | What it does |
|------|--------|--------------|
| [wtp-table](wtp-table/) | Working + exported | AP status table from managed-FortiAP CLI output |
| Subnet Cheatsheet | `.shortcut` only | CIDR/mask/wildcard cheat sheet |
| Password Generator | `.shortcut` only | Fortinet-friendly admin password |
| File Hash | `.shortcut` only | Hash a file |

## Repository layout

```
wtp-table/           # folder for tools with script dependencies
  wtp_table.py
  README.md
shortcuts/           # exported .shortcut files for team distribution
```

## Sharing with the team

- Scripts (wtp-table): clone this repo.
- Shortcuts: grab the exported `.shortcut` from `shortcuts/`, AirDrop or open
  it. First import of an outside shortcut requires System Settings → Privacy &
  Security → Shortcuts → **Allow Untrusted Shortcuts**.

## Contributing

Self-contained shortcuts go straight in `shortcuts/` with a row in the table.
Tools with script dependencies get their own folder. Don't commit customer
CLI output — `.gitignore` already blocks `*.log` and `captures/`.
