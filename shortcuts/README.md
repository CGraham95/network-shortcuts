# shortcuts/

Exported `.shortcut` files for team distribution.

| Shortcut | Backing script | Purpose |
|----------|----------------|---------|
| WTP Status Table.shortcut | `../wtp-table/wtp_table.py` | Paste CLI output → Markdown AP table |
| Subnet Cheatsheet.shortcut | `../subnet-cheatsheet/` | CIDR/mask/wildcard cheat sheet |
| Password Generator.shortcut | `../password-generator/` | Fortinet-friendly admin password |
| File Hash.shortcut | — (not yet in repo) | Hash a file (details TBD) |

Import: open the `.shortcut` file (or AirDrop it). First import of an outside
shortcut requires System Settings → Privacy & Security → Shortcuts →
**Allow Untrusted Shortcuts**.

Export from Shortcuts.app: right-click the shortcut → Share → Save File.

Re-export and re-commit whenever a shortcut changes — exports embed the
script as it was at export time. Note the export date in commit messages.
