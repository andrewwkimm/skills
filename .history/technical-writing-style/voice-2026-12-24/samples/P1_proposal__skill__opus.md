# Move the `sched-01` cron jobs to the managed workflow service

The 140 scheduled jobs on `sched-01` miss every run that falls during a reboot, and nobody hears about a failed job. We propose moving them to the managed workflow service that already runs the company's data pipelines, in three weekly waves starting April 7. After the last wave we shut down `sched-01`, about April 28. The first wave can start on April 7 if the engineering manager approves before then.

## Problem

All 140 jobs run from crontab on `sched-01`. Cron does not retry a failed job, so the job waits for its next scheduled run. Failures are written only to a log file on the VM, and nobody is paged.

`sched-01` rebooted for host maintenance three times last quarter. Each time, cron skipped every job that came due while the VM was down:

| Reboot date | Skipped runs |
| --- | --- |
| Jan 14 | 11 |
| Feb 2 | 7 |
| Mar 19 | 16 |

Two of the 34 skipped runs were the 06:00 UTC invoice export, which finance then ran by hand.

## The change

The workflow service runs jobs on a schedule across zones, so maintenance on one host does not skip a run. When a job fails, the service retries it up to 3 times with backoff and pages the owning team after the last retry. Failures then reach the team that owns the job, where today they sit in the log file on the VM.

The VM costs $310 a month. The service bills per run. Based on the vendor's pricing page and last month's run count, we estimate $150 to $190 a month, which saves $120 to $160 a month.

## Rollout

We move the jobs one owning team at a time, one wave per week:

| Wave | Starts | Owning team | Jobs |
| --- | --- | --- | --- |
| 1 | April 7 | Billing | 31 |
| 2 | April 14 | Reporting | 64 |
| 3 | April 21 | All other teams | 45 |

In each wave, every job runs on both cron and the workflow service for one cycle. We compare the two outputs and remove the crontab entry once they match. Billing goes first because it owns the invoice export, the job whose skipped runs finance had to redo by hand. We shut down `sched-01` after wave 3, about April 28.

## Open question

We have not yet confirmed that the 9 jobs that write to the VM's local disk can move without changes. The platform team will check each of those jobs before its wave. A job that cannot move as it is stays on cron until it is changed, and that could push the `sched-01` shutdown past April 28.

## Alternative considered

We could add retries and failure alerts to the existing crontab. That would deal with jobs that fail while the VM is up, with no migration. Every job would still stop whenever `sched-01` reboots, though, and all 34 skipped runs last quarter happened during reboots. Keeping the VM would also keep the $310 monthly cost.
