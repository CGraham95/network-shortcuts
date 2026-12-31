# wtp-table

AP status table from FortiGate managed-FortiAP CLI output, for pasting into
tickets and chat.

## What it reads

Paste the output of these two commands into one text block:

```cli
get wireless-controller wtp
diagnose wireless-controller wlac -c wtp
```

Extra text around the capture (prompts, banners, ARP output) is ignored.
Avoid pasting extra lines that contain the literal `wtp-id:` — they get
picked up as phantom configured APs in the "configured but absent" note.

## Usage

```bash
python3 wtp_table.py capture.txt   # from a file
python3 wtp_table.py               # from the macOS clipboard (pbpaste)
pbpaste | python3 wtp_table.py     # same, explicit pipe
```

## Output

Markdown table: WTP, serial, state, CAPWAP IP, join time, last failure —
plus a connected/not-connected summary and a note on configured APs missing
from the live dump.

## Shortcut

"AP Status Table" shortcut wraps this script:

1. Copies `diagnose wireless-controller wlac -c wtp` to the clipboard.
2. Asks you to paste the CLI output.
3. Runs the script and shows the table.

Export the `.shortcut` to `../shortcuts/` when distributing to the team.
