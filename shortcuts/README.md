# shortcuts/

Exported `.shortcut` files for team distribution.

| Shortcut | Dependencies | Function |
|----------|--------------|----------|
| WTP Status Table.shortcut | `../scripts/wtp_table.py` or embedded (see note) | CLI output → Markdown AP table |
| Subnet Cheatsheet.shortcut | None | CIDR/mask/wildcard cheat sheet |
| Password Generator.shortcut | None | Fortinet-friendly admin password |
| File Hash.shortcut | None | Hash a file |

WTP Status Table: if the shortcut's Run Shell Script action embeds the
script, it is standalone. Re-export and re-commit after script changes.

## Import

Open the `.shortcut` file, or AirDrop it. First import of an outside shortcut
requires System Settings → Privacy & Security → Shortcuts → **Allow Untrusted
Shortcuts**.

## Export

Shortcuts.app → right-click shortcut → Share → Save File. Commit the export
with the export date in the message.
