# network-shortcuts

Small utilities for the Liquid Networx NOC / network team.

## wtp_table.py

Builds a Markdown AP status table from FortiGate managed-FortiAP CLI output,
for pasting into tickets and chat.

### What it reads

Paste the output of these two commands into one text block:

```cli
get wireless-controller wtp
diagnose wireless-controller wlac -c wtp
```

Extra text around the capture (prompts, banners, ARP output) is ignored.
Avoid pasting extra lines that contain the literal string `wtp-id:` — they get
picked up as phantom configured APs in the "configured but absent" note.

### Usage

```bash
python3 wtp_table.py capture.txt   # from a file
python3 wtp_table.py               # from the macOS clipboard (pbpaste)
pbpaste | python3 wtp_table.py     # same, explicit pipe
```

Requires `/usr/bin/python3` (Xcode Command Line Tools) or any Python 3.8+.
Standard library only — nothing to install.

### Output

Markdown table with WTP number, serial, state, CAPWAP IP, join time and last
failure, plus a connected/not-connected summary and a note listing any
configured APs that are absent from the live dump.

## Apple Shortcut

A companion Shortcut ("AP Status Table") wraps this script for one-click use:

1. Copies `diagnose wireless-controller wlac -c wtp` to the clipboard.
2. Asks you to paste the CLI output.
3. Runs the script and Quick Looks the table.

Shortcut install notes for teammates:

- macOS only (`pbpaste`); iOS is not supported.
- First import of a shortcut from outside the gallery requires
  System Settings → Privacy & Security → Shortcuts → **Allow Untrusted Shortcuts**.
- Point the Run Shell Script step at your local copy of `wtp_table.py`, or use
  the self-contained embedded variant (see below).
