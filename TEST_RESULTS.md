# Test results

Winning line:

Sorry, it was ready at 4:40, but I saw you typing, waited for new instructions, and all that arrived was "any update?"

- Characters: 118 (gate: 1-280, UTF-8, not whitespace-only)
- Words: 22
- Lines: 1

## Local test

Ran `python3 main.py /tmp/honest-excuse-test` and read back
`/tmp/honest-excuse-test/entry.txt`:

- File content is exactly the winning line plus one trailing newline
  (119 bytes total).
- Decodes as UTF-8, single line, no embedded newline, ends with exactly
  one newline.
- `main.py` asserts 1-280 characters, one line, and non-blank text before
  writing; with no argument it writes to `/output/entry.txt`.

Result: pass.

## Tournament summary

44 candidates drafted across different angles (specific procrastination,
meetings eating the day, final_v7 naming, fear of opening email, waiting on
feedback, small perfectionism, forgotten attachments, double calendars),
each scored on humor, honesty, and relatability in CANDIDATES.md. Top 12
went through a 66-pair pairwise tournament judged in the bounty criterion
order. The winning line won all 11 of its pairs. Runner-up was the
"end of day" vibe line at 9-2, ahead of the send-button line on their
head-to-head. Full matrix, standings, and upsets are in CANDIDATES.md.
