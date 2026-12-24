# Move the 140 cron jobs from `sched-01` to the managed workflow service

We propose moving all 140 scheduled jobs from the crontab on `sched-01` to the managed workflow service the data pipelines already use, and ask the platform team and engineering manager to approve it. The VM skips every job due while it is down and never retries a failed job. Nobody is paged when a job fails. If the service turns out worse, each job keeps its crontab entry until its outputs have matched, and `sched-01` stays up until the last wave is done.

## The problem

`sched-01` rebooted for host maintenance three times last quarter, and each reboot skipped every job due during it.

| Date | Skipped runs |
| --- | --- |
| Jan 14 | 11 |
| Feb 2 | 7 |
| Mar 19 | 16 |

Two of the 34 skipped runs were the 06:00 UTC invoice export, and finance ran it by hand both times. I counted the skipped runs by hand from the cron log, because nothing else records them.

A failed job waits for its next scheduled run, and failures appear only in a log file on the VM. A job can therefore fail for days before its owner finds out.

## The change

The workflow service runs jobs on a schedule across zones, so a single host's maintenance does not skip them. It retries a failed job up to 3 times with backoff and pages the owning team after the last retry. The pipeline team has used it for about a year, and the one complaint reported to us is a slow UI.

This does not rule out a future outage of the service itself. It removes the single VM as the point of failure and gives each failure an owner who is paged.

## Cost

The VM costs $310 a month. The service bills per run, and I estimate $150 to $190 a month from the vendor's pricing page and last month's run count. This is a rough figure, because the bill rises with the number of retries that fire. Both systems run during the migration, so savings of $120 to $160 a month start only after `sched-01` is shut down.

## Rollout

Each job runs in both places for one cycle. We compare the outputs before removing the crontab entry. A job whose outputs differ stays on `sched-01`.

| Wave | Owning team | Jobs | Starts |
| --- | --- | --- | --- |
| 1 | Billing | 31 | April 7 |
| 2 | Reporting | 64 | April 14 |
| 3 | Everything else | 45 | April 21 |

Nine of the 140 jobs write to the VM's local disk, and we do not yet know whether they can move as is. The platform team will check each one before the wave that contains it begins. We plan to shut down `sched-01` around April 28, but that date holds only if all nine move cleanly. If any cannot, the VM stays up until that job has a fix, and we will report the new date.

## Decision requested

Approve the migration so that wave 1 can start on April 7.
