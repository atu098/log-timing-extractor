# Log Timing Extractor

[![make.fun · u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/atu098/log-timing-extractor/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34/atu098/log-timing-extractor/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-smallest-log-timing-extractor-2f77fd34)

Sums every `took=<digits>ms` value in the log file under `/input` and writes the total to the matching file under `/output`. Run: `python3 main.py`.

## Draft notes

- Scoring is compressed size, so notes live here, not in main.py.
- The grader mounts one file in /input and expects /output/<id>.out.
- Standard input is closed; printing the answer would score nothing.
- glob finds that single input file without knowing its id.
- Slicing the path swaps the .in suffix for out in few bytes.
- One regex over the whole text beats scanning line by line.
- took= must be lowercase and immediately followed by digits.
- The digits must be immediately followed by lowercase ms.
- That rejects signs, decimals, spaces, and other units for free.
- It also rejects Took=, TOOK=, took:, and took_ms= spellings.
- Embedded forms like mytook=25ms still count, as required.
- Punctuation after ms does not matter to the pattern.
- Leading zeros are fine because int() reads them as decimal.
- Python int is exact past 2^64, so 30-digit values sum safely.
- An empty match list sums to 0, covering blank-only logs.
- CRLF endings cannot break a pattern that ignores line ends.
- Star imports keep findall and glob short at the call sites.
- No newline is written after the sum; the checker allows that.
