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

### Import a shortcut (macOS)

1. Open Shortcuts.app.
2. Open the `.shortcut` file (double-click, or AirDrop it to yourself) and
   click **Add Shortcut**. First import of an outside shortcut requires
   System Settings → Privacy & Security → Shortcuts → **Allow Untrusted
   Shortcuts**.
3. The shortcut appears in the Shortcuts library. Run it, or pin it to the
   menu bar / assign a keyboard shortcut in the shortcut's settings.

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
