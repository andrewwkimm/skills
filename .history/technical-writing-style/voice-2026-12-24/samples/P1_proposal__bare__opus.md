# Proposal: Move scheduled jobs from `sched-01` to the managed workflow service

**Status:** Awaiting approval
**Audience:** Platform team; engineering manager (infra approval)
**Decision requested:** Approve moving all 140 cron jobs off `sched-01` and shutting the VM down around April 28.

## Summary

All 140 of our scheduled jobs run from crontab on one VM, `sched-01`. When that VM reboots, every job due during the reboot is skipped. Failed jobs are not retried, and nobody is paged. We propose moving the jobs to the managed workflow service the company already uses for data pipelines. The service runs schedules across zones, retries failed jobs, and pages the owning team. It is also expected to cost less than the VM.

## Problem

- **Reboots skip jobs.** `sched-01` rebooted for host maintenance three times last quarter: on Jan 14, Feb 2 and Mar 19. These reboots skipped 11, 7 and 16 runs, 34 in total. Two of the skipped runs were the 06:00 UTC invoice export, and finance had to run it by hand both times.
- **No retries.** A failed job waits for its next scheduled run.
- **Failures go unnoticed.** Nobody is paged when a job fails. Failures are written only to a log file on the VM.

## Proposed change

We will move the jobs to the managed workflow service, which:

- runs jobs on a schedule across zones, so maintenance on a single host no longer skips runs;
- retries a failed job up to 3 times with backoff;
- pages the owning team after the last retry fails.

Teams already run data pipelines on this service, so we don't need to adopt or operate a new system.

## Cost

| | Monthly cost |
|---|---|
| `sched-01` VM (current) | $310 |
| Workflow service (estimated) | $150–$190 |

The workflow service bills per run. The estimate is based on the vendor's pricing page and last month's run count. If the number of runs grows, the cost will grow with it.

## Rollout

Jobs move in three waves grouped by owning team, one wave per week:

| Wave | Start | Team | Jobs |
|---|---|---|---|
| 1 | April 7 | Billing | 31 |
| 2 | April 14 | Reporting | 64 |
| 3 | April 21 | Remaining teams | 45 |

Each job runs in both places for one cycle. We compare the outputs of the two runs before removing the job's crontab entry. If the outputs differ, the cron entry stays in place, so the job keeps running as it does today until the difference is fixed. Billing goes first because the invoice export has caused the most visible failures. We will shut down `sched-01` after the last wave, around April 28.

## Open question: jobs that write to local disk

Nine jobs write to the VM's local disk, and we don't yet know whether they can move without changes. The platform team needs to review each one before its wave. For any job that needs a change, such as writing to shared storage instead, the change will be made and tested during the dual-run cycle. The April 28 shutdown depends on all nine being resolved. If any are still open, `sched-01` keeps running only those jobs until they are, and we will report the new shutdown date.

## Recommendation

Approve the migration. It fixes the three causes of missed and silent failures: a single host, no retries and no alerting. It also cuts the monthly cost by an estimated $120–$160, and the dual-run check before each cutover keeps the risk low.
