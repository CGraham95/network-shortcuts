# shortcuts/

Exported `.shortcut` files for team distribution.

| Shortcut | Dependencies | Purpose |
|----------|--------------|---------|
| WTP Status Table.shortcut | `../wtp-table/wtp_table.py` | Paste CLI output → Markdown AP table |
| Subnet Cheatsheet.shortcut | None (self-contained) | CIDR/mask/wildcard cheat sheet |
| Password Generator.shortcut | None (self-contained) | Fortinet-friendly admin password |
| File Hash.shortcut | None (self-contained) | Hash a file |

Note: WTP Status Table embeds its behavior at export time — if the embedded
variant is used it's standalone too; if it calls `wtp-table/wtp_table.py`,
teammates need a repo clone and the script on the expected path. Check the
shortcut's Run Shell Script action to see which.

Import: open the `.shortcut` file (or AirDrop it). First import of an outside
shortcut requires System Settings → Privacy & Security → Shortcuts →
**Allow Untrusted Shortcuts**.

Export from Shortcuts.app: right-click the shortcut → Share → Save File.

Re-export and re-commit whenever a shortcut changes — exports embed the
script as it was at export time. Note the export date in commit messages.
