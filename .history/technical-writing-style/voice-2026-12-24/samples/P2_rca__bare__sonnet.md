# RCA: Mobile login failures from expired `gw-auth` certificate (May 6)

## Executive summary

On May 6, the TLS certificate on the internal API gateway `gw-auth` expired at 09:00 UTC. Mobile app logins depend on `gw-auth`, so 41% of mobile login attempts failed for 3 hours 12 minutes, until 12:12 UTC. About 18,000 users saw a login error, and support opened 214 tickets. Web logins use a different gateway and were not affected.

I caused this outage. I disabled the certificate renewal job on April 2 during the gateway's move to a new cluster. I meant to re-enable it afterward and didn't. Three expiry alerts then fired, but they went to a Slack channel that had been archived in March, so no one saw them. The outage lasted about two and a half hours longer than it needed to because nothing alerted us when the certificate expired.

## Chronology (UTC)

| Time | Event |
|---|---|
| Apr 2 | I disable the renewal job for `gw-auth` while moving the gateway to a new cluster. |
| Apr 29, May 3, May 5 | Expiry alerts fire at 7, 3, and 1 day before expiry. They go to an archived Slack channel and nobody sees them. |
| May 6, 09:00 | The certificate expires. Mobile login failures begin. |
| May 6, 11:40 | The on-call engineer finds the expired certificate in client error logs. |
| May 6, 12:05 | I renew the certificate manually. |
| May 6, 12:12 | Logins recover. |

## Root cause

Two independent failures combined, and either one alone would have prevented the outage.

1. **The renewal job stayed disabled.** I turned it off as a temporary step in the cluster migration and had no reliable way to remember to turn it back on. The migration runbook had no step to list disabled jobs before sign-off, so the migration was closed with the job still off.
2. **The expiry alert reached no one.** It was routed to a Slack channel that was archived in March. Archiving the channel did not trigger a review of what was still sending alerts to it. Even with the job disabled, the 7-day, 3-day, and 1-day alerts would have given us time to renew by hand.

Detection was also slow. We found the problem from client error logs, not from monitoring, which accounts for the 2 hours 40 minutes between expiry and diagnosis.

## Corrective actions

| Action | Owner | Due |
|---|---|---|
| Re-enable the certificate renewal job | Author | Done May 6 |
| Move the certificate expiry alert to the paging system | SRE | May 20 |
| Add a step to the cluster migration runbook that lists all disabled jobs before sign-off | Platform team | May 27 |

Together, these actions address both failures. The renewal job is running again. The paged alert means a lapsed renewal reaches a person. The runbook check stops a temporarily disabled job from being forgotten at the end of a migration.
