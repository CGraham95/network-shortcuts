# subnet-cheatsheet

**Status: planned**

Printable CIDR / subnet-mask / wildcard-mask cheat sheet.

## Intended behavior

- No arguments: print the classic table — CIDR prefix 1–32 with dotted mask,
  wildcard mask, and host count (usable hosts / total addresses).
- One argument (e.g. `10.64.254.0/24`): print mask, wildcard, network,
  broadcast, first/last usable, and usable host count for that subnet.
- `--clipboard` / pbpaste mode for the Apple Shortcut wrapper: copy output
  as Markdown for pasting into tickets.

## Shortcut wrapper

"Subnet Cheatsheet" shortcut: Ask for Input (CIDR, optional) → run script →
Show Result / Quick Look. Export the `.shortcut` to `../shortcuts/`.

## Notes

stdlib `ipaddress` does all the heavy lifting; no third-party packages.
Wildcard mask = bitwise inverse of the netmask (what FortiOS route-maps,
ACLs and OSPF network statements use).
