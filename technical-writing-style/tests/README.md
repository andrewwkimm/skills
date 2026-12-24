# Checker fixtures

Run from the skill root with these exact commands:

```sh
python3 scripts/style_check.py tests/bad_prose.md
python3 scripts/style_check.py tests/good_prose.md
python3 scripts/style_check.py --reference --accept-flags SKILL.md references/*.md
python3 scripts/style_check.py tests/dash_and_paragraph.md
python3 scripts/style_check.py tests/forbidden_dashes.md
python3 scripts/style_check.py tests/new_rules.md
python3 scripts/style_check.py tests/ban_in_heading.md
python3 scripts/style_check.py tests/ban_in_table.md
python3 scripts/style_check.py tests/quoted_prose.md
python3 scripts/style_check.py tests/flags_only.md
python3 scripts/style_check.py --accept-flags tests/flags_only.md
python3 scripts/style_check.py tests/weasel_offset.md
python3 scripts/style_check.py tests/list_fragments.md
python3 scripts/style_check.py tests/triad_flag.md
python3 scripts/style_check.py tests/loose_run.md
python3 scripts/style_check.py tests/exclamation.md
python3 scripts/style_check.py tests/month_may.md
python3 scripts/style_check.py tests/pronoun_subject.md
python3 scripts/style_check.py tests/machine_rhythm.md
python3 scripts/style_check.py tests/linked_reasoning.md
python3 scripts/style_check.py tests/commas.md
python3 scripts/style_check.py tests/short_joins.md
python3 scripts/style_check.py tests/rhythm_flat.md
python3 scripts/style_check.py tests/short_pair.md
python3 scripts/style_check.py tests/triad_run.md
python3 scripts/style_check.py --all tests/bad_prose.md
```

Expected exits are 1, 2, 0, 2, 1, 1, 1, 1, 0, 2, 0, 0, 2, 2, 2, 1, 0, 0, 2, 0, 2, 0, 2, 0, 2, and 1. The last run lists every Fail hit and every Flag, and its output contains no `more)` line.

Exit semantics: 1 means a hard ban fired, 2 means Flags remain without a recorded human disposition, 0 means neither. `--accept-flags` records that a human confirmed or dismissed each Flag; the flags_only pair proves it converts exit 2 to 0. The reference-set command carries `--accept-flags` because the guide and exemplars quote flaggable shapes as teaching material, a standing human disposition.

Per fixture: `dash_and_paragraph.md` proves an en dash passes, a seven-line paragraph warns, and its Flags now exit 2. `forbidden_dashes.md` proves the em dash and inline double hyphen still fail. `new_rules.md` proves the triadic fragment and the staged contrast (`not just X. It is Y`) fail, that a trailing `X, not Y` correction is a Flag rather than a Fail, and that the colon-density and repeated-phrase advisories fire. `ban_in_heading.md` proves a banned word in a heading fails. `ban_in_table.md` proves a banned word in a table cell fails. `quoted_prose.md` proves a quoted literal stays masked and appears in the coverage line instead of failing. `weasel_offset.md` proves a labeled gap exempts only its own sentence: its two hedges in other sentences exceed the budget of one and warn, where the old document-wide subtraction hid them. `list_fragments.md` proves a fragment such as "No changes." inside a numbered step is flagged, while bold step labels and unpunctuated source entries are skipped. `triad_flag.md` proves a verbless three-part list that does not open with One, No, Zero, or Every is flagged for review rather than failed. `loose_run.md` proves three loose sentences in a row (Strunk and White's Rule 18) raise a Flag. `exclamation.md` proves an exclamation point fails. `month_may.md` proves the month May does not count as the weasel word "may". `pronoun_subject.md` proves a long sentence that opens "I plan to" is not flagged for subject-verb distance, since the verb follows the pronoun. `machine_rhythm.md` proves a bare `Yes, and...` section opener, a trailing `, which we confirmed` clause, and a balanced three-clause sentence each raise a Flag. `linked_reasoning.md` proves that prose built from long sentences with dependent clauses passes: three subordinate clauses, an opening `When` clause, and a median near 24 words raise nothing. `commas.md` proves a subject repeated after `, and`, a long clause joined to a new subject by a bare `and`, and an opening `Of course` each raise a Flag. `short_joins.md` proves that short clauses joined without a comma and a short opening phrase without a comma raise nothing. `rhythm_flat.md` proves that twenty even-length sentences each joined by `, so` raise the four rhythm advisories (`, so` density, loose-sentence share, length variance, no 30-word sentence); its exit 2 comes from the existing loose-run Flag, since advisories never change the exit. `short_pair.md` proves that two short factual sentences in a row raise nothing: the former consecutive-short-sentences Flag is gone, and the deletion test now fires only on a fragment of three words or fewer or on a copular sentence that names nothing specific. `triad_run.md` proves that two consecutive sentences each carrying an inline three-item list raise a Flag and that a document landing on three in more than 5 of 100 sentences gets the triad advisory.

Fixture nouns follow `references/maintaining.md`: generic subjects, no real identifiers.

The checker is read-only; these fixtures do not claim protected-literal rewrite enforcement.
