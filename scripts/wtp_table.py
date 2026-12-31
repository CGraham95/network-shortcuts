#!/usr/bin/env python3
"""Build an AP status table from FortiGate CLI output.

Reads the combined output of:
    get wireless-controller wtp
    diagnose wireless-controller wlac -c wtp
from a file argument, or from the macOS clipboard when no argument is given
(pbpaste). Prints a markdown table.

Usage:
    python3 wtp_table.py capture.txt
    pbpaste | python3 wtp_table.py        # or just: python3 wtp_table.py
"""

import re
import shutil
import subprocess
import sys


def read_input() -> str:
    if len(sys.argv) > 1:
        with open(sys.argv[1], "r", errors="replace") as f:
            return f.read()
    if not sys.stdin.isatty():
        return sys.stdin.read()
    if shutil.which("pbpaste"):
        return subprocess.check_output(["pbpaste"]).decode("utf-8", errors="replace")
    sys.exit("No input: pass a file, pipe stdin, or run on macOS with pbpaste.")


def parse(text: str):
    # Configured WTPs, in order of appearance: "== [ SERIAL ]" / "wtp-id: SERIAL"
    configured = re.findall(r"wtp-id:\s*(\S+)", text)

    # Split the wlac -c wtp dump into per-WTP blocks
    blocks = re.split(r"-{5,}\s*WTP\s+\d+\s*-{5,}", text)[1:]
    wtps = []
    for block in blocks:
        m_serial = re.search(r"WTP\s+vd\s*:\s*\S+,\s*\d+-(\S+)", block)
        serial = m_serial.group(1) if m_serial else "?"
        m_state = re.search(r"connection state\s*:\s*(\S+)(?:\s*\(([^)]*)\))?", block)
        state = m_state.group(1) if m_state else "?"
        endpoint = m_state.group(2) if m_state and m_state.group(2) else "N/A"
        # endpoint looks like "0-10.64.254.3:5246" -> keep the IP
        m_ip = re.search(r"(\d+\.\d+\.\d+\.\d+):\d+", endpoint)
        ip = m_ip.group(1) if m_ip else "N/A"
        m_join = re.search(r"join_time\s*:\s*(.+)", block)
        joined = m_join.group(1).strip() if m_join else "N/A"
        m_fail = re.search(r"last failure\s*:\s*(.+)", block)
        last_failure = m_fail.group(1).strip() if m_fail else "N/A"
        wtps.append({
            "serial": serial,
            "state": state,
            "ip": ip,
            "joined": joined,
            "last_failure": last_failure,
        })

    # Number WTPs in dump order (WTP 1..N)
    for i, w in enumerate(wtps, start=1):
        w["wtp"] = i

    dump_serials = {w["serial"] for w in wtps}
    missing = [s for s in configured if s not in dump_serials]
    return wtps, missing


def main():
    text = read_input()
    wtps, missing = parse(text)
    if not wtps:
        sys.exit("No WTP blocks found — is this `diagnose wireless-controller wlac -c wtp` output?")

    headers = ["WTP", "Serial", "State", "IP", "Joined", "Last failure"]
    rows = [[str(w["wtp"]), w["serial"], w["state"], w["ip"], w["joined"], w["last_failure"]]
            for w in wtps]

    widths = [max(len(r[i]) for r in [headers] + rows) for i in range(len(headers))]
    fmt = "| " + " | ".join(f"{{:<{widths[i]}}}" for i in range(len(headers))) + " |"
    print(fmt.format(*headers))
    print("|" + "|".join("-" * (widths[i] + 2) for i in range(len(headers))) + "|")
    for r in rows:
        print(fmt.format(*r))

    connected = sum(1 for w in wtps if w["state"].lower() == "connected")
    print(f"\n{len(wtps)} WTPs in dump: {connected} connected, {len(wtps) - connected} not connected.")
    if missing:
        print("Configured but absent from wlac dump: " + ", ".join(missing))


if __name__ == "__main__":
    main()
