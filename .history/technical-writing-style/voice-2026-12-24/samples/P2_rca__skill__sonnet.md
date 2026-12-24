# RCA: `gw-auth` certificate expiry and login failures on May 6

## Executive summary

On May 6, the TLS certificate on the internal API gateway `gw-auth` expired at 09:00 UTC. From then until 12:12 UTC, a span of 3 hours 12 minutes, 41% of login attempts failed. About 18,000 users saw a login error and support opened 214 tickets. Mobile app logins call `gw-auth`. Web logins use a different gateway and were not affected.

I caused the expiry. On April 2 I disabled the certificate renewal job while moving the gateway to a new cluster, and I did not re-enable it afterward. The expiry alerts went to an archived Slack channel, so no alert reached a person. The on-call engineer found the expired certificate 2 hours 40 minutes after it expired. The renewal job is running again. SRE and the platform team own the other two corrective actions, due May 20 and May 27.

## Chronology

| Time (UTC) | Event |
| --- | --- |
| April 2 | I disabled the renewal job for the cluster move and planned to re-enable it afterward. |
| 7, 3, and 1 day before expiry | The expiry alert fired three times and posted to a Slack channel archived in March. |
| May 6, 09:00 | The certificate expired and mobile logins began failing. |
| May 6, 11:40 | The on-call engineer found the expired certificate in client error logs. |
| May 6, 12:05 | I renewed the certificate manually. |
| May 6, 12:12 | Logins recovered. |

## Root cause

The trigger was the certificate reaching its expiry time with no renewal behind it. Three gaps let that happen and go unnoticed.

First, I disabled the renewal job and held the plan to re-enable it only in my head. The cluster migration runbook had no step that lists disabled jobs before sign-off, so nothing checked my plan.

Second, the job's absence stayed hidden. With renewal off, nothing failed for the 34 days until the certificate expired, so no symptom pointed back to the job.

Third, detection was slow. The alert at 7, 3, and 1 day before expiry posted to a channel that nobody read, so none of the three alerts paged anyone. The first signal was login errors, and the on-call engineer needed 2 hours 40 minutes to trace them to the certificate. This delay produced most of the impact.

## Corrective actions

| Action | Owner | Due | What it prevents |
| --- | --- | --- | --- |
| Re-enable the renewal job | Me | Done May 6 | The certificate expiring again on `gw-auth` |
| Move the expiry alert to the paging system | SRE | May 20 | An expiry warning reaching a dead channel instead of a person |
| Add a runbook check that lists disabled jobs before sign-off | Platform team | May 27 | A job disabled for a migration staying off after the move |

Leadership is asked to accept these actions. I will report their status at the May 27 deadline.
