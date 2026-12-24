# Voice

Sentences the owner wrote without assistance, and one message from a colleague whose style the owner accepts. Use them to set the register of the sentences you write around the owner's; do not reuse the sentences or the facts in them, and do not copy a shape more than once in a document. A habit that appears in one passage is a hint and a habit that appears in two or more is a rule.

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

## Owner, the opening of a team style guide

> This is a short guide describing the preferred code and testing style for the Data Products team. It covers what static checkers cannot check, namely, how code is structured, handles failure, and is tested. For general style guidelines not covered by our stack checkers or this guide, defer to the wisdom of the Google Python Style Guide.
>
> None of these rules are meant to be a hard blocker but rather a guideline for our team to consider as we continue to manage the complexity of our growing codebase and offer a shared perspective within our team.
>
> A timeless, profound insight is that code is read more often than it is written. Readable code lets us follow what it does without being confounded frequently, which makes it faster to review, debug, refactor, and add new features. What makes code readable is inherently subjective and differs with each person's qualitative experiences, but here are some general guidelines to follow:

- The concession comes before the point and takes a whole sentence (`None of these rules are meant to be a hard blocker but rather…`). The rules allow this in first-person registers because of passages like this one.
- A framing sentence opens the argument (`A timeless, profound insight is that…`), with a little irony in the adjectives. One per document.
- `namely`, `but rather`, and a colon that sets up the list are all in the owner's hand; the correction contrast is a Flag for review, never a Fail.
- Light wryness toward authority (`defer to the wisdom of`).
- The sentence that explains a mechanism runs to 30 words with a `which` clause carrying the consequence.
- The owner dislikes `confounded frequently`: a formal verb where the spoken one (`lost`, `tripped up`) would do. Match the register's plain verbs, not its occasional Latinate reach.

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

## What the passages share

- Register is semi-formal: contractions, `gonna`, `basically`, first person throughout, no exclamation points, no emoji. The guide is a notch more formal than the messages and still reasons out loud.
- The sentence grows when the thought does. Average length is ordinary; the spread is wide.
- Claims are owned (`I'd imagine`, `I find myself agreeing`, `I envisioned`) rather than stated as facts about the world, and the owner's documents should keep that habit where the register allows first person.
- Specific nouns from the writer's week replace general nouns about the topic.
