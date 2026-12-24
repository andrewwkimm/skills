# Move the sched-01 cron jobs to the managed workflow service

The 140 scheduled jobs on `sched-01` have no retries, and nobody is paged when one fails. Three host reboots last quarter skipped 34 of their runs. We propose moving all 140 jobs to the managed workflow service that already runs the company's data pipelines. The move would happen in three weekly waves starting April 7, and we would shut `sched-01` down about April 28. We need the engineering manager's approval before the first wave.

## The problem

Every job runs from crontab on one VM. A job that fails waits for its next scheduled run. Nobody is paged; the only record of the failure is a log file on `sched-01`. When the VM is down for host maintenance, every job due in that window is skipped. That happened three times last quarter:

| Reboot | Runs skipped |
| --- | --- |
| Jan 14 | 11 |
| Feb 2 | 7 |
| Mar 19 | 16 |

Two of those skipped runs were the 06:00 UTC invoice export, which finance then ran by hand.

## The changes and why

The workflow service runs jobs on their schedules across zones, so maintenance on one host no longer causes missed runs. It retries a failed job up to 3 times with backoff. After the last retry, it pages the owning team. Today a team learns of a failure only if someone opens the log on the VM.

The service also costs less than the VM. `sched-01` costs $310 a month, and the service bills per run. Based on the vendor's pricing page and last month's run count, we estimate $150 to $190 a month. That figure will change with the number of runs.

## Rollout

We will move the jobs in three waves by owning team, one wave per week:

| Wave | Week of | Owning team | Jobs |
| --- | --- | --- | --- |
| 1 | April 7 | Billing | 31 |
| 2 | April 14 | Reporting | 64 |
| 3 | April 21 | All other teams | 45 |

For one cycle, each job runs both from crontab and in the workflow service. We compare the two outputs before removing the crontab entry. That way, if a job behaves differently in the new service, we see it while cron still produces the output people rely on. After the last crontab entry from wave 3 is removed, we shut `sched-01` down.

We do not know yet whether the nine jobs that write to the VM's local disk can move as they are. The platform team needs to check each of the nine before its wave. Until those checks are done, April 28 is an estimate for the shutdown, not a date we can commit to.
