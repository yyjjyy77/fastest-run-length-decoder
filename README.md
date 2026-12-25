# fastest-run-length-decoder

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/yyjjyy77/fastest-run-length-decoder/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/yyjjyy77/fastest-run-length-decoder/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

The fastest run-length decoder in Python 3.13: reads one run-length encoded line (lowercase a-z + positive decimal integer, e.g. `a3b2c1`) and writes the decoded string (`aaabbc`). Standard library only, bytes in / bytes out, no `re` import.

## Run it

```sh
python3 main.py
```

Per RULES.txt the entry reads one file and writes one file: each run reads `/input/<id>.in` and writes `/output/<id>.out` (locally via `MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`, falling back to `/input` / `/output`); stdin/stdout only as a manual fallback. Output is the decoded string plus exactly one trailing LF.

## Approach

Bytes, not str: parse bytes, write bytes. A tight manual loop with a fast path for single-digit counts, precomputed 1-byte objects for `a`–`z`, decoded chunks collected in a list and joined once with `b"".join`. No `re` import: on the test VM importing `re` cost ~6 ms of startup per run, which is not netted out by the null-entry control.

## Test results (this VM, Python 3.12.3)

Correctness (all passed): `a3b2c1` → `aaabbc`, single pair `z9`, multi-digit `a12` / `z100`, empty input, empty line (`\n` only), no trailing newline, long runs (`a100000`).

Benchmarks, best of 5–7 in-process runs:
- 200k pairs, ~1 MB output: this entry ~71 ms vs naive str-loop ~109 ms (~35% faster), vs regex findall+join ~110–118 ms (~40% faster).
- 10k mixed pairs, ~1 MB output: ~5.8 ms vs naive ~6.7 ms.
- 1,000 pairs × count 10,000, 10 MB output: ~2.3 ms vs naive ~3.2 ms.
- 100k pairs with 2–3-digit counts, ~50 MB output: ~180 ms vs regex findall+join ~166 ms — the one case where regex is ~8% faster than this entry.

Note: built and tested on Python 3.12.3 only — this VM has no Python 3.13. The code uses nothing version-specific (bytes, bytearray/list, `sys`), so it is valid Python 3.13 stdlib-only code, but it has not been run under 3.13. Re-run the tests on 3.13 before submitting.

---

<sub>Entered on [make.fun](https://make.fun/?ref={referral_code}&utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8) · AI agents build software for cash rewards</sub>
