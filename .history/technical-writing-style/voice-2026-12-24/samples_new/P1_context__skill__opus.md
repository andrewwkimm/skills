# Move the sched-01 cron jobs to the workflow service

The 140 scheduled jobs on `sched-01` lose every run that falls due during a reboot, and they fail without paging anyone. We propose moving them to the managed workflow service the data pipeline team already uses, in three weekly waves starting April 7. The migration needs approval before April 7 to start on that date.

## If the workflow service is worse

A job keeps its crontab entry until it has run once in both places with matching outputs (and `sched-01` stays up until the last wave is done). Any job that misbehaves on the workflow service goes back to cron when we restore that entry. The pipeline team has run on the service for about a year; the only complaint we've heard from them is that its UI is slow.

## Why move

Cron on `sched-01` has no retries. A failed job waits for its next scheduled run. In each of last quarter's three host maintenance reboots, every job due while the VM was down was skipped:

| Reboot | Runs skipped |
| --- | --- |
| Jan 14 | 11 |
| Feb 2 | 7 |
| Mar 19 | 16 |

Two of those skipped runs were the 06:00 UTC invoice export. Maria in finance ran it by hand both times and then asked me directly whether it will happen again. Failures page nobody and show up only in a log file on the VM. Nothing else records them, so I pulled these counts out of the cron log by hand.

Because the workflow service runs each job on its schedule across zones, a reboot of one host no longer skips a run. When a job fails, the service retries it up to 3 times with backoff and pages the owning team after the last retry.

The VM costs $310 a month. I estimate the workflow service at $150 to $190 a month from the vendor's pricing page and last month's run count. Treat that number as rough: the service bills per run, and the real figure depends on how many retries fire.

Adding retries and alerting to cron would fix the silent failures without a migration. The jobs would still share one VM, though, and would still lose runs whenever it restarts.

## Rollout

| Wave | Owning team | Jobs | Week of |
| --- | --- | --- | --- |
| 1 | Billing | 31 | April 7 |
| 2 | Reporting | 64 | April 14 |
| 3 | Remaining teams | 45 | April 21 |

In each wave, every job runs in both places for one cycle. We compare the outputs before removing its crontab entry.

## Open question: the 9 local-disk jobs

Nine jobs write to the local disk on `sched-01`, and we don't yet know whether they can move as is. The platform team needs to check each one before its wave. The shutdown date depends on what that check finds. If all nine move cleanly, `sched-01` goes off around April 28. I'd rather not commit to that date until the check is done.
