# shortcuts/

Exported `.shortcut` files for team distribution.

| Shortcut | Dependencies | Purpose |
|----------|--------------|---------|
| WTP Status Table.shortcut | `../scripts/wtp_table.py` (unless embedded — see note) | Paste CLI output → Markdown AP table |
| Subnet Cheatsheet.shortcut | None (self-contained) | CIDR/mask/wildcard cheat sheet |
| Password Generator.shortcut | None (self-contained) | Fortinet-friendly admin password |
| File Hash.shortcut | None (self-contained) | Hash a file |

Note: if the WTP Status Table shortcut embeds its script rather than calling
`../scripts/wtp_table.py`, it's standalone too — check its Run Shell Script
action. Either way, re-export and re-commit after changes to the script.

Import: open the `.shortcut` file (or AirDrop it). First import of an outside
shortcut requires System Settings → Privacy & Security → Shortcuts →
**Allow Untrusted Shortcuts**.

Export from Shortcuts.app: right-click the shortcut → Share → Save File.

Re-export and re-commit whenever a shortcut changes — exports embed the
script as it was at export time. Note the export date in commit messages.
