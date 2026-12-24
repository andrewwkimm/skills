# Why the writing skill still reads as machine prose, and what to do about it

Research memo, 2026-12-24. Samples, prompts, the measurement script and raw results are in this directory.

## Conclusion

The machine feel comes from the model's post-training, not from any rule the skill has or lacks. A rulebook of bans cannot remove it, and the current rulebook makes the sentence-level symptoms worse: against a human baseline, drafts written under the skill have three to ten times the `, so` rate, twice the rate of loose two-clause sentences, two thirds of the sentence-length variance, a third of the parentheticals, and almost no sentences over 30 words. The bare model, with no skill at all, is closer to the human baseline on every one of those measures.

Passing Pangram with a frontier instruction-tuned model plus prompting is not a realistic target. I found no prompting method that does it in Pangram's published benchmarks, in the four papers read for this memo, or in one web search; prompting and humanizers do defeat weaker detectors (GPTZero fell to 46 percent and Binoculars to 7 percent on humanized text in Russell et al.), which is why the technique looks like it works until Pangram is the judge. Prose that a careful reader does not find painful is a realistic target, and the evidence points to three levers in order of effect: feed the model the author's specific knowledge and judgments, remove the rules that push toward uniform mid-length compound sentences, and keep a human share in the final text. The humanizer project is a narrower version of the same rulebook approach and should not replace this skill; two of its ideas are worth taking.

## Assumptions

- Pangram is the detector that matters, because it is the one named in the request and the one independent studies rank highest. GPTZero and the open-source detectors are easier to pass and are not the target.
- Claude Opus 5.5 and Sonnet 5.5 stand in for the models the skill will run on. The 5.6 releases were not tested.
- The ten human texts stand in for the target voice. Graham, Pike and Carmack were named in the request; the four work documents were added because the skill's registers are work documents and essays alone would set the wrong baseline.
- One generation per prompt per condition. Sampling variance is unmeasured; the large gaps are consistent across all six prompts, the small ones are not trusted.
- Regex features stand in for a parser. The participial-clause and nominalization counts are the least reliable rows and are reported only where the gap is large.

## What the evidence says

### The tells are produced by instruction tuning and survive prompting

Reinhart et al. (PNAS 2025) gave GPT-4o and four Llama 3 variants 500 words of a human text and asked them to continue in the same style, tone and diction. The instruction-tuned models used present participial clauses at 2 to 5 times the human rate (GPT-4o 5.3x), nominalizations at about 2x, `that`-clauses as subject at 2.6x and phrasal coordination at 1.9x. The Llama 3 base models, which had no instruction tuning, matched human rates. The paper's reading: instruction tuning trains "a particular informationally dense, noun-heavy style, and limits their ability to mimic other writing styles".

Rallapalli et al. (EMNLP Findings 2026) measured 11 models across 8 genres with the same Biber feature set and found "the dominant stylistic patterns in LLM-generated text appear robust to variations in prompt settings", including prompts that nudge toward human-like text and prompts that supply human text to continue. Chat variants cluster together regardless of decoding strategy.

Zhang et al. (2025, Verbalized Sampling) give the mechanism a name: typicality bias in preference data. Human raters favor familiar text, so alignment converges on the mode. A rulebook that specifies "the plain sentence" adds more typicality pressure on top of that, which is consistent with what the measurements below show.

### Detectors learn the distribution, not the tells

Pangram's technical report (Emi and Spero 2024) describes the training data: for each human document, a "mirror prompt" asks the model to write a document of matching topic, length and style, sometimes continuing from the human excerpt, and the obvious tells (`Sure, here is`, `delve`) are stripped *before* training "otherwise the classifier will simply learn to look only for these tells". Hard negative mining then adds the examples that fooled the previous round. The classifier is therefore trained precisely on the "LLM told to write like a specific human text, with the easy tells removed" distribution, which is the distribution a style skill produces.

Pangram's editing post (Masrour 2025) states that the highlighted "AI phrases" are post hoc and "not directly used by Pangram's prediction model, and changing or reducing the number of them will not reduce your AI prediction", and shows a draft still detected after "a majority of the words have been completely replaced". Their humanizer benchmark (Emi, Aug 2025) reports 90 to 100 percent detection on 20 humanizer tools and the observation that "the more readable/fluent the humanizer text is, the more likely it is to be detected". Pangram 3.0 and the EditLens paper (ICLR 2026) now estimate the *share* of AI editing, so human-written text that a model polished is flagged as assisted.

Russell, Karpinska and Iyyer (ACL 2025) ran the closest thing to this skill as a controlled experiment. They paid five expert annotators to list every clue they use, compiled the clues into a guidebook, and prompted o1-Pro to write while avoiding all of it. The expert majority vote still caught 100 percent of the humanized articles; confidence dropped but accuracy did not. Their clue taxonomy, by share of explanations: vocabulary 53 percent, sentence structure 36, grammar and punctuation 25, originality 24, quotes 22, clarity 20. On humanized text the vocabulary share fell and the structure and originality shares rose, which is the same shift the Dec 10 changelog records for this skill.

### The skill amplifies the sentence-level symptoms

Six eval prompts (the five in `eval-prompts/` plus a semi-formal email) were run through `opencode run` on Claude Opus 5.5 and Sonnet 5.5 in a clean workspace, once with no skill and once with the skill loaded. Bare drafts for P1, P2 and P6 were then passed through the humanizer skill. A human baseline of ten texts (Graham, Pike, Carmack, the Google SRE example postmortem, the GitLab and Cloudflare postmortems, Cox's `go env` proposal) was measured with the same regex-level script. Full table in `results.md`; the rows that matter:

| Per 100 sentences unless noted | Human essays | Human work docs | Bare Opus | Bare Sonnet | Skill Opus | Skill Sonnet | Humanizer | Dec 10 blind docs |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `, so` | 1.9 | 1.1 | 7.1 | 6.0 | 7.3 | 11.3 | 6.7 to 12.1 | 4.5 |
| `, and` joins | 9.6 | 5.9 | 9.3 | 5.5 | 17.2 | 17.7 | 20 | 14.3 |
| Loose two-clause sentences, % | 9.5 | 6.7 | 13.4 | 9.7 | 20.7 | 20.5 | 18 to 26 | 15.2 |
| `because` | 3.7 | 1.9 | 3.3 | 3.5 | 4.4 | 2.4 | 2.3 to 4.0 | 12.1 |
| Sentence length CV | 0.6 | 1.2 | 0.6 | 0.6 | 0.4 | 0.4 | 0.4 to 0.5 | 0.4 |
| Sentences of 30+ words, % | 8.9 | 10.2 | 2.2 | 1.5 | 3.9 | 4.2 | 0 to 1 | 11.3 |
| Sentences of 8 or fewer words, % | 19.7 | 25.0 | 20.2 | 26.9 | 14.8 | 14.2 | 18 to 19 | 8.9 |
| Parentheticals | 10.7 | 19.4 | 2.8 | 2.1 | 2.7 | 4.4 | 0 to 2.3 | 3.4 |
| Semicolons | 1.3 | 1.6 | 1.5 | 0 | 0 | 0 | 0 to 3.2 | 2.3 |
| Nominalizations per 100 words | 2.5 | 3.7 | 1.4 | 1.3 | 1.2 | 1.1 | 1.0 to 1.3 | 1.0 |
| Commas per 100 words | 4.9 | 3.9 | 5.0 | 4.7 | 4.5 | 5.3 | 5 | 4.2 |

What the table shows:

- The `, so` complaint is measured, and the skill causes most of it. Humans use `, so` in one or two sentences per hundred. Sonnet under the skill uses it in eleven, and in four of six Sonnet drafts the rate was 15 to 17. The skill's "Connect the reasoning" rule asks for a linking word in reasoning sentences and lists the words to use; `so` is the shortest of them.
- Comma count is not the problem. Humans and models put a comma in about one word in twenty. What differs is what the comma does: in the human texts it sits in lists, after openers and around parentheticals; in the skill's drafts it joins two clauses. The loose-sentence rate doubles under the skill, which is the construction the skill's own Flag targets.
- The skill removes short sentences without adding long ones. Humans write a sentence of 30 or more words about one time in ten; the skill's drafts about one in 25. The result is uniform mid-length sentences, which is the rhythm a reader hears as mechanical. Graham's sentence-length variance is low too (CV 0.5), but he still writes a 30-word sentence one time in twenty and an 8-word one one time in five.
- Humans use parentheses five to seven times as often as any model condition. Pike and Cox use one in every four or five sentences. The skill's "no nested parentheticals" rule is read as "no parentheticals".
- The nominalization tell that Reinhart found in GPT-4o is absent here: both Claude models already nominalize *less* than the human writers. The skill's nominalization rule is solving a problem this model does not have, and the de-nominalized sentences contribute to the flatness.
- The `because` rate of 12 in the Dec 10 blind docs, three to six times human, is the trace of the linked-reasoning change. The Dec 10 follow-up removed the checker advisory but kept the rule.
- The humanizer moved none of these numbers. On the Opus email it returned the draft unchanged, which its rules allow when it finds nothing to fix.

These are regex proxies measured on a small sample, so treat differences under about 30 percent as noise. The direction of every large difference agrees with the qualitative read of the drafts.

### Context changes the content, not the rhythm

The P1 proposal was also run with a block of working context appended: a short Slack thread, the author's notes on which number is rough, who in finance asked what, and what the manager asked last time. The Opus draft gained the sentences that read as a person's: "I counted the skipped runs by reading that log by hand, since no other system records them", "the only complaint raised in #platform is a slow UI", a section titled "If the workflow service turns out worse", and "my rough estimate". The sentence-level numbers got worse at the same time (`, so` 14 per 100, loose sentences 29 percent, zero parentheticals), because the context supplied more causal facts for the linking rule to join. The two problems are separable and need different fixes.

### The rulebook rejects the writers it names as models

Run on the human texts, `style_check.py` returns exit 1 for Pike's "Errors are values" (an exclamation point), Cox's `go env` proposal (seven em dashes in 645 words) and Graham's "Write Like You Talk" (an em dash), and flags Graham's median sentence length of 12 words as "chopped causation". Only the Tableau message passes clean.

This is the answer to whether the masters write LLM-y prose. They do not, and they also do not follow the rulebook. Strunk, Zinsser, Orwell and Bernoff describe a floor: cut what is dead. An instruction-tuned model already sits above that floor, because the raters who shaped it preferred clean, complete, balanced prose. Applying the floor to a model that already clears it removes the remaining irregularity. What the masters have and the drafts lack is above the floor: a specific claim only this author could make, a judgment stated as a judgment, emphasis that falls unevenly, an aside in parentheses, one sentence that runs long because the thought did, and a reason to write the piece at all.

The masters pass detectors partly because they wrote before 2021 and are in the human half of the training distribution by construction (Pangram verifies its human data as pre-2021), and partly because their texts carry the properties above. Both are true and neither can be borrowed by imitation; Pangram's mirror prompts already cover "continue this Paul Graham excerpt".

## Answers to the questions asked

**Was the earlier session's analysis right?** Mostly. Its revised position, that hedging and imperfection are weak evidence and that grounded, context-dependent content is the strong signal, matches Russell et al.'s expert taxonomy. Its "uniform rhythm" point was not the weakest one; sentence-length variance is the second most used expert clue and the measurement above shows the skill flattening it. The session was wrong to treat text 2's plain sentences as suspicious in themselves; Graham's median sentence is 12 words.

**Is the skill that bad?** Its structure, register and evidence rules are good and are the part worth keeping; the Dec 10 blind docs are competent documents. Its sentence rules are the problem. The reviewer's list (purpose clause on everything, formal contrast words, identical shapes, labelled sections, over-restating, spotless numbers) is accurate, and four of those six are shapes the skill asks for.

**Humanizer: use it, fork it, or ignore it?** Ignore it as a replacement. It is a 26-pattern negative list from Wikipedia's "Signs of AI writing", applied after drafting; its own README says detectors still flag most of its rewrites and that evading them is not a goal. It has no register knowledge, no evidence rules, and no structure rules, which is where this skill's value is. Two ideas are worth taking: it treats a voice sample as overriding every pattern, and it allows the editor to add a true specific fact the draft lacked. Its "return unchanged when nothing is wrong" rule is also right and this skill lacks it.

**Opus 5.5 vs Sonnet 5.5.** Under the skill Sonnet's `, so` rate is 11 against Opus's 7, Sonnet's bare sentences are shorter (mean 13 words, 27 percent under 9 words) and Sonnet dropped the email's greeting name and sign-off under the skill. Opus wrote longer documents, added an "Alternative considered" section unprompted, and kept more of the social frame. The gap between the models is smaller than the gap between skill and no skill. Use Opus for anything a person will read closely.

**Why has nobody solved this?** Three reasons, in increasing order of difficulty. First, nearly every public attempt is a negative list (humanizer, the Wikipedia page, Russell's guidebook, this skill), and the two serious detectors are trained with those lists already stripped. Second, the trait that reads human, specific knowledge only the author has, cannot be in a reusable prompt by definition; it has to arrive with each task. Third, the residual tells are in the distribution of structures across a document, which no sentence-level rule reaches, and the only known lever on that distribution is the model's post-training. The known ways out are a base model (Reinhart's Llama 3 base rows), human-written text with light machine help (which Pangram 3.0 now scores by share), or giving up on the detector target.

## Path forward

The goal should be stated as "a careful reader does not find it painful and it sounds like it came from someone who was there", measured by blind picks and the proxy meter, with detector scores recorded but not targeted. Each step below is a change to this skill, in the order to try them. Each should go through the blind comparison in `maintaining.md` before it stays.

1. **Subtract the rules that push toward the mode.** Drop "Connect the reasoning" and its list of linking words; keep "Join only related facts" and the stapled-facts Flag, which point the other way. Drop the nominalization rule. Change "no nested parentheticals" to allow one parenthetical aside per paragraph. Drop the "at most one bare sentence under nine words per paragraph" ceiling and replace the 25-to-40-word target with "when a thought runs long, let the sentence". Delete the `, so` route from the Commas rule. Expected effect: `, so` and loose sentences fall toward the bare-model numbers, variance rises. This is one afternoon and is measurable with `measure.py`.

2. **Add a proxy meter with human bands to the checker.** Turn `measure.py` into a `scripts/` tool and have the handover step compare the draft to the human band: `, so` above 3 per 100 sentences, loose sentences above 12 percent, sentence-length CV below 0.5, no sentence over 30 words in a document of 20 or more, zero parentheticals in 300 words. Report, do not fail; the skill already has too many fails. Replace the regex Flags that overlap.

3. **Make a context pack part of the contract.** Before drafting, the requester supplies what the skill cannot invent: the thread or ticket that prompted the document, which numbers are rough and why, who asked what, what the author thinks and would say out loud, and what the reader objected to last time. The P1 experiment shows this is where the human-sounding sentences come from. Add a "Before drafting" line that asks for it, and a rule that a judgment supplied by the author is written as the author's judgment (`I'd rather not promise April 28`), not laundered into a neutral fact.

4. **Let the author's voice override the rulebook.** Add a `references/voice.md` built from the author's own unassisted writing once a corpus exists, and a rule that a voice sample overrides any Flag. Collect the corpus from Slack messages, emails and comments, which are the registers where a person's habits show, not from documents already written with the skill. Until the corpus exists, the Tableau message is the only sample and it is not the author's.

5. **Keep a human share in the final text.** The evidence says the only reliable path to text that reads as a person's is a person writing some of it. Two workflows fit the skill: the author writes the first paragraph and the one sentence of judgment per section, and the model fills in the evidence and tables; or the model drafts, the author marks the sentences that are wrong or dead, and the model rewrites only those. Either keeps the author's sentences where readers look first.

6. **Exemplars as moves, not texts.** The concern that exemplars get copied is well founded; the model anchors on the format of what it is shown. `references/models.md` already quotes single moves rather than whole pieces, which is the right shape. Do not add a "good document" file. If a full exemplar is ever added, add three in different shapes for the same register so there is no single target.

Two experiments are worth running before committing further time: a context-pack prompt with the skill removed, to see whether the content gain survives without the rhythm cost; and a draft from a base model (Llama 3.1 405B base is served by several providers) continuing a few paragraphs of the author's own writing, to check whether Reinhart's result holds in these registers. Expect the base model to be worse at facts and structure and better at rhythm.

## What this cannot do

Nothing above will make a frontier instruction-tuned model's unedited output pass Pangram, and the literature contains no prompting method that does. Pangram's own position is that the only reliable way to a human verdict is to write the document yourself. If passing a detector ever becomes a hard requirement (a submission, a publication policy), the answer is the human share in step 5, scaled up, not a better skill.

The measurements are regex proxies on 26 generated documents and ten human texts, with no perplexity-based feature and no detector score. They are enough to rank the conditions and to show direction; they are not enough to set thresholds to one decimal place. The paragraph-length features were dropped because the fetched human texts lost their paragraph breaks.

## Sources

- Reinhart et al., "Do LLMs write like humans? Variation in grammatical and rhetorical styles", PNAS 122 (2025). https://arxiv.org/abs/2410.16107
- Rallapalli et al., "Interpretable Stylistic Variation in Human and LLM Writing Across Genres, Models, and Decoding Strategies", Findings of EMNLP 2026. https://aclanthology.org/2026.findings-emnlp.1375/
- El Attar et al., "A Systematic Analysis of Linguistic Features in AI-Generated English Text Detection Across Domains and Models", Findings of AACL 2026. https://arxiv.org/abs/2606.04177 (lexical richness is the only feature area that generalizes across 30 models and 10 domains; direction is model-dependent)
- Russell, Karpinska and Iyyer, "People who frequently use ChatGPT for writing tasks are accurate and robust detectors of AI-generated text", ACL 2025. https://arxiv.org/abs/2501.15654
- Emi and Spero, "Technical Report on the Pangram AI-Generated Text Classifier", 2024. https://arxiv.org/abs/2402.14873
- Emi, "How well does Pangram perform on humanizers? (Updated August 2025)". https://www.pangram.com/blog/humanizers-aug-25
- Masrour, "Can you avoid AI detection through editing?", Aug 2025. https://www.pangram.com/blog/can-you-avoid-ai-detection-through-editing
- Zhang et al., "Verbalized Sampling: How to Mitigate Mode Collapse and Unlock LLM Diversity", 2025. https://arxiv.org/abs/2510.01171
- blader/humanizer, commit 772ddef, 2026-12-20. https://github.com/blader/humanizer
- Human corpus URLs: paulgraham.com/talk.html, useful.html, words.html; go.dev/blog/errors-are-values; commandcenter.blogspot.com/2012/06/less-is-exponentially-more.html; github.com/ESWAT/john-carmack-plan-archive (1998); sre.google/sre-book/example-postmortem/; about.gitlab.com/blog/2017/02/10/postmortem-of-database-outage-of-january-31/; blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/; github.com/golang/proposal/blob/master/design/30411-env.md

All read on 2026-12-24.
