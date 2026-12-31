# network-shortcuts

Apple Shortcuts for the Liquid Networx network team. Shortcuts needing a
macOS script live in `scripts/`; self-contained shortcuts live in `shortcuts/`.

Scripts: stdlib-only Python 3 (`/usr/bin/python3`, Xcode Command Line Tools).
No dependencies. macOS only (clipboard/pbpaste paths).

## Tools

| Tool | Status | Function |
|------|--------|----------|
| [scripts/wtp_table.py](scripts/wtp_table.py) + WTP Status Table | Complete | AP status table from managed-FortiAP CLI output |
| Subnet Cheatsheet | Complete | CIDR/mask/wildcard cheat sheet |
| Password Generator | Complete | Fortinet-friendly password |
| File Hash | Complete | Hash a file |

## Repository layout

```
scripts/             # one file per tool with a script; see scripts/README.md
shortcuts/           # exported .shortcut files
```

## Install

- Scripts: clone this repo (see below).
- Shortcuts: see import steps below.

### Import a shortcut (macOS)

Per Apple's "Import shortcuts and Automator workflows on Mac"
(support.apple.com/guide/shortcuts-mac/apd02bffbaac/mac):

- Double-click the `.shortcut` file in the Finder, or
- Drag it into the main window of the Shortcuts app, or
- Drag it onto the Shortcuts app in the Dock.

First import of a shortcut from outside the Shortcuts gallery may require
System Settings → Privacy & Security → Shortcuts → **Allow Untrusted
Shortcuts**. Imported shortcuts appear in your Shortcuts library.

### Install a backing script to `~/bin`

Scripts that a shortcut calls by absolute path must exist at the path the
shortcut expects. Convention here is `~/bin/<script>.py`:

```bash
mkdir -p ~/bin
cp scripts/wtp_table.py ~/bin/wtp_table.py
chmod +x ~/bin/wtp_table.py
```

Check the shortcut's Run Shell Script action for the exact path it calls and
match it. If the shortcut embeds the script instead of calling a file, no
copy is needed — but the embedded copy is stale after any repo update.

`~/bin` is on the default PATH on most macOS setups; if `which wtp_table.py`
finds nothing, add `export PATH="$HOME/bin:$PATH"` to your shell profile.
Scripts here run via `/usr/bin/python3` explicitly, so PATH does not affect
them inside Shortcuts.

## Contributing

- Self-contained shortcuts: add the `.shortcut` to `shortcuts/`, add a row to
  the table.
- Script-backed tools: one file in `scripts/`, a section in
  `scripts/README.md`.
- Do not commit customer CLI output (`*.log` and `captures/` are gitignored).
- Scripts are AI-assisted. Verify behavior before relying on it. Suggestions
  and contributions welcome — open a PR or contact Christian.
