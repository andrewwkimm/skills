# RCA: Mobile login failures from the expired `gw-auth` certificate, May 6

## Executive summary

On May 6 the TLS certificate on the internal API gateway `gw-auth` expired at 09:00 UTC. From then until 12:12 UTC, 41% of mobile app login attempts failed, a span of 3 hours 12 minutes. About 18,000 users saw a login error and support opened 214 tickets. Web logins use a different gateway and were not affected.

The certificate expired because I disabled its renewal job on April 2 while moving the gateway to a new cluster and did not turn it back on after the move. Three expiry alerts fired in the week before, but each one went to an archived Slack channel. I re-enabled the job on May 6. I'm asking leadership to accept the two remaining corrective actions below, due May 20 and May 27.

## Chronology

| Date and time (UTC) | Event |
| --- | --- |
| April 2 | I disabled the certificate renewal job while moving `gw-auth` to a new cluster. |
| April 29, May 3, May 5 | The expiry alert fired at 7, 3, and 1 days before expiry and posted to the archived Slack channel. |
| May 6, 09:00 | The certificate expired and 41% of mobile login attempts began failing. |
| May 6, 11:40 | The on-call engineer found the expired certificate in client error logs. |
| May 6, 12:05 | I renewed the certificate manually. |
| May 6, 12:12 | Mobile logins recovered. |
| May 6 | I re-enabled the renewal job. |

## Root cause

The certificate expiring at 09:00 UTC on May 6 set off the outage. The underlying cause was a change I made five weeks earlier: I turned off the renewal job for the cluster move, meaning to re-enable it once the move was done, and I never did. The cluster migration runbook has no step that lists disabled jobs before sign-off, so nothing in the process would catch it.

The expiry alert only posts to Slack and doesn't page anyone. All three of its warnings (7, 3, and 1 days before expiry) went to a channel that was archived in March, and none of them reached a person before the certificate expired.

Slow detection was a second cause. At 11:40 UTC the on-call engineer found the expired certificate by reading client error logs. That was 2 hours 40 minutes after logins started failing, and the fix took another 32 minutes once the cause was known. I haven't established what led the on-call engineer to those logs, or why a 41% login failure rate didn't page anyone sooner. Reviewing the paging history for May 6 would answer both questions.

## Corrective actions

| Action | Owner | Due | Status |
| --- | --- | --- | --- |
| Re-enable the `gw-auth` certificate renewal job. | RCA author | May 6 | Done |
| Move the certificate expiry alert from Slack to the paging system. | SRE | May 20 | Open |
| Add a step to the cluster migration runbook that lists disabled jobs before sign-off. | Platform team | May 27 | Open |

With paging, an expiry warning reaches the on-call engineer even if a Slack channel is archived. The runbook step catches any job left disabled after a future cluster move, not just certificate renewal. Neither action speeds up detection of a failure spike like the one on May 6. That depends on what the paging review finds.
