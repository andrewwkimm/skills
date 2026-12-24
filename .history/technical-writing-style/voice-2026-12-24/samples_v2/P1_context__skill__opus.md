# Move the `sched-01` cron jobs to the workflow service

Each reboot of `sched-01` skips any of its 140 scheduled jobs that come due while it is down, and a job that fails pages nobody. We propose moving the jobs to the managed workflow service the data pipeline team already uses, in three weekly waves starting April 7. We need approval before the first wave.

If the service turns out worse for a job, that job goes back to cron. The platform team removes a crontab entry only after its job has run in both places for a cycle and the outputs match, and `sched-01` stays up through the last wave. The pipeline team has been on the service for about a year; the only complaint Raj has heard is that the UI is slow.

Cron here has no retries. A failed or skipped run waits for the job's next scheduled time, and the failure lands in a log file on the VM where it pages nobody. Host maintenance rebooted `sched-01` three times last quarter, skipping every job that came due during each reboot:

| Reboot | Runs skipped |
| --- | --- |
| Jan 14 | 11 |
| Feb 2 | 7 |
| Mar 19 | 16 |

Two of those were the 06:00 UTC invoice export. Maria in finance ran it by hand both times and has asked me whether it will happen again. I pulled these counts out of the cron log by hand, because nothing else records skipped runs.

The workflow service runs each job on its schedule across zones, so rebooting one host no longer drops runs. It also retries a failed job up to 3 times with backoff before paging the owning team. The VM costs $310 a month. The service bills per run and would come to roughly $150 to $190 a month at last month's run count (my estimate from the vendor's pricing page). Retries will change that number. We have not measured how often they fire.

## Rollout

The platform team moves the jobs by owning team, one wave per week:

| Wave | Team | Jobs | Starts |
| --- | --- | --- | --- |
| 1 | Billing | 31 | April 7 |
| 2 | Reporting | 64 | April 14 |
| 3 | All other teams | 45 | April 21 |

Each job runs on cron and the service side by side for one cycle before its crontab entry comes out.

We do not yet know whether the nine jobs that write to local disk on `sched-01` can move as they are. The platform team will check each one before its wave. Shutting the VM down after the last wave would put it around April 28, but that date depends on those nine jobs. I'd rather not commit to it until each one has a way off the local disk.
