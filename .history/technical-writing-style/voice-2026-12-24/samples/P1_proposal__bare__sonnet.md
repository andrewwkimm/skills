# Proposal: Move 140 scheduled jobs from `sched-01` cron to the managed workflow service

## Summary

We propose moving all 140 scheduled jobs from the crontab on `sched-01` to the managed workflow service we already use for data pipelines. The move would take three weekly waves starting April 7, and we would shut down `sched-01` around April 28. The service retries failed jobs and pages the owning team after the last retry, and it runs across zones. We estimate it will cost $150 to $190 a month, against $310 for the VM. We are asking the engineering manager to approve the migration.

## Problem

All 140 jobs run from one crontab on one VM. Cron does not retry, so a failed job waits for its next scheduled run. Nobody is paged when a job fails. Failures appear only in a log file on the VM.

The single VM has already cost us runs. `sched-01` rebooted for host maintenance three times last quarter, and every job due during a reboot was skipped:

| Date | Skipped runs |
|---|---|
| Jan 14 | 11 |
| Feb 2 | 7 |
| Mar 19 | 16 |

Two of the 34 skipped runs were the 06:00 UTC invoice export. Finance had to run it by hand both times.

## The change

Each job becomes a scheduled job in the workflow service. The service gives us three things cron does not:

- **Cross-zone scheduling.** A single host reboot no longer skips runs.
- **Retries.** A failed job is retried up to 3 times with backoff.
- **Paging.** After the last retry fails, the owning team is paged.

**Cost.** The VM costs $310 a month. The service is billed per run. Using the vendor's pricing page and last month's run count, we estimate $150 to $190 a month. That is a saving of $120 to $160 a month. The estimate depends on run count staying near its current level.

## Rollout

We will migrate by owning team, one wave per week:

| Wave | Start | Team | Jobs |
|---|---|---|---|
| 1 | April 7 | Billing | 31 |
| 2 | Week of April 14 | Reporting | 64 |
| 3 | Week of April 21 | Everyone else | 45 |

Billing goes first because it owns the invoice export, so it benefits most from retries and paging.

Each job runs in both places for one cycle. We compare the outputs before removing its crontab entry. A job that does not match stays on cron until we fix it. We will shut down `sched-01` after the last wave, around April 28.

## Open question

Nine jobs write to the VM's local disk, and we don't yet know whether they can move as they are. The platform team will check each one before its wave. A job that needs a code change, such as writing to shared storage, will move in a later wave. If so, `sched-01` shuts down later than April 28 and we pay the VM cost until then.

## Why this approach

The migration fixes the failures we have seen, which are skipped runs and silent failures. It also costs less than what we run today. Running both systems for one cycle per job limits the risk, because cron stays in place until the outputs match.

**Decision requested:** approve the migration to start with wave 1 on April 7.
