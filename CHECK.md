# Check

- `main.py` is Python standard library only (`os`, `pathlib`).
- Output is one UTF-8 line in `entry.txt`, within the 1-200 character gate.
- Write order: `$MAKEFUN_OUTPUT_DIR/entry.txt`, then `/output/entry.txt`,
  then the script folder; each attempt is guarded by `except OSError`.
- Nothing is deleted; `/output` is never removed.
- Grader-style test: read-only copy in `/tmp`, run as `nobody` with
  `cwd=/` and `MAKEFUN_OUTPUT_DIR=/tmp/out-test-forcepush`, twice.
  Both runs must exit 0 and produce byte-identical `entry.txt`.
