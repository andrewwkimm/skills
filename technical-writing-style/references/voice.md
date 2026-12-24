# Voice

Sentences the owner wrote without assistance, and one message from a colleague whose style the owner accepts. Use them to learn the habits listed under each; do not reuse the sentences or the facts in them. The sample is small, so a habit that appears in one passage is a hint and a habit that appears in two or more is a rule.

## Owner, a message to a peer about agent tooling

> Of course the part where it does the task well and minimizing the review loop has been pretty difficult but I've been tremendously pleased how most of the low-value, rote work that would've taken me hours, or even days in the past, like sifting through and debugging pipeline failure error logs and vulnerability remediation, barely takes any effort now.

- One sentence of 58 words, because the thought has a concession, a claim, two examples and a contrast in it. The writer did not split it into four tidy sentences.
- The concession opens the sentence (`Of course the part where... has been pretty difficult but`) and is over in a clause.
- Examples arrive inline, introduced with `like`, in the middle of the sentence rather than in a list afterward.
- Intensity is allowed where it is felt: `tremendously pleased`, `barely takes any effort`.
- Contractions: `I've`, `would've`.

## Owner, a message proposing an idea

> Another idea I had were event-driven tasks. My team has several alerting channels like yours does but most of them are just noise and people barely do anything about them. I envisioned a project where I'd analyze common false negative alerts to clean up the channels then when a true failure hits, an agent automatically investigates it itself, resolves it if possible, creates a Jira ticket with a short summary if not with the appropriate team pinged. That way every failure gets addressed, and if not, makes it actionable for devs and PMs. Though I'd imagine that unless this is done well, we'd just end up in Jira ticket hell.

- Sentence lengths of 7, 22, 52, 17, 19 words in one paragraph. The long one is the one that carries the mechanism.
- The idea is stated as the writer's (`Another idea I had`, `I envisioned`), with the reader's situation acknowledged in passing (`like yours does`).
- The caveat comes last, as its own sentence opening with `Though`, after the idea has been given in full. It is not hedged in advance.
- The mechanism is a sequence inside one sentence (`investigates it itself, resolves it if possible, creates a ticket... with the appropriate team pinged`), not a numbered list.
- Plain judgment words: `just noise`, `barely do anything`, `ticket hell`.
- The grammar is not polished (`Another idea I had were`, a missing comma before `then`). Do not reproduce errors, and do not sand off the looseness either.

## Colleague, a reply the owner accepts as the target register

> I just wanted to get back on this sooner than later. I'm gonna do another pass to make sure I have understood more, but I find myself agreeing with the approach very strongly. I wouldn't say I have your full set up in place so I had to halfway muddle through some similar tableau data pipeline debugging just over the last few days; partly accelerated with Claude, but also more manual than I'd want.
>
> My main hesitation is around giving up control, especially when write access is granted. I think that would be a really interesting discussion to have to see where you're at and your experience with it and then where I'm naturally hesitant.
>
> Another pattern I'm playing with is building intermediate tools. Basically, I'm building bespoke CLIs that I then point Claude at. The main place I do this is where I see it wasting a lot of time reprocessing files to come up with some view that there is an easy deterministic way to produce. In which case I have it write the utility then start using it.

- A semicolon joins two halves of one thought; a fragment (`In which case I have it write the utility then start using it.`) closes a paragraph.
- Specific and recent: `over the last few days`, `tableau data pipeline debugging`, `bespoke CLIs`. Nothing in it could have been written by someone who was not there.
- The hesitation is named as the writer's own and left open (`where I'm naturally hesitant`), not resolved.
- No sentence is under nine words and none is a verdict.

## What the three share

- Register is semi-formal: contractions, `gonna`, `basically`, first person throughout, no exclamation points, no emoji.
- The sentence grows when the thought does. Average length is ordinary; the spread is wide.
- Claims are owned (`I'd imagine`, `I find myself agreeing`, `I envisioned`) rather than stated as facts about the world, and the owner's documents should keep that habit where the register allows first person.
- Specific nouns from the writer's week replace general nouns about the topic.
