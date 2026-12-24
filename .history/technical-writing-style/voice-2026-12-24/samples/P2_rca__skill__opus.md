# RCA: Mobile login failures on May 6 from an expired `gw-auth` certificate

## Executive summary

On May 6 from 09:00 to 12:12 UTC (3 hours 12 minutes), 41% of mobile app login attempts failed because the TLS certificate on the internal API gateway `gw-auth` had expired. About 18,000 users saw a login error. Support opened 214 tickets. Web logins use a different gateway and were not affected.

I caused the outage. On April 2, I disabled the certificate renewal job to move `gw-auth` to a new cluster, and after the move I did not turn it back on. The expiry alert fired three times before the certificate expired, but it posted to a Slack channel archived in March. I re-enabled the renewal job on May 6. The two remaining corrective actions move the expiry alert to the paging system and add a disabled-jobs check to the migration runbook. The last of them is due May 27. This document asks engineering leadership and support leads to accept those actions and their owners.

## Chronology

| Date and time (UTC) | Event |
| --- | --- |
| March | Someone archived the Slack channel that receives the certificate expiry alert. |
| April 2 | I disabled the `gw-auth` certificate renewal job to move the gateway to a new cluster. |
| April 29 | The expiry alert fired 7 days before expiry and posted to the archived channel. |
| May 3 | The expiry alert fired 3 days before expiry and posted to the archived channel. |
| May 5 | The expiry alert fired 1 day before expiry and posted to the archived channel. |
| May 6, 09:00 | The `gw-auth` certificate expired and mobile logins started failing. |
| May 6, 11:40 | The on-call engineer found the expired certificate in client error logs. |
| May 6, 12:05 | I renewed the certificate manually. |
| May 6, 12:12 | Mobile logins recovered. |
| May 6 | I re-enabled the certificate renewal job. |

## Root cause

The certificate expiry on May 6 triggered the outage. The latent cause was that certificate renewal depended on a job that a cluster migration could leave disabled without anyone noticing. I disabled the job on April 2 as part of the move. The cluster migration runbook had no step that lists disabled jobs before sign-off, so the renewal job stayed off for the 34 days until the certificate expired.

The expiry alert was the only remaining guard, and it fired on schedule at 7, 3, and 1 days before expiry. Each alert went to the archived Slack channel, where nobody saw it, so the fault stayed hidden until the certificate expired. This RCA has not established who archived the channel.

Slow detection was a second cause. Failures started at 09:00 UTC. The on-call engineer identified the expired certificate at 11:40 UTC, 2 hours 40 minutes later, by reading client error logs because no alert paged anyone. Once the on-call engineer found the cause, recovery took 32 minutes: I renewed the certificate at 12:05 UTC and logins recovered by 12:12 UTC.

## Corrective actions

| Action | Owner | Due | Status |
| --- | --- | --- | --- |
| Re-enable the `gw-auth` certificate renewal job. | Author | May 6 | Done |
| Move the certificate expiry alert from Slack to the paging system. | SRE | May 20 | Open |
| Add a step to the cluster migration runbook that lists disabled jobs before sign-off. | Platform team | May 27 | Open |

The paging change fixes slow detection because the 7-day, 3-day, and 1-day alerts will page an on-call engineer instead of posting to a channel. The runbook check fixes the latent cause by showing every disabled job to the people who sign off on a migration.
