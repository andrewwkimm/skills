---
name: technical writing style
description: "Writes and edits technical prose for docs, blog posts, design docs, postmortems, tickets, and chat messages in a plain, sourced, non-machine register. Use when drafting or revising any prose deliverable, or when asked for Bernoff style, no-BS style, plain language, or a style pass. Covers evidence rules, diction, sentence construction, structure, hard bans, and per-audience register profiles."
---

# Technical Writing Style

Plain, specific, sourced prose for work documents, built on Bernoff's *Writing Without Bullshit*, then Zinsser and Strunk and White (`references/source_rules.md`).

## Precedence

When rules conflict, the higher one wins, and you say which rule you broke and why.

1. Factual accuracy, including sourcing.
2. Completeness of what the reader needs to act.
3. Clarity for the declared audience.
4. Hard bans, then Flags, which a human confirms.
5. The checker's numeric ranges, which you may break with a stated reason.

## Before drafting

Settle the register (a row in Register profiles), the audience and what they know, the exposure, and the action the reader should take. For a proposal, RCA, or audit, read its section of `references/models.md`.

Ask the requester for what no rule can supply: the thread or ticket that prompted the document, which numbers are rough and why, who asked what, what the requester would say out loud, and what the reader pushed back on last time. A judgment they supply stays written as theirs (`I'd rather not promise the 28th`), and a detail they volunteered (`I pulled the counts out of the log by hand`) is the kind of sentence a reader believes. Never leave a bracketed placeholder such as `[Name]`; ask, or write around it.

Keep these choices and any process notes out of the deliverable; what you checked or could not verify goes in the reply to the requester. Open with the subject, the conclusion, and the next action, with no metadata header. Methodology that lets the reader trust the data stays.

A conversational reply takes a fast path: Evidence, the hard bans, and the Chat reply row, with no handover checklist unless the text will be posted or pasted elsewhere. When asked to edit text that already works, return it unchanged and say so.

## Evidence

Every number, date, version, error string, and named behavior traces to a source: a linked document, a commit, a log line, a test run, or the author's own knowledge. Anything else comes out. Link the source where the claim appears, or point to the query that reproduces it.

- Quote error messages, log lines, and code verbatim.
- Never invent detail around a real fact: a test that exists licenses no claim about its runtime.
- Prefer an honest vague sentence to a specific invented one.
- Never infer intent, cause, frequency, or generality from evidence that does not establish it.

## Uncertainty

Not knowing something splits four ways. If the fact exists and you have not looked, look it up. If you hold a judgment you cannot prove, state it flat and own it, without `I think`; if it cannot survive flat, shrink the claim by narrowing the subject (`#412 renamed the field` for `the team decided`), the timeframe (`as of the April release`), or the source (`I found no runbook in the wiki`). If nobody measured it, write the gap as its own sentence and say what would close it: "We have not measured p99 latency under retry storms. A load test against staging would settle it." If you think you are probably wrong, delete the sentence.

When the count is not the point, name the subject: "five of seven recruiter candidates failed the screen" beats "most candidates fail." Accurate intensifiers and comparisons stay. The budget is one weasel word per document, and a named gap does not count.

## Voice and diction

Proposals use "we" or a neutral voice, and analysis keeps "I" for who measured what. State a recommendation as what should happen or what you will do, such as "I plan to raise the limit on Thursday," and avoid "I recommend."

`references/voice.md` holds sentences the owner wrote. Read it before drafting anything a person will read closely and learn its habits: the long sentence when the thought runs long, the concession at the end rather than the front, the inline example introduced with `like`, the judgment owned in first person. Where that file and a sentence rule disagree on shape, the file wins.

Prefer the short common word, unstack nouns (`schema-handling code` becomes "the code that reads the file layout"), and leave a noun that names a thing alone; `configuration` and `migration` are the domain's words. Define at first use any compound the source does not use, such as `reference topology`, and do not borrow technical-sounding words from other fields, such as `runway` for a minimum. A plain idiom is fine when it carries a judgment the facts support, such as "a textbook N+1 query." Replace fat words with lean ones (`utilize` → use, `prior to` → before, `is able to` → can); the checker holds the list.

## Sentences

**Combine what belongs together.** Two facts that share a subject, a cause, or one event go in one sentence by default. "The VM costs $310 a month. The service bills per run." becomes "The VM costs $310 a month, where the service bills per run and would come to $150 to $190 at last month's count." Two short sentences in a row about the same thing are a merge waiting to happen, and a relative clause, a participle, or a colon usually does it. A thought that runs to 40 words gets a 40-word sentence, with a parenthetical aside if that is where the qualification belongs, and the next thought may take four. Split when the facts are unrelated, when a sentence passes three subordinate clauses, or when the reader would lose the subject. Never join two full sentences with only a comma, and when unrelated facts must share a sentence give each its own actor ("About 300 drivers saw a stale route and dispatch got 40 reports", never "drivers saw…, and drivers filed…").

**Mark a consequence a different way each time.** One thing leading to another can be said with `, so`; `which means`; `which left`; `leaving`; `and as a result`; a colon; `because` turned around; a new sentence that starts from the result; or nothing, when the order makes it plain. Use the whole range across a document and no form twice in one paragraph. `, so` appears in one or two sentences per hundred in published technical prose, and a draft that leans on it reads as machine output however correct each use is.

**Time markers.** Describe how things work now once, where the problem is stated, in the present tense; the tense carries "now". When a contrast with the future needs a marker, `today` is one of many (`as things stand`, `right now`, `until the move`, `at the moment`, `currently`), and a document uses any one of them once.

**The deletion test.** Every sentence carries a fact, a decision, a material uncertainty, or a reader action that disappears if you delete it. If deleting it costs only emphasis or framing, merge it into a neighbor or cut it. Verdicts fail it at any length: the announcement that labels a paragraph before delivering it ("The failure is not theoretical."), the maxim that restates the reasoning as a principle ("Running both is normal."), and the appended score (", so the fixed window is the right trade"). State the cost and who absorbs it instead.

**Vary the sentences.** A paragraph of sentences all 14 to 20 words long reads as machine output even when each sentence is fine. Published technical writers put a sentence of 30 or more words in about one of ten and a sentence under nine words in about one of five, and a quarter of their sentences hold a parenthesis, a semicolon, or a colon. A run of two-clause sentences each joined by `, so`, `, which`, `, and`, or `, while` is the singsong Strunk and White warn against; break it with a plain short sentence, a long one with a subordinate clause, or a semicolon.

**Commas.** Leave out the comma before `and` or `but` when both clauses are short and describe one event: "the upload fails but the file is kept." Keep it when either clause runs past about eight words, or the reader takes the second subject as part of the first clause. A comma after a short opening phrase is optional unless two numbers would run together ("On May 6, 41% failed").

**Readable in one pass.** Keep to three subordinate clauses at most, with no relative clause nested in another, one parenthetical aside per sentence and none inside another, and no more than ten words between subject and verb.

**Fragments.** The deletion test and fragment bans apply in list items, table cells, and steps, where each item is a sentence; a cell holding a bare value is fine.

## Structure

- **Answer first.** The claim goes in the first sentence, and under a question heading that sentence names its subject rather than opening on a bare `Yes` or `No`. Order the document by what the reader needs to act: the answer and the next step, then the reasoning, then background and sources. Each argument appears in one section only.
- **Paragraphs.** One step of the argument per paragraph, usually two to five sentences and six lines or fewer, since a run of one-sentence paragraphs reads as slides. The first sentence states a fact, and the emphatic words go at the end of the sentence.
- **Time zones.** Name the zone on every clock time, following the requester's choice.
- **Tables and lists.** Use a table when three or more items share two or more attributes, including every chronology. Use a numbered list for a sequence, a plain list when each item is one sentence, and prose for one or two items. Avoid tables in chat.
- **Plain paragraphs by default.** Prefer ordinary paragraphs to ones that open with a bold sentence; a bold label on a list item is fine.
- **Next step.** Name what happens next and by when, without deferential asks.
- **Endings.** Stop at the last substantive point, with no closing summary, moral, or exhortation unless the author asks.

## Judgment

- **Decision status.** Keep a recommendation, an open question, and a confirmed decision distinct. An option under review stays an option even when a reviewer favors it.
- **Opinions.** State them once, without apology.
- **Caveats.** Spend about one per section, at the point where an informed reader would otherwise stop trusting you. Front-loaded caveats read as hedging.
- **Scope.** Answer the question asked, and add context only when it changes the answer or prevents a mistake.
- **Referents.** Repeat the noun when a pronoun could attach to more than one thing nearby.
- **People.** Critique incentives, decisions, mechanisms, and outcomes, never motive, competence, or character. The wider the exposure, the harder a person or team should be to identify.

## Hard bans

**Fail** blocks once the checker or a reviewer confirms it, **Flag** is a checker candidate a human confirms, and **Manual** needs review by eye. Any confirmed violation is zero tolerance.

The later rows are the stock shapes a writer reaches for once the obvious tells are banned.

| Pattern | Status | Action |
| --- | --- | --- |
| Em dash, and inline `--` used as a dash. En dash is allowed | Fail | A comma, a colon, or two sentences |
| Negated parallel: `it is not X, it is Y` or `X, not Y` | Fail | State the claim once, positively |
| `To be clear`, `It is worth noting that`, `It is important to note` | Fail | Delete and state the thing |
| Dead metaphors: `load-bearing`, `smoking gun`, `moving the needle`, `north star`, `low-hanging fruit` | Fail | Describe the mechanism plainly |
| Vague praise: `robust`, `seamless`, `powerful`, `elegant`, `blazing fast` | Fail | A measurement, or nothing |
| Hype intensifiers: `truly`, `genuinely`, `incredibly`, `extremely`, `vastly` | Fail | Delete, or give the number |
| `simply` or `just` used to minimize difficulty | Fail | Delete |
| Rhetorical question in a work document | Fail | Assert the answer |
| One-word emphasis or verbless aside, including in list items, cells, and steps: `Simple.` `No changes.` `Zero downtime.` | Fail | Fold into the adjacent sentence with a verb |
| Triadic emphasis fragment: `One lockfile, one resolver, no drift.` (Fail), or any verbless three-part list standing as a sentence (Flag) | Fail / Flag | Fold into the causal sentence it decorates |
| Closing exhortation: `Go build something` | Fail | Delete |
| Exclamation points, emojis, cheery closings | Fail | Delete and state it plainly |
| Passive voice with no agent | Fail | Name the actor. Test by appending "by zombies" |
| Verdict words such as `the right trade`, announcements, and maxims (see the deletion test) | Flag | Cut, or state the cost and who absorbs it |
| Finality verb on unmerged work: `#412 establishes`, `the draft spec settles` | Flag | Reserve `establishes`, `settles`, and `chose` for merged or shipped work |
| Compliance narration: `satisfying the requirement` | Flag | Delete |
| Figurative coinage or verb: `closing the loop`, `learned the hard way`, `shrinks to`, `unlocks` | Manual | Use the domain's own words and the literal verb |
| Absence claim without a search scope: `no runbook exists` | Manual | Say where you looked |
| Set-piece framing: a split or figure set up once and reused to label the parts (`half done… the first half… the other half`) | Manual | Name each part by what it is |
| Balanced three-clause sentence (`Keys set the scope, tags set the owner, and the TTL sets the lifetime.`) or a rule-of-three list whose third item is filler | Flag | Keep the clauses that carry facts, or use a list or table |
| Setup before the payload: a bare `Yes.` or `No.` opening a section, or a short clause and a colon ahead of the real claim | Flag | Answer in a sentence that names the subject |
| Verification as a trailing clause: `, which I confirmed locally` | Flag | State what you ran and saw in its own sentence, or leave it for the reply |
| Bad joins: unrelated facts stapled with `, and` or a subject repeated after it (`users saw…, and users opened…`); long clauses with different subjects and no comma; a comma splice | Flag | See Combine what belongs together |
| Filler connector: `Of course`, `Obviously`, `Needless to say`, `Moreover`, `To make matters worse` | Flag | Delete |
| Promise that a failure cannot recur | Manual | Say what the fix prevents |

## Register profiles

Follow the row for the declared register.

| Register | Rules |
| --- | --- |
| Spikes and technical proposals | Lead with the problem and the recommendation in one or two sentences. Then give each change with the problem it fixes and why, then the plan, then the reasoning and sources. Reject each alternative on its specific cost after granting what it gets right. Describe decisions and limits in prose and leave configuration and code to the implementation ticket. Plan steps name who does what by when. Use "we" or a neutral voice |
| Design proposals | Own every decision: the choice, the reason, and the evidence. For an open fork, give one default, one fallback, and the gate that switches them. List open questions, each with the gap and who closes it, without deference language such as `that is my lean` |
| Postmortems and RCAs | Give impact as numbers and say what was not affected. Separate the trigger from the latent cause, say why the cause stayed hidden, and treat slow detection or recovery as its own cause. Name the actor in every sentence, including the chronology (`I merged the change`). The author owns their own defects inside the sentence that states the cause (`I disabled the renewal job on April 2 and did not turn it back on`), never as a standalone confession line. Fix the guard rather than the person, and describe others by role without judging motive |
| Audits and investigations | Open with the finding, or one sentence of the symptom when the finding needs it. Give the method, then the result in a short sentence, then the findings ranked by impact with their evidence, then what you plan to do. Give rates with their denominators and say what the method cannot show. Use "I" for who measured what |
| Jira tickets | A title that states the problem, then a few sentences a new teammate can pick up: context with a link, the problem and its evidence, where it lives in the code, and the suggested approach. Neutral voice, with first person for work the writer did. Acceptance criteria are short, checkable outcomes, only as many as the change needs |
| Slack proposals | No `Heads up`. State the option, the tradeoff, and what you plan to do absent objection; when you need an answer, ask one concrete question. Write two or three short paragraphs, and link a document for anything longer |
| Email | Greet the reader (by name when the requester gives one, otherwise `Hi,`) and sign off; the frame is part of the message. Say what you want in the first two sentences, give the reason in a paragraph, and keep the one sentence that says what you would rather do and why. Ask the question you need answered, once |
| Chat reply | Lead with the answer in plain words and give enough for the reader to model the situation, skipping what they know. Preserve decision status |
| Engineering blog | Claim in sentence one, few caveats, casual but not chatty, opinions allowed, concrete examples over abstraction |
| Organizational posts | First person. Name incentives plainly, skip moralizing, and spend the caveat budget where the reader would push back |
| Sensitive internal critique | Describe the observable pattern, its effect on the work, and the question it raises for the system. Name no individual and make no claim about motive |
| Reference docs | Second person, present tense, active voice, no figurative language or personality |
| How-to and tutorials | Second person imperative, one action per step, and the result of each step |
| Docstrings | Google convention, non-imperative phrasing, one line where one line suffices |

## Before handing over

1. **Sourcing.** Check every specific against the inputs, and delete or label any you cannot trace.
2. **Sentences.** Run the deletion test on every sentence and confirm zero hard-ban hits.
3. **Register.** The draft follows its row and asks for the declared action.
4. **Cut.** Cut repetition, filler, and verdicts. Do not cut for length alone; a trimmed draft drifts toward even mid-length sentences.
5. **Checker.** Run `scripts/style_check.py <file>` after every edit. Exit 1 is a ban and exit 2 is unreviewed Flags; only a human decision justifies `--accept-flags`. Pass `--all` to list every Flag and `--reference` for a rulebook. A warning on the `Rhythm` line means the draft has the machine rhythm even with every Flag clear; the fix is to rewrite two or three sentences by ear, by merging or lengthening, and never another rule.
6. **Links and publishing.** Open every cited link and confirm it supports its claim, and re-read anything you post once it renders.

## References

- `references/exemplars.md`: paired rewrites by register.
- `references/voice.md`: the owner's own sentences and the habits to learn from them.
- `references/models.md`: published writing worth copying by register, and the habits to leave behind.
- `references/source_rules.md`: the rules in the authors' own words, and which rules are ours.
- `references/maintaining.md`: read it before changing a rule, exemplar, fixture, or checker pattern.
