# Move the 140 cron jobs on sched-01 to the managed workflow service

We propose moving all 140 scheduled jobs from the crontab on `sched-01` to the managed workflow service we already use for data pipelines. The service retries failed jobs and pages the owning team, and it costs less than the VM. The rollout runs in three weekly waves starting April 7, so we need approval before then.

## Problem

`sched-01` is a single VM. Cron on it does not retry, so a failed job waits for its next scheduled run. Last quarter the host was rebooted for maintenance three times (Jan 14, Feb 2, Mar 19), and every job due during a reboot was skipped: 11, 7, and 16 runs, 34 in total. Two of the skipped runs were the 06:00 UTC invoice export, which finance then ran by hand.

Nobody is paged when a cron job fails. Failures appear only in a log file on the VM, so a failed job is found when someone reads that file or notices the missing output.

## The change

The workflow service runs jobs on a schedule across zones, so maintenance on one host should not skip runs. It retries a failed job up to 3 times with backoff and pages the owning team after the last retry. This covers both gaps above.

Adding retry wrappers and alerting to cron would also fix the failure handling without a migration. It would leave the reboot problem in place, because cron skips jobs while the VM is down, and we would own that code.

## Cost

The VM costs $310 a month. The service bills per run, and we estimate $150 to $190 a month from the vendor's pricing page and last month's run count. That is a saving of $120 to $160 a month. The estimate moves with the run count.

## Rollout

Waves go by owning team. Each job runs in both places for one cycle, and we compare the outputs before removing its crontab entry.

| Wave | Jobs | Start |
| --- | --- | --- |
| Billing | 31 | April 7 |
| Reporting | 64 | April 14 |
| Everything else | 45 | April 21 |

We shut down `sched-01` after the last wave, about April 28.

## Open question

Nine jobs write to the VM's local disk, and we do not yet know whether they can move as is. The platform team will check each one before the wave that contains it starts. If any cannot move without changes, `sched-01` stays up past April 28 until those jobs are fixed.

## Decision requested

Approve the migration so the billing wave can start on April 7.
