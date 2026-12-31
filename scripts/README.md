# scripts/

Standalone macOS scripts that back the shortcuts in `../shortcuts/` — and any
future shortcut that needs one. Stdlib-only Python 3 (`/usr/bin/python3`),
macOS-oriented (pbpaste/clipboard paths).

## wtp_table.py

AP status table from FortiGate managed-FortiAP CLI output, for pasting into
tickets and chat.

### What it reads

Paste the output of these two commands into one text block:

```cli
get wireless-controller wtp
diagnose wireless-controller wlac -c wtp
```

Extra text around the capture (prompts, banners, ARP output) is ignored.
Avoid pasting extra lines that contain the literal `wtp-id:` — they get
picked up as phantom configured APs in the "configured but absent" note.

### Usage

```bash
python3 wtp_table.py capture.txt   # from a file
python3 wtp_table.py               # from the macOS clipboard (pbpaste)
pbpaste | python3 wtp_table.py     # same, explicit pipe
```

### Output

Markdown table: WTP, serial, state, CAPWAP IP, join time, last failure —
plus a connected/not-connected summary and a note on configured APs missing
from the live dump.

### Shortcut

"WTP Status Table" shortcut wraps this script:

1. Copies `diagnose wireless-controller wlac -c wtp` to the clipboard.
2. Asks you to paste the CLI output.
3. Runs the script and shows the table.

The exported `.shortcut` lives in `../shortcuts/WTP Status Table.shortcut`.
Note: if the exported shortcut embeds the script rather than calling this
file, this copy is documentation-of-record — keep them in sync by re-exporting
the shortcut after changes.

## Adding a new script

One file per tool, named for what it does (`subnet_cheatsheet.py`, not
`helper.py`). Stdlib only; no installs. Document it here with a section like
the one above, add a row to the tool table in `../README.md`, and commit the
script and the doc change together.
