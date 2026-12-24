# Retrospective: the research skill against an unaided run, 2026-12-24

One research task was run without the skill, then audited step by step against `research/SKILL.md` to see where each rule would have changed the work. The task: find the root cause of machine-sounding prose from the writing skill, assess a competing project, and propose a path. Deliverable and artifacts are in `../technical-writing-style/voice-2026-12-24/`.

## Where the skill would have helped

| Rule | What happened without it | What the rule would have changed |
| --- | --- | --- |
| Every absence claim names its scope and stopping rule | The draft said "no published method reaches it" with no record of what was searched | Caught on the retrospective pass and rewritten as "I found none in <three named sources> or one web search" |
| One search to confirm, one to disconfirm, per claim | Reading was confirmatory. The fact that prompting and humanizers *do* defeat weaker detectors (GPTZero 46%, Binoculars 7% in Russell et al.) surfaced late and by accident | A disconfirm search would have put that nuance in the conclusion from the start, where it changes how the reader interprets casual detector tests |
| Source tiers; a vendor blog is tier 3 | Half the detector evidence came from the detector vendor's own blog | The rule forces an independent source for each vendor claim. One existed (Russell et al.), but it was found by reading order rather than by rule |
| Assumptions section | Missing from the first draft | Added on the retrospective: which detector counts, which models stand in, what the human corpus stands for, sampling variance unmeasured |
| Ledger row per claim with completeness | No ledger. "Base models write like humans" rests on one paper and would be Partial | The deliverable would have carried the Partial mark instead of stating it flat |
| Reread the author's preferred conclusion | The requester's priors (own approach salvageable, competitor not worth using, context will help) were partly tested and partly agreed with | The rule would have required noting that the competitor verdict rests on proxy metrics and one unchanged output, not a blind read by the requester |

## Where the skill would have cost

- The ledger overhead for about fifteen claims, and the full search floors for the absence claims, would have added roughly an hour to a half-day task.
- "Never pause mid-run to ask" conflicts with a requester who wants questions mid-run. The requester's instruction should win, and the skill should say so.
- The measurement rule (run it rather than quote it) was followed anyway, and was the most valuable part of the task. The skill gets no credit for something the task would have done regardless, but the rule is right.

## Verdict

The skill earns its cost when the deliverable will be acted on by a reader who cannot recheck the sources. For an exploratory question with the requester in the loop, the full procedure is heavier than the gain. The parts that paid for themselves in this run, in order: the absence-claim wording rule, the disconfirm search, the Assumptions section, the vendor-claim tier check.

## Changes to consider when revamping

1. A light mode: ledger rows only for absence claims, vendor claims, and any claim the conclusion rests on; always the Assumptions section; skip the rest.
2. Let the requester override the no-questions rule in the task, and record that they did.
3. Add "run `style_check.py` on the deliverable and read the Rhythm line" to step 8 once the writing skill's checker change lands, since the memo written in this run failed the writing checker on five legitimate `X, not Y` corrections, which is a defect in the writing checker rather than the memo and is recorded in that skill's history.
4. The source-class table has no row for "claims about a model's or tool's behavior that can be measured locally". Add one that points to step 5 (measure) and names the artifacts to keep: the script, the raw outputs, the exact model and date.
