# RCA: Mobile login failures caused by expired `gw-auth` certificate, May 6

## Executive summary

On May 6, from 09:00 to 12:12 UTC (3 hours 12 minutes), 41% of login attempts failed. The TLS certificate on the internal API gateway `gw-auth` expired, and mobile app logins go through `gw-auth`. Web logins use a different gateway and were not affected.

About 18,000 users saw a login error, and customers opened 214 support tickets.

The certificate expired because I disabled its automatic renewal job on April 2, while moving the gateway to a new cluster. I didn't turn it back on after the move. The expiry alert fired three times before the certificate expired, but it went to a Slack channel that had been archived in March, so nobody saw it.

Renewal is running again. Two more corrective actions are due by May 27. Together, they make sure that an expiring certificate pages a person, and that a migration can't be signed off while jobs are still disabled.

## Chronology (UTC)

| Date / time | Event |
|---|---|
| April 2 | I disable the `gw-auth` renewal job to migrate the gateway to a new cluster. The migration completes, but I don't re-enable the job. |
| April 29 | Expiry alert fires at 7 days. It goes to the archived Slack channel and nobody sees it. |
| May 3 | Expiry alert fires at 3 days. Nobody sees it. |
| May 5 | Expiry alert fires at 1 day. Nobody sees it. |
| May 6, 09:00 | The certificate expires, and mobile logins through `gw-auth` start failing. |
| May 6, 11:40 | The on-call engineer finds the expired certificate in client error logs. |
| May 6, 12:05 | I renew the certificate manually. |
| May 6, 12:12 | Login success rates are back to normal. |

## Root cause

**Primary cause:** I disabled the renewal job during the cluster migration and didn't re-enable it. Re-enabling it was a step I meant to do but never wrote down, and nothing in the migration process checked for it. Nobody noticed the job was off until the certificate ran out.

**Contributing cause: the alert went nowhere.** The expiry alert worked as designed and gave us a week of warning. But it was routed to a Slack channel that had been archived in March, and no one updated the routing at the time. Three warnings went unseen.

**Contributing cause: slow detection.** There was no signal pointing at the certificate, so it took 2 hours 40 minutes to identify the problem. The on-call engineer found it by working back from client error logs. Once we knew the cause, the fix took 32 minutes.

Any one of these safeguards could have prevented the outage or caught it early. None of them depended on a person remembering a step, and all three failed together.

## Corrective actions

| Action | Owner | Due | Status |
|---|---|---|---|
| Re-enable the `gw-auth` certificate renewal job | Author | May 6 | Done |
| Move the certificate expiry alert from Slack to the paging system | SRE | May 20 | Open |
| Add a step to the cluster migration runbook that lists all disabled jobs before sign-off | Platform team | May 27 | Open |

The first action fixes the immediate gap. The second makes sure that a future expiry warning reaches an on-call person, not a channel. The third closes the process gap that let a temporary change become permanent.

We ask leadership to accept these actions and their owners. Support leads can tell affected users that the problem is fixed and that the safeguards above are being put in place to prevent it from happening again.
