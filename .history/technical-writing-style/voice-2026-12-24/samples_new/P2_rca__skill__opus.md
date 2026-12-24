# RCA: Mobile login failures on May 6 caused by an expired `gw-auth` certificate

## Executive summary

On May 6, 41% of mobile app login attempts failed from 09:00 to 12:12 UTC (3 hours 12 minutes) because the TLS certificate on the internal API gateway `gw-auth` expired. About 18,000 users saw a login error, and users opened 214 support tickets. Web logins go through a different gateway and kept working the whole time.

The certificate expired because I disabled its renewal job on April 2 while moving `gw-auth` to a new cluster, then never turned it back on after the move. The expiry alert fired three times before the certificate lapsed, but it posted to a Slack channel that had been archived since March. I re-enabled the renewal job on May 6. The two remaining corrective actions send the expiry alert to the paging system and add a disabled-jobs check to the cluster migration runbook. Both are due by May 27.

## Chronology

All times are UTC.

| When | Event |
| --- | --- |
| April 2 | I disabled the `gw-auth` certificate renewal job while moving the gateway to a new cluster. |
| April 29, May 3, May 5 | The expiry alert fired at 7, 3, and 1 days before expiry and posted each time to the archived Slack channel. |
| May 6, 09:00 | The `gw-auth` certificate expired and mobile logins started failing. |
| May 6, 11:40 | The on-call engineer found the expired certificate in client error logs. |
| May 6, 12:05 | I renewed the certificate by hand. |
| May 6, 12:12 | Mobile logins recovered. |
| May 6 | I re-enabled the renewal job. |

## Root cause

The trigger was the certificate expiring at 09:00 on May 6. The latent cause was the renewal job I turned off on April 2. I meant to re-enable it once the move finished, and the migration had no step that would have caught it. Our cluster migration runbook has no check for jobs left disabled before sign-off, which meant the job stayed off for 34 days without anyone noticing.

The cause stayed hidden because a disabled renewal job produces no errors of its own. Nothing goes wrong until the certificate expires. The expiry alert was the one signal built to catch this, and it fired on schedule, but it went to a Slack channel that had been archived in March, where no one would see it.

Slow detection was a separate problem. The on-call engineer found the expired certificate at 11:40, 2 hours 40 minutes after it expired, by reading client error logs. After that, renewing the certificate and getting logins back took 32 minutes. Most of the outage was the time spent finding the cause.

## Corrective actions

| Action | Owner | Due | Status |
| --- | --- | --- | --- |
| Re-enable the `gw-auth` certificate renewal job. | Author | May 6 | Done |
| Move the certificate expiry alert from Slack to the paging system. | SRE | May 20 | Open |
| Add a step to the cluster migration runbook that lists disabled jobs before sign-off. | Platform team | May 27 | Open |

The paging change means the next expiry warning reaches the on-call engineer directly, so it can't sit unread in an archived channel. The runbook check covers the step I missed: whoever signs off a migration sees every job still disabled and has to deal with it before the migration closes. Neither action fixes slow detection when a certificate has already expired. We have not yet looked at whether a login failure-rate alert on `gw-auth` would have found this outage sooner than the client error logs did.
