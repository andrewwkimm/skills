# Move the `sched-01` cron jobs to the managed workflow service

The 140 scheduled jobs on `sched-01` stop running whenever the VM goes down, and nobody is paged when one fails. We propose moving them to the managed workflow service that already runs the company's data pipelines. The move would happen in three weekly waves starting April 7, and we would shut down `sched-01` around April 28. We need approval before April 7 to start the first wave on schedule.

## The problem

Every job runs from one crontab on one VM, with no retries: a failed job waits for its next scheduled run. Host maintenance rebooted `sched-01` three times last quarter, and each reboot skipped every job that came due while the VM was down. That was 11 runs on January 14, 7 on February 2, and 16 on March 19. Two of those 34 skipped runs were the 06:00 UTC invoice export, which finance then ran by hand. Failures between reboots also go unnoticed, because they land only in a log file on the VM and page nobody.

## What changes

The workflow service runs scheduled jobs across zones, which means a maintenance reboot of one host no longer skips a run. It retries a failed job up to 3 times with backoff, where cron leaves the job idle until its next slot. After the last retry it pages the owning team, and that team finds out about the failure that day instead of by reading a log on `sched-01`.

The VM costs $310 a month. The service bills per run, and based on the vendor's pricing page and last month's run count it would cost $150 to $190 a month, about $120 to $160 less than the VM.

We could instead add retries and alerting to the crontab on `sched-01`. That would fix the silent failures without a migration. Every job would still depend on one host, though, and the next maintenance reboot would skip runs the same way the last three did.

## Rollout

We move jobs in waves grouped by owning team, one wave per week:

| Wave | Owning team | Jobs | Week starting |
| --- | --- | --- | --- |
| 1 | Billing | 31 | April 7 |
| 2 | Reporting | 64 | April 14 |
| 3 | All other teams | 45 | April 21 |

Each job runs on both `sched-01` and the service for one cycle. We compare the two outputs before we remove the job's crontab entry. After the third wave clears, we shut down `sched-01`, around April 28.

## Open question

Nine jobs write to the VM's local disk, and we do not yet know whether they can move as is. The platform team will check each of the nine before its wave. Any job that needs changes stays on `sched-01` until the changes are made, and that could push the shutdown past April 28.
