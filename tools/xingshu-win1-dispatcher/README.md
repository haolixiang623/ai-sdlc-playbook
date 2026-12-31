# Local dispatcher

`local_dispatcher.py` is a zero-dependency Python 3 helper for two mutually
exclusive local child slices: `child-a` and `child-b`.

## Safety contract

- The lease is acquired with an atomic create-only operation (`O_EXCL`), so a
  second slice cannot acquire the same lease concurrently.
- The lease file defaults to `.xingshu-win1-dispatcher.lease.json`; use
  `--lease-file` to place it elsewhere. Keep it local and private.
- Stored credentials are never accepted or written. Output replaces any token
  with `<redacted>`.
- This script does not invoke commands, make network calls, or modify files
  outside the requested lease path.
- A lease can only be released by the same process, host, and slice that owns
  it. If a process dies, inspect the lease before removing it manually.

## Usage

```sh
python tools/xingshu-win1-dispatcher/local_dispatcher.py child-a
python tools/xingshu-win1-dispatcher/local_dispatcher.py child-b --dry-run
python tools/xingshu-win1-dispatcher/local_dispatcher.py child-a --release
python tools/xingshu-win1-dispatcher/local_dispatcher.py --help
```

`--dry-run` validates the slice and prints the intended action without creating
or deleting a lease. A successful acquisition prints a redacted JSON record;
never paste a real credential into arguments or output.

## Gates

```sh
python -m py_compile tools/xingshu-win1-dispatcher/local_dispatcher.py
python tools/xingshu-win1-dispatcher/local_dispatcher.py --help
python tools/xingshu-win1-dispatcher/local_dispatcher.py child-a --dry-run
```
