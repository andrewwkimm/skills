# Published models

These are published pieces by writers known for clear technical prose. Each was read in full and measured with the same script as the house drafts. Use them for structure and for the moves listed here. Do not reuse their sentences: the quotes show a move, and a draft makes the same move with its own facts.

| Piece | Verdict | Registers |
| --- | --- | --- |
| Russ Cox, [`go env -w` proposal](https://github.com/golang/proposal/blob/master/design/30411-env.md) | Strong model | Proposals, tickets, Slack |
| Chase and Cox, [loop variable proposal](https://github.com/golang/proposal/blob/master/design/60078-loopvar.md), Rationale section | Partial model | Proposals, spikes |
| Google SRE book, [example postmortem](https://sre.google/sre-book/example-postmortem/) | Strong model for structure | RCAs, tickets |
| GitLab, [January 31, 2017 database outage](https://about.gitlab.com/blog/2017/02/10/postmortem-of-database-outage-of-january-31/) | Partial model | RCAs |
| AWS, [S3 us-east-1, February 2017](https://aws.amazon.com/message/41926/) | Partial model | RCAs, investigations |
| Cloudflare, [July 2, 2019 outage](https://blog.cloudflare.com/details-of-the-cloudflare-outage-on-july-2-2019/) | Partial model | RCAs, audits |
| Rob Pike, [Errors are values](https://go.dev/blog/errors-are-values) | Partial model | Proposals, tickets |
| Rob Pike, [Go at Google](https://go.dev/talks/2012/splash.article), sections 5, 7, and 14 | Partial model | RCAs, audits |
| Marc Brooker, [Timeouts, retries, and backoff with jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/) | Partial model | Proposals, RCAs |
| Marc Brooker, [Fixing retries with token buckets and circuit breakers](https://brooker.co.za/blog/2022/02/28/retries.html) | Partial model | Spikes, investigations |
| Dan Luu, [Files are hard](https://danluu.com/file-consistency/) | Evidence habits only | Audits, investigations |
| Russ Cox, [Our Software Dependency Problem](https://research.swtch.com/deps) | Timeline section only | RCAs |
| Rob Pike, Notes on Programming in C | Not a model | None |

## What the models share

The claim or decision is one plain sentence, and the evidence carries numbers with their base: a rate with its denominator, a date, and who measured. Causes often get their own short sentence ("This is because of correlation." in Brooker's timeouts article), which keeps the claim sentence clean. A cause chain often runs with no linking words, because each sentence picks up the object of the one before it. Alternatives are rejected on a named cost, and the stronger pieces grant what the alternative gets right before rejecting it.

The models use more commas than the house drafts, from 0.5 to 1.4 per sentence against 0.6 to 0.8. Their commas sit in lists, after opening phrases, and before a second verb that shares the first verb's subject. Commas that join two full clauses are rare, under about 9 per thousand words. The defect in a house draft is therefore a stapled pair of facts, which shows up as a comma before `and`, and cutting commas in general does not fix it. Short clauses about one event join with no comma ("the `write` method becomes a no-op but the error value is saved" in Errors are values). Long clauses with different subjects need the comma, and Go at Google shows the misreading that follows without it: "the buffer is allocated in a single block of memory along with the containing struct and no indirection is required."

## Proposals and spikes

- **Problem, then decision, in two sentences.** The `go env` abstract: "Setting environment variables for `go` command configuration is too difficult and system-specific. We propose to add `go env -w`, to set defaults more easily."
- **Scope stated as a rule.** "Only the `go` command will consult the `os.UserConfigDir()/go/env` file." A reviewer cannot widen the scope by assumption.
- **Alternative rejected on its cost.** "An alternative would be to introduce a richer configuration file format, such as JSON, TOML, XML, or YAML, but then we would also need to define how these richer values can be overridden in certain contexts."
- **Concession before rejection.** The loop variable proposal grants that "this “all at once” approach may be viable even for sizable code bases" before naming what it costs.
- **Where the recommendation fails.** "This approach doesn't work in cases where clients have substantial network latency, such as over the internet." (Brooker, timeouts)
- **The price of the option not chosen.** "A model with state shared between clients would change these results, but also significantly increase the complexity of the system" (Brooker, retries)
- **Owner and target in one line.** "Russ Cox plans to do the implementation in the `go` command in Go 1.13."

Leave behind: the full proposal placed after a page of background (loop variable proposal), an open question tucked into a parenthesis (`go env`), the jokey idiom "if the stars align", maxims such as "The current cures for this problem are worse than the disease.", "Obviously", and em-dash asides.

## Postmortems and RCAs

- **Impact with what was not affected.** "Estimated 1.21B queries lost, no revenue impact." (SRE) and "Code repositories or wikis hosted on GitLab.com were unavailable during the outage, but were not affected by the data loss." (GitLab)
- **An estimate labeled as one.** "Our best estimate is that it affected roughly 5,000 projects, 5,000 comments and 700 new user accounts." (GitLab)
- **The actor named in the first statement of cause.** "On July 2, we deployed a new rule in our WAF Managed Rules that caused CPUs to become exhausted" (Cloudflare)
- **Why the cause stayed hidden.** "Under normal circumstances, the rate of task failures due to resource leaks is low enough to be unnoticed." (SRE)
- **A cause chain where each sentence picks up the last.** "The servers that were inadvertently removed supported two other S3 subsystems." follows the sentence about removing the servers. (AWS)
- **The guard, not the person.** "the tool used allowed too much capacity to be removed too quickly." (AWS)
- **The path nobody had exercised.** "we have not completely restarted the index subsystem or the placement subsystem in our larger regions for many years." (AWS)
- **Slow recovery as its own problem.** "We'll break up the incident into 2 main problems: GitLab.com being down, and it taking a long time to restore GitLab.com." (GitLab)
- **A miss, its causes, then the plan.** "but it's still bigger than we expected. There are two reasons for this. First, we found a bug:" (Go at Google)
- **Action items as tracked rows.** The SRE table gives each item a verb-first description, a type, an owner, a bug, and a status.

Leave behind: the anecdote opener (Cloudflare), the throat-clearing opener "We'd like to give you some additional information" (AWS), a duration the reader has to compute (AWS), emotional adjectives, the promise that the failure "will never recur" (Cloudflare), defensive credentials such as "an authorized S3 team member using an established playbook" (AWS), the verdict "Losing production data is unacceptable." (GitLab), jokes in action items (SRE), action items with no owner (GitLab), and eight-sentence paragraphs (AWS). Telegraphic fragments suit timeline rows and form fields, never paragraphs.

## Audits and investigations

- **The measurement before the argument.** "We recently scanned all the open source projects we could find and discovered that this snippet occurs only once per page or two" (Errors are values)
- **Method, then the result in a short sentence.** "We found about 600 such commits." follows the sentence that says how the commits were collected. (Loop variable proposal)
- **A rate with its denominator.** "The rate of test failure caused by the change was about 1 in 8,000." (Loop variable proposal)
- **The limit of the sample.** "there is always the possibility that Google’s tests may not be representative of the overall ecosystem’s tests" (Loop variable proposal)
- **What absence of evidence means.** "if they don't find a violation of a property, that's not a guarantee that the property holds." (Luu)
- **Findings ranked by frequency.** "The most common class of error was incorrectly assuming ordering between syscalls." (Luu)
- **An unknown stated as a fact.** "today we still do not have an accurate understanding of the dependency requirements of large Google C++ binaries" (Go at Google)
- **The cause in its own sentence.** "That's because each client is breaking independently." (Brooker, retries)

Leave behind: rhetorical-question openings (Luu, Our Software Dependency Problem), folksy hedges such as "pretty much", the recommendation saved for the end (Luu and both Brooker pieces), qualifications that matter hidden in parentheses (Brooker, retries), and sarcasm (Luu).

## Tickets and Slack proposals

- **A mechanism as one when-then sentence.** "As soon as an error occurs, the `write` method becomes a no-op but the error value is saved." (Errors are values)
- **The exact wrong result.** "After this loop executes, `ids` contains 10 identical pointers, each pointing at the value 10, instead of 10 distinct pointers to 0 through 9." (Loop variable proposal)
- **An edge case as a testable rule.** "If the file contains multiple lines beginning with `<NAME>=`, only the first has any effect." (`go env`)
- **Options scored against named criteria.** "No retries fails on the first criterion, and N retries fails on the second." (Brooker, retries)

## Habits to leave behind everywhere

Every model has a quotable line somewhere: a maxim, a slogan, a chiasmus, or a one-sentence paragraph that exists for its rhythm, such as "Values can be programmed, and since errors are values, errors can be programmed." (Errors are values). These read well in a talk and badly in a work document, and they are the same shapes the hard bans catch in machine prose. The same goes for the "not X, it's Y" frame, filler connectors such as "Of course", "Moreover", and "For the record", jokes and personal asides, and em-dash interruptions.
