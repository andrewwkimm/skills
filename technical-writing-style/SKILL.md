---
name: technical writing style
description: "Writes and edits technical prose for docs, blog posts, design docs, postmortems, tickets, and chat messages in a plain, sourced, non-machine register. Use when drafting or revising any prose deliverable, or when asked for Bernoff style, no-BS style, plain language, or a style pass. Covers evidence rules, diction, sentence construction, structure, hard bans, and per-audience register profiles."
---

# Technical Writing Style

Plain, specific, sourced prose for work documents, built on Bernoff's *Writing Without Bullshit*, then Zinsser and Strunk and White (`references/source_rules.md`). The writer knows the subject, respects the reader's time, and has no interest in sounding impressive.

## Precedence

When rules conflict, the higher rule wins. Say which rule you broke and why.

1. Factual accuracy, including sourcing.
2. Completeness of what the reader needs to act.
3. Clarity for the declared audience.
4. Hard bans.
5. Flags, which a human confirms.
6. The checker's numeric ranges, which you may break with a stated reason.

## Before drafting

Settle four things: the register (a row in Register profiles), the audience and what they already know, the exposure (private, team, or broad), and the action the reader should take.

These choices and any process notes stay out of the deliverable. What the writer checked or could not verify goes in the reply to the requester. The document opens with the subject, the conclusion, and the next action, with no metadata header. Methodology that lets the reader trust the data stays.

A conversational reply to the requester takes a fast path: Evidence, the hard bans, and the Chat reply row. It skips the handover checklist unless the text will be posted for others or pasted into a document.

## Evidence

Every number, date, version, error string, and named behavior traces to a source, such as a linked document, a commit, a log line, a test run, or the author's own knowledge. Anything else comes out. Link the source where the claim appears, or point to the query or script that reproduces it.

- Quote error messages, log lines, and code verbatim. A clean paraphrase invents precision the source did not have.
- Never invent detail around a real fact. A regression test that exists licenses no claim about how long it runs.
- Prefer an honest vague sentence to a specific invented one, since the push for concrete detail is what tempts a writer to fabricate.
- Never infer intent, competence, cause, frequency, or generality from evidence that does not establish it, and do not extend one example into a pattern.

## Uncertainty

Not knowing something splits four ways.

- **The fact exists and you have not looked.** Look it up. Answer every open question you can close with the access already in hand, and keep only the ones that need someone else.
- **You hold a judgment you cannot prove.** State it flat and own it, and strip `I think`, `it seems to me`, and `in my experience`. If the sentence cannot survive flat, shrink the claim rather than keep it at full size: narrow the subject (`#412 renamed the field` for `the team decided`), the timeframe (`as of the April release`), or the source (`I found no runbook in the wiki or the repo's docs/`).
- **Nobody measured it.** Write the gap as its own sentence and say what would close it: "We have not measured p99 latency under retry storms. A load test against staging would settle it."
- **You think you are probably wrong.** Delete the sentence.

When the count is not the point, name the subject instead of the quantity: "five of seven recruiter candidates failed the screen" beats "most candidates fail." Comparisons and accurate intensifiers stay, so the target is few qualifiers, never zero. The house budget is one weasel word per document, and a named gap does not count.

## Voice and diction

Voice follows the document. Proposals and plans use "we" or a neutral voice, and analysis keeps "I" for who measured what ("I timed the last 200 builds"). State a recommendation as what should happen or what you will do, such as "I plan to raise the limit on Thursday," and avoid "I recommend."

Prefer the short common word. Turn nominalizations back into verbs, so `make a decision` becomes decide. Do not stack nouns; if `schema-handling code` reads better as "the code that reads the file layout," rewrite it.

Use the domain's own terms, such as `p99` or `connection pool`. Before coining a compound such as `reference topology`, check that the source uses it, and define it at first use if it does not. Do not borrow a technical-sounding word from another field, such as `runway` for a minimum.

A plain idiom is fine when it carries a judgment the facts support, such as "a textbook N+1 query."

Replace fat words with lean ones: `utilize` → use, `in order to` → to, `prior to` → before, `due to the fact that` → because, `is able to` → can. The checker holds the full list.

## Sentences

**The deletion test.** Every sentence carries a fact, a decision, a material uncertainty, or a reader action that disappears if you delete it. If deleting it costs only emphasis or framing, merge it into a neighbor or cut it. A clause that says how two facts relate passes, because the relation is information the reader would otherwise have to work out. Length is not the test, since a long sentence can be pure verdict.

**Verdicts fail it at any length.** Cut them and let the facts stand.

- An announcement labels a paragraph before delivering it: "The failure is not theoretical."
- A maxim restates the reasoning as a general principle: "Running both is normal."
- An appended verdict scores a decision the sentence already justified: ", so the fixed window is the right trade." State the cost and who absorbs it instead.

**Connect the reasoning.** When one fact explains, qualifies, or contradicts another, join them in one sentence with the word that names the relation, such as `because`, `since`, `although`, `unless`, `rather than`, or `which means`, or open the next sentence with `However`, `Even then`, `Instead`, or `In practice`. A paragraph that argues something usually needs one sentence of 25 to 40 words with a dependent clause, since a paragraph of short, equally dense statements leaves the reader to supply every link and reads as machine output. A 25-word sentence with no waste beats three 8-word sentences that restate each other.

**Vary the sentences.** A run of loose sentences, each two clauses joined by `, so`, `, which`, `, and`, or `, while`, reads as singsong (Strunk and White, Rule 18). Recast one around a subordinate clause, use a semicolon, or let an unrelated fact stand alone. Allow at most one bare sentence under nine words per paragraph, and never two in a row.

**Readable in one pass.** Keep to three subordinate clauses at most, with no relative clause nested in another, no nested parentheticals, and no more than ten words between subject and verb.

**Fragments.** The deletion test and the fragment bans apply inside list items, table cells, and steps. Write each item as a sentence that says what happens and why. A cell that holds a bare value is fine.

## Structure

- **Answer first.** The claim goes in the first sentence. Under a question heading, that sentence names its subject, so a section never opens on a bare `Yes` or `No`. Order the document by what the reader needs to act: the answer and the next step, then the reasoning, then background and sources. Sections follow the content, and each argument appears in one section only.
- **Paragraphs.** One step of the argument per paragraph, six lines or fewer. The first sentence states a fact, and the emphatic words go at the end of the sentence.
- **Current state.** Describe how things work now once, where the problem is stated, and don't open each point with "Today" or "Currently."
- **Time zones.** Name the zone on every clock time, following the requester's choice.
- **Tables and lists.** Use a table when three or more items share two or more attributes, and make every chronology a table of time and event. Use a plain list when each item is one sentence, a numbered list for a sequence, and prose for one or two items. Avoid tables in chat, where they render badly.
- **Plain paragraphs by default.** Prefer ordinary paragraphs to ones that open with a bold sentence. A bold lead phrase that labels a list item is fine.
- **Next step.** Name what happens next and by when. Avoid deferential asks such as "I ask leadership to accept."
- **Endings.** Stop at the last substantive point. A closing summary, moral, or exhortation goes in only when the author asks.

## Judgment

- **Decision status.** Keep a recommendation, an open question, and a confirmed decision distinct. An option under review stays an option even when a reviewer favors it.
- **Opinions.** State them once, without apology.
- **Caveats.** Spend about one per section, at the point where an informed reader would otherwise stop trusting you. Front-loaded caveats read as hedging.
- **Scope.** Answer the question asked. Add context only when it changes the answer or prevents a mistake, and correct a contradiction only when it affects action or the record.
- **Referents.** Repeat the noun when a pronoun could attach to more than one thing nearby.
- **People.** In internal writing, critique incentives, decisions, mechanisms, and outcomes, and leave motive, competence, and character alone. The wider the exposure, the less a reader should be able to identify a person or team.

## Hard bans

**Fail** blocks once the checker detects or a reviewer confirms the pattern. **Flag** is a checker candidate a human confirms. **Manual** needs review by eye. A confirmed violation of any status is zero tolerance.

The last four rows are the stock shapes a writer reaches for once the obvious tells are banned. Write the plain sentence instead.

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
| Triadic emphasis fragment: `One lockfile, one resolver, no drift.` | Fail | Fold into the causal sentence it decorates |
| Verbless three-part list as a sentence: `Faster builds, fewer flakes, smaller images.` | Flag | Fold into the causal sentence it decorates |
| Closing exhortation: `Go build something` | Fail | Delete |
| Exclamation points, emojis, cheery closings | Fail | Delete and state it plainly |
| Passive voice with no agent | Fail | Name the actor. Test by appending "by zombies" |
| Announcement, maxim, or verdict words such as `the right trade` | Flag | Cut it, or state the cost and who absorbs it |
| Finality verb on unmerged work: `#412 establishes`, `the draft spec settles` | Flag | Reserve `establishes`, `settles`, and `chose` for merged or shipped work, and name the status |
| Compliance narration: `satisfying the requirement` | Flag | Delete. The content shows it |
| Run of three loose sentences | Flag | Recast one as a simple sentence or use a semicolon |
| Figurative coinage or verb: `closing the loop`, `learned the hard way`, `shrinks to`, `unlocks` | Manual | Use the domain's own words and the literal verb. The metaphor list is examples, never a boundary |
| Opening that restates the question | Manual | Start with the answer |
| Rule-of-three list whose third item is filler | Manual | Keep the items that carry facts |
| Absence claim without a search scope: `no runbook exists` | Manual | Say where you looked |
| Set-piece framing: a split or figure set up once and reused to label the parts (`half done… the first half… the other half`) | Manual | Name each part by what it is |
| Balanced three-clause sentence: `Keys set the scope, tags set the owner, and the TTL sets the lifetime.` | Flag | Keep the clauses the reader needs, or use a list or table |
| Setup before the payload: a bare `Yes.` or `No.` opening a section, or a short clause and a colon ahead of the real claim | Flag | Answer in a sentence that names the subject |
| Verification as a trailing clause: `, which I confirmed locally` | Flag | Say what you ran and what it showed in its own sentence, or leave it for the reply |

## Register profiles

Follow the row for the declared register.

| Register | Rules |
| --- | --- |
| Spikes and technical proposals | Lead with the recommendation and its reason in one or two sentences. Then give each change with the problem it fixes and why, then the plan, then the reasoning and sources. Describe decisions and limits in prose and leave configuration and code to the implementation ticket. Plan steps name who does what by when. Use "we" or a neutral voice |
| Design proposals | Own every decision: the choice, the reason, and the evidence. For an open fork, give one default, one fallback, and the gate that switches them. Defer to reviewers on open questions without deference language such as `that is my lean` |
| Postmortems and RCAs | Each sentence names an actor and an action, including in the chronology (`I merged the change`, never `the change was merged`). The author owns their own defects in first person without ceremony, and the summary stays matter-of-fact. Describe others by role and what they did, without judging motive |
| Audits and investigations | Open with the finding, or one sentence of the symptom when the finding needs it. Give the method in a sentence or two, then the findings ranked by impact with their evidence, then what you plan to do and in what order. Use "I" for who measured what |
| Jira tickets | A title that states the problem, then a few sentences a new teammate can pick up: one line of context with a link, the problem and its evidence, where it lives in the code, and the suggested approach as a sentence in the body. Neutral voice, though first person fits work the writer did (`I reproduced it locally with...`). Acceptance criteria are short, checkable outcomes, one per line, and only as many as the change needs |
| Slack proposals | No `Heads up`. State the option, the tradeoff, and what you plan to do absent objection. When you need an answer, ask one concrete question and name the next step. Write two or three short paragraphs separated by blank lines, and link a document for anything longer |
| Chat reply | Lead with the answer in plain words, and give enough for the reader to build a model of the situation, skipping background they have shown they know. Preserve decision status and correct only the point at issue |
| Engineering blog | Claim in sentence one, few caveats, casual but not chatty, opinions allowed, concrete examples over abstraction |
| Organizational posts | First person. Name incentives plainly, skip moralizing, and spend the caveat budget where the reader would push back |
| Sensitive internal critique | Describe the observable pattern, its effect on the work, and the question it raises for the system. Name no individual and make no claim about motive |
| Reference docs | Second person, present tense, active voice, no figurative language or personality |
| How-to and tutorials | Second person imperative, one action per step, and the result of each step |
| Docstrings | Google convention, non-imperative phrasing, one line where one line suffices |

## Before handing over

1. **Sourcing.** Check every specific against the inputs, and delete or label any you cannot trace.
2. **Sentences.** Run the deletion test on every sentence, link the related facts in each paragraph that argues something, and confirm zero hard-ban hits.
3. **Register.** The draft follows its row and asks for the declared action.
4. **Cut.** Cut repetition, filler, and verdicts, and keep the words that link one fact to the next.
5. **Checker.** Run `scripts/style_check.py <file>` after every edit. Exit 1 means a ban fired and exit 2 means Flags await a human, and only a human decision justifies `--accept-flags`. Pass `--all` to list every Flag. Use `--reference` for a rulebook. Range warnings are budgets.
6. **Links and publishing.** Open every cited link and confirm it supports its claim, and re-read anything you post once it renders.

## Changing this skill

Read `references/maintaining.md` before changing a rule, exemplar, fixture, or checker pattern. It holds the size budget and the ban on real identifiers.

## References

- `references/exemplars.md`: paired rewrites by register.
- `references/source_rules.md`: the rules in the authors' own words, and which rules are ours.
