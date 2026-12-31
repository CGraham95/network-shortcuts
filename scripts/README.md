# scripts/

Scripts backing the shortcuts in `../shortcuts/`. Stdlib-only Python 3
(`/usr/bin/python3`). macOS only (pbpaste/clipboard paths).

## wtp_table.py

AP status table from FortiGate managed-FortiAP CLI output.

### Input

Combined output of:

```cli
get wireless-controller wtp
diagnose wireless-controller wlac -c wtp
```

Extra text (prompts, banners, ARP output) is ignored. Lines containing the
literal `wtp-id:` outside the `get` output are parsed as configured APs and
reported as "configured but absent".

### Usage

```bash
python3 wtp_table.py capture.txt   # file argument
python3 wtp_table.py               # macOS clipboard (pbpaste)
pbpaste | python3 wtp_table.py     # explicit pipe
```

### Output

Markdown table: WTP, serial, state, CAPWAP IP, join time, last failure.
Summary line: connected/not-connected count. Configured APs absent from the
live dump are listed separately.

### Shortcut

"WTP Status Table": copies `diagnose wireless-controller wlac -c wtp` to the
clipboard, prompts for pasted CLI output, runs the script, shows the table.

Exported copy: `../shortcuts/WTP Status Table.shortcut`. If the exported
shortcut embeds the script instead of calling this file, this copy is the
reference version — re-export the shortcut after changes.

## Adding a script

One file per tool. Name it for its function. Stdlib only. Add a section above,
a row in `../README.md`, and commit code and docs together.
