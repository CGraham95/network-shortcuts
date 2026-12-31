# network-shortcuts

Apple Shortcuts for the Liquid Networx network team. Shortcuts needing a
macOS script live in `scripts/`; self-contained shortcuts live in `shortcuts/`.

Scripts: stdlib-only Python 3 (`/usr/bin/python3`, Xcode Command Line Tools).
No dependencies. macOS only (clipboard/pbpaste paths).

## Tools

| Tool | Status | Function |
|------|--------|----------|
| [scripts/wtp_table.py](scripts/wtp_table.py) + WTP Status Table | Working | AP status table from managed-FortiAP CLI output |
| Subnet Cheatsheet | `.shortcut` | CIDR/mask/wildcard cheat sheet |
| Password Generator | `.shortcut` | Fortinet-friendly admin password |
| File Hash | `.shortcut` | Hash a file |

## Repository layout

```
scripts/             # one file per tool with a script; see scripts/README.md
shortcuts/           # exported .shortcut files
```

## Install

- Scripts: clone this repo.
- Shortcuts: open or AirDrop the `.shortcut` from `shortcuts/`. First import
  of an outside shortcut requires System Settings → Privacy & Security →
  Shortcuts → **Allow Untrusted Shortcuts**.

## Contributing

- Self-contained shortcuts: add the `.shortcut` to `shortcuts/`, add a row to
  the table.
- Script-backed tools: one file in `scripts/`, a section in
  `scripts/README.md`.
- Do not commit customer CLI output (`*.log` and `captures/` are gitignored).
- Scripts are AI-assisted. Verify behavior before relying on it. Suggestions
  and contributions welcome — open a PR or contact Christian.
