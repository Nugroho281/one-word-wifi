# Tests

Run with vanilla `python3` (pure stdlib, no network, deterministic).

```sh
python3 main.py /tmp/wifi-test/entry.txt
python3 main.py /tmp/wifi-test/entry2.txt
```

Results (2026-11-28, build run):

- Both runs exit 0.
- Run 1 and run 2 byte-identical (determinism check).
- File content byte-identical to `WORD` ("Introvert") — read-back
  verification inside `main.py` also passes on every run.
- Length: **9 characters / 9 bytes** — inside the 1–20 gate.
- No trailing newline; single word; not blank; valid UTF-8.
- `validate()` + `_validate_text()` enforce: non-blank, no line breaks,
  no spaces (single word), 1–20 characters, ≤20 bytes.
- Negative checks verified: `''`, `'   '`, `'two words'`, a 21-char word
  and `'a\nb'` are all rejected with `ValueError`; `'Introvert'` is
  accepted.

Results (2026-11-28, fix run — control-character rejection added to
`validate()`):

- Both runs exit 0, byte-identical, content exactly `Introvert`
  (9 chars / 9 bytes), no trailing newline — unchanged.
- New negative checks verified: a word containing `\x01`
  (`'a\x01b'`) and a word containing a tab (`'a\tb'`) are both rejected
  with `ValueError` (control / non-printable characters).
- Old negatives re-verified in the same run: `''`, `'   '`,
  `'two words'`, a 21-char word and `'a\nb'` all still rejected with
  `ValueError`; `'Introvert'` still accepted.
- Full suite (`/tmp/wifi-fix/test_validate.py`, vanilla `python3`,
  pure stdlib): **ALL TESTS PASSED**.
