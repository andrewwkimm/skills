# Move the scheduled jobs from sched-01 to the workflow service

Our 140 scheduled jobs run from crontab on one VM, `sched-01`, with no retries and no alerting, so each host reboot skips every run due during it. We propose moving the jobs to the managed workflow service the pipeline team already uses, in three weekly waves starting April 7, and ask the engineering manager to approve the migration.

## If the workflow service turns out worse

Each job runs on both `sched-01` and the workflow service for one cycle. The platform team removes a job's crontab entry only after the two outputs match. Because `sched-01` stays up until the last wave finishes, the platform team can return any job that misbehaves on the new service to cron by restoring its crontab entry. The pipeline team has run its data pipelines on the service for about a year, and the only complaint raised in #platform is a slow UI.

## Why move

Host maintenance rebooted `sched-01` three times last quarter. Each reboot skipped every job due while the VM was down, and those jobs waited for their next scheduled run.

| Reboot | Skipped runs |
| --- | --- |
| Jan 14 | 11 |
| Feb 2 | 7 |
| Mar 19 | 16 |

Two of the skipped runs were the 06:00 UTC invoice export, which finance ran by hand both times. Nobody was paged for any of them because cron failures appear only in a log file on the VM. I counted the skipped runs by reading that log by hand, since no other system records them.

The workflow service fixes each of these gaps:

- It schedules jobs across zones, so maintenance on one host no longer stops every job at once.
- It retries a failed job up to 3 times with backoff, where today the job waits a full cycle for its next run.
- It pages the owning team after the last retry, so a failure no longer goes unseen until someone reads the VM's log.

The VM costs $310 a month. The workflow service bills per run, and my rough estimate at the current run count is $150–190 a month, based on the vendor's pricing page and last month's run count. The real number depends on how many retries fire.

## Rollout

The platform team moves the jobs in waves grouped by owning team:

| Week of | Owning team | Jobs |
| --- | --- | --- |
| April 7 | Billing | 31 |
| April 14 | Reporting | 64 |
| April 21 | All other teams | 45 |

We plan to shut down `sched-01` around April 28, but that date depends on 9 jobs that write to the VM's local disk. We do not yet know whether those jobs can move as is. The platform team will check each one before its wave, and any job that cannot move stays on `sched-01` until it has somewhere else to write, which holds the shutdown until the last of them has moved.
