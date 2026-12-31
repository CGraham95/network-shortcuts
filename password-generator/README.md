# password-generator

**Status: planned**

Generates FortiOS-admin-friendly passwords.

## What "Fortinet-friendly" means here (draft — confirm before build)

FortiOS accepts most printable ASCII, but passwords end up in CLI pastes,
shell scripts, JSON/REST payloads and config files, so this generator would
restrict itself to a safe set:

- Include: `a-z A-Z 0-9` and a small set of unambiguous symbols
  (`- _ . ! @ # % * +`)
- Exclude: whitespace, quotes (`' "`), backtick, backslash, `$`, `&`, `;`,
  `|`, `<`, `>`, `(`, `)`, `{`, `}`, `[`, `]`, `?` — characters that are
  special in shells, FortiOS CLI, JSON or URLs and cause silent mangling when
  pasted
- Exclude visually ambiguous pairs (`l`/`1`/`I`, `O`/`0`) as an option
- Default length 20, configurable
- `secrets` module only (CSPRNG), never `random`

## Intended interface

```bash
python3 fgt_password.py            # one password
python3 fgt_password.py -n 5       # five passwords
python3 fgt_password.py -l 24      # custom length
python3 fgt_password.py --no-symbols
```

Copies the password to the clipboard by default when run without arguments
(pbpaste-friendly for the Shortcut), prints only with `--print`.

## Shortcut wrapper

"Forti Password" shortcut: run script → Copy to Clipboard + Quick Look.
Export the `.shortcut` to `../shortcuts/`.

## Notes

Keychain consideration: a Shortcut that copies passwords to the general
clipboard leaves them in clipboard history — worth a "clear clipboard after
60s" step or a note in the README.

**Open question for Christian:** confirm the allowed-symbol set and default
length before this gets built — FortiOS version and your team's password
policy may narrow it further.
