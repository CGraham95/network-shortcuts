# network-shortcuts

A collection of Apple Shortcuts for the Liquid Networx network team. Shortcuts
that need a macOS script get it here in `scripts/`; the rest are
self-contained and live in `shortcuts/`.

Everything is stdlib-only Python 3 (`/usr/bin/python3`, Xcode Command Line
Tools). Nothing to install. macOS-only for the clipboard/pbpaste paths.

## Tools

| Tool | Status | What it does |
|------|--------|--------------|
| [scripts/wtp_table.py](scripts/wtp_table.py) + WTP Status Table shortcut | Working + exported | AP status table from managed-FortiAP CLI output |
| Subnet Cheatsheet | `.shortcut` only | CIDR/mask/wildcard cheat sheet |
| Password Generator | `.shortcut` only | Fortinet-friendly admin password |
| File Hash | `.shortcut` only | Hash a file |

## Repository layout

```
scripts/             # one file per tool that needs a script; see scripts/README.md
  wtp_table.py
shortcuts/           # exported .shortcut files for team distribution
```

## Sharing with the team

- Scripts: clone this repo.
- Shortcuts: grab the exported `.shortcut` from `shortcuts/`, AirDrop or open
  it. First import of an outside shortcut requires System Settings → Privacy &
  Security → Shortcuts → **Allow Untrusted Shortcuts**.

## Contributing

Self-contained shortcuts go straight in `shortcuts/` with a row in the table.
Tools that need a script get one file in `scripts/` plus a section in
`scripts/README.md`. Don't commit customer CLI output — `.gitignore` already
blocks `*.log` and `captures/`.

These scripts are written with AI assistance. They're reviewed before commit,
but treat them as starting points, not gospel — suggestions, corrections and
contributions are welcome. Open a PR or ping Christian.
