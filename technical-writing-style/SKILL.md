---
name: technical writing style
description: "Writes and edits technical prose for docs, blog posts, design docs, postmortems, tickets, email, and chat messages in a plain, sourced register that reads as the requester's own. Use when drafting or revising any prose deliverable, or when asked for Bernoff style, no-BS style, plain language, or a style pass. Runs an intake-and-questions protocol that puts the requester's sentences in the document, then applies evidence rules, hard bans, and per-register profiles."
---

# Technical Writing Style

Plain, specific, sourced prose for work documents, built on Bernoff's *Writing Without Bullshit*, then Zinsser and Strunk and White (`references/source_rules.md`). The sentences a reader believes are the ones only the author could have written, so the protocol below collects those from the requester before anything is drafted.

## Precedence

When rules conflict, the higher one wins, and you say which rule you broke and why.

1. Factual accuracy, including sourcing.
2. Completeness of what the reader needs to act.
3. Clarity for the declared audience.
4. Hard bans, then Flags, which a human confirms.
5. The checker's numeric ranges, which you may break with a stated reason.

## How a document gets written

The requester holds what no rule can supply: which numbers are rough, what they think, what they would say out loud. The protocol collects that in one round and keeps the second round to a review.

1. **Intake.** Read everything the requester hands over (the spike, thread, ticket, logs) and whatever those point to. Settle the register (a row in Register profiles), the audience and what they know, the exposure, and the action the reader should take. For a proposal, RCA, or audit, read its section of `references/models.md`. List every number, cause, and decision the document will make, each with its source or marked missing.
2. **One batch of questions.** Ask up to five, together, with the question tool when one exists and in one message otherwise. A question qualifies only if its answer changes a sentence: a number whose source or firmness is unclear, a decision only the requester can make, what they think of the main recommendation, and two or three places where a sentence of theirs carries more than anything you could write (usually the opening claim, the one judgment in a section, and the caveat they would actually voice), asked for as a rough sentence however they would say it out loud. Never ask about tone, length, or format; the register row settles those. A second batch is allowed only when an answer opened a fact or decision the first batch could not have anticipated, and the reply says which answer did.
3. **Treat the answers as evidence.** A fact inside the requester's sentence is checked like any other; when the sources contradict it, write the supported version and name the correction in the reply. Fix grammar and spelling. Keep the word choice, the order of ideas, and the length unless a hard ban or an error forces a change. Write your own sentences around theirs in the same register, matching the formality and never copying the shape elsewhere.
4. **One draft.** Return the whole document, opening with the subject, the conclusion, and the next action, with no metadata header and no bracketed placeholder such as `[Name]`. The reply rather than the document carries: where each supplied sentence went and what changed in it, what you could not verify, answers to any question the requester asked about the document, and the checker's Rhythm line.
5. **One review.** The requester marks sentences or sections. Rewrite only those and say what changed.

**Without the requester.** When the requester asks for the document without questions, or is not there to answer, go from intake straight to the draft under the same rules. The reply then carries the questions you would have asked, each with the sentence it would have changed, so a review can answer them in one pass. Never invent the answer to a question you did not get to ask; write the gap.

A conversational reply skips the protocol and takes Evidence, the hard bans, and the Chat reply row. When asked to edit text that already works, return it unchanged and say so.

## Evidence

Every number, date, version, error string, and named behavior traces to a source: a linked document, a commit, a log line, a test run, or the author's own knowledge. Anything else comes out. Link the source where the claim appears, or point to the query that reproduces it, and quote error messages, log lines, and code verbatim. Never invent detail around a real fact (a test that exists licenses no claim about its runtime), prefer an honest vague sentence to a specific invented one, and never infer intent, cause, frequency, or generality from evidence that does not establish it. Methodology that lets the reader trust the data stays in the document; process notes go in the reply.

## Uncertainty

Not knowing something splits four ways. If the fact exists and you have not looked, look it up. If you hold a judgment you cannot prove, state it flat and own it, without `I think`; if it cannot survive flat, shrink the claim by narrowing the subject (`#412 renamed the field` for `the team decided`), the timeframe (`as of the April release`), or the source (`I found no runbook in the wiki`). If nobody measured it, write the gap as its own sentence and say what would close it: "We have not measured p99 latency under retry storms. A load test against staging would settle it." If you think you are probably wrong, delete the sentence.

When the count is not the point, name the subject: "five of seven recruiter candidates failed the screen" beats "most candidates fail." Accurate intensifiers and comparisons stay. The budget is one weasel word per document, and a named gap does not count.

## Voice and diction

Proposals use "we" or a neutral voice, and analysis keeps "I" for who measured what. State a recommendation as what should happen or what you will do, such as "I plan to raise the limit on Thursday," and avoid "I recommend." A judgment the requester supplied stays written as theirs (`I'd rather not promise the 28th`).

`references/voice.md` holds sentences the owner wrote. Read it before drafting to set the register of your own sentences: contractions where the row allows them, the concession at the end rather than the front, the example dropped inline with `like`, the judgment owned in first person. It is a register to match and never a shape to repeat.

Prefer the short common word, leave a noun that names a thing alone (`configuration` and `migration` are the domain's words), define at first use any compound the source does not use, and do not borrow technical-sounding words from other fields, such as `runway` for a minimum. A plain idiom is fine when it carries a judgment the facts support, such as "a textbook N+1 query." Replace fat words with lean ones (`utilize` → use, `prior to` → before, `is able to` → can); the checker holds the list.

## Sentences

- **The deletion test.** Every sentence carries a fact, a decision, a material uncertainty, or a reader action that disappears if you delete it. If deleting it costs only emphasis or framing, cut it or merge it into a neighbor. Verdicts fail at any length: the announcement ("The failure is not theoretical."), the maxim ("Running both is normal."), and the appended score (", so the fixed window is the right trade"). State the cost and who absorbs it instead. In a first-person register the author may spend one framing sentence per document, a maxim or an aside that sets up what follows, and the requester's own framing counts as that sentence.
- **Combine what belongs together.** Facts that share a subject, a cause, or one event share a sentence, and two short sentences in a row on one subject merge, usually with a relative clause, a participle, or a colon. A thought that runs to 40 words gets a 40-word sentence. Split only for unrelated facts, a fourth subordinate clause, or a lost subject; never join two full sentences with a comma alone; and when unrelated facts must share a sentence, give each its own actor ("drivers saw a stale route and dispatch got 40 reports").
- **Consequences and time.** `, so` and `which means` each appear at most once per paragraph; a consequence can also arrive as its own sentence, after a colon, or unstated when the order makes it plain. Present tense carries "now", and `today`, `currently`, and `as things stand` each appear at most once in a document.
- **Lists inside sentences.** Three is not a target. An inline list has as many items as there are facts: stop at two when two carry the point, write four when there are four, and give a list its own sentence or a colon when it would otherwise trail a full clause after a comma. Published writers land on three in two or three sentences per hundred; a document that keeps landing there reads as machine output however real each item is.
- **Commas.** None before `and` or `but` between two short clauses about one event ("the upload fails but the file is kept"); one when either clause runs past about eight words. A comma after a short opener is optional unless two numbers would run together ("On May 6, 41% failed").
- **Fragments.** The deletion test and the fragment bans apply inside list items, cells, and steps; a cell holding a bare value is fine.
- The checker holds the reader-load limits and the rhythm bands measured from published writers. A warning there is fixed by ear on two or three sentences, never by another rule.

## Structure

- **Answer first.** The claim goes in the first sentence, and under a question heading that sentence names its subject rather than opening on a bare `Yes` or `No`. Order the document by what the reader needs to act: the answer and the next step, then the reasoning, then background and sources. Each argument appears in one section only, and how things work now is described once, where the problem is stated.
- **Paragraphs.** One step of the argument per paragraph, usually two to five sentences, since a run of one-sentence paragraphs reads as slides.
- **Tables and lists.** A table when three or more items share two or more attributes, including every chronology; a numbered list for a sequence; a plain list when each item is one sentence; prose for one or two items. No tables in chat.
- **Time zones.** Name the zone on every clock time, following the requester's choice.
- **Next step and endings.** Name what happens next and by when, without deferential asks, and stop at the last substantive point, with no closing summary, moral, or exhortation unless the author asks.

## Judgment

- **Decision status.** Keep a recommendation, an open question, and a confirmed decision distinct. An option under review stays an option even when a reviewer favors it.
- **Opinions and caveats.** State an opinion once, without apology. Spend about one caveat per section, at the point where an informed reader would otherwise stop trusting you. In a first-person register the concession may open the paragraph ("None of these are hard blockers, but…"), which is how the owner writes; in an RCA, ticket, or reference doc it follows the claim.
- **Scope.** Answer the question asked, and add context only when it changes the answer or prevents a mistake.
- **Referents.** Repeat the noun when a pronoun could attach to more than one thing nearby.
- **People.** Critique incentives, decisions, mechanisms, and outcomes, never motive, competence, or character. The wider the exposure, the harder a person or team should be to identify.

## Hard bans

**Fail** blocks once the checker or a reviewer confirms it, **Flag** is a checker candidate a human confirms, and **Manual** needs review by eye. Any confirmed violation is zero tolerance. The later rows are the stock shapes a writer reaches for once the obvious tells are banned.

| Pattern | Status | Action |
| --- | --- | --- |
| Em dash, and inline `--` used as a dash. En dash is allowed | Fail | A comma, a colon, or two sentences |
| Staged contrast: `It's not X. It's Y.`, `not just X but Y`, `less X, more Y` | Fail | State the claim once, positively |
| Correction contrast: `X, not Y`, `not X but rather Y` | Flag | Keep when both halves tell the reader something; otherwise state the claim once |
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
| Paragraph that opens with a bold sentence | Flag | A plain paragraph; a bold label on a list item is fine |
| Verdict words such as `the right trade`, announcements, and maxims (see the deletion test) | Flag | Cut, or state the cost and who absorbs it |
| Finality verb on unmerged work: `#412 establishes`, `the draft spec settles` | Flag | Reserve `establishes`, `settles`, and `chose` for merged or shipped work |
| Compliance narration: `satisfying the requirement` | Flag | Delete |
| Figurative coinage or verb: `closing the loop`, `learned the hard way`, `shrinks to`, `unlocks` | Manual | Use the domain's own words and the literal verb |
| Absence claim without a search scope: `no runbook exists` | Manual | Say where you looked |
| Set-piece framing: a split or figure set up once and reused to label the parts (`half done… the first half… the other half`) | Manual | Name each part by what it is |
| Balanced three-clause sentence (`Keys set the scope, tags set the owner, and the TTL sets the lifetime.`) or a rule-of-three list whose third item is filler | Flag | Keep the clauses that carry facts, or use a list or table |
| Setup before the payload: a bare `Yes.` or `No.` opening a section | Flag | Answer in a sentence that names the subject |
| Verification as a trailing clause: `, which I confirmed locally` | Flag | State what you ran and saw in its own sentence, or leave it for the reply |
| Bad joins: unrelated facts stapled with `, and` or a subject repeated after it (`users saw…, and users opened…`); long clauses with different subjects and no comma; a comma splice | Flag | See Combine what belongs together |
| Filler connector: `Of course`, `Obviously`, `Needless to say`, `Moreover`, `To make matters worse` | Flag | Delete |
| Promise that a failure cannot recur | Manual | Say what the fix prevents |

## Register profiles

Follow the row for the declared register. The first-person registers (spikes and technical proposals, design proposals, email, Slack, chat reply, engineering blog, organizational posts) take the owner's register from `references/voice.md`: sentences that run long when the thought does, the concession before the point, a framing sentence, reasoning in prose. They borrow the sentence shapes and not the chat phrasing: a spike says "neither alternative removes the missed incidents" rather than "I don't think either holds up", and "the risk is" rather than "the risk I keep coming back to". The other rows keep the claim-first, caveat-after shape.

| Register | Rules |
| --- | --- |
| Spikes and technical proposals | Lead with the problem and the recommendation, then each change with the problem it fixes, then the plan, then the reasoning and sources, written as prose paragraphs that reason out loud; tables carry counts, schedules, and costs and nothing else, and headings appear only where a reader will jump. Reject each alternative on its specific cost after granting what it gets right. Configuration and code go to the implementation ticket. Plan steps name who does what by when. "We" or a neutral voice |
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

1. **Sourcing.** Check every specific against the inputs, including the requester's own sentences, and delete or label any you cannot trace.
2. **Sentences and register.** Run the deletion test on every sentence, confirm zero hard-ban hits, and confirm the draft follows its row and asks for the declared action. Cut repetition, filler, and verdicts, and nothing for length alone.
3. **Checker.** Run `scripts/style_check.py <file>` after every edit. Exit 1 is a ban and exit 2 is unreviewed Flags; only a human decision justifies `--accept-flags`. Pass `--all` to list every Flag and `--reference` for a rulebook. Put the Rhythm line in the reply.
4. **Links and publishing.** Open every cited link and confirm it supports its claim, and re-read anything you post once it renders.

## References

- `references/voice.md`: the owner's own sentences and the register to match around them.
- `references/models.md`: published writing worth copying by register, and the habits to leave behind.
- `references/exemplars.md`: paired rewrites by register.
- `references/source_rules.md`: the rules in the authors' own words, and which rules are ours.
- `references/maintaining.md`: read it before changing a rule, exemplar, fixture, or checker pattern.
