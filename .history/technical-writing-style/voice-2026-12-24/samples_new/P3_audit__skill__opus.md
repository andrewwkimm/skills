## 3. Log storage has no lifecycle policy

The `app-logs` bucket has no lifecycle policy. Nothing in it has been deleted since the bucket was created in 2021, and it now holds 62 TB and costs $1,430 a month, which is 38% of the team's storage bill. I'll raise the policy below as a PR to `infra/storage/app-logs.tf` and need the infrastructure team's agreement before it merges.

On June 2 I pulled the storage inventory report and the last 90 days of the bucket's access logs. Objects older than 180 days make up 71% of the bytes. Of all reads in those 90 days, 0.4% touched anything older than 30 days, and every one of those reads came from a single quarterly compliance query. A 90-day window holds one run of a quarterly job; it can't show a reader that runs less often than that.

The proposed policy has three rules:

- Every object moves to the cold tier at 30 days old, including objects under `audit/`.
- Objects outside `audit/` are deleted at 400 days old.
- The policy never deletes anything under `audit/` (2.1 TB), which the company retention policy requires us to keep for 7 years.

From the provider's price sheet I estimate a saving of $900 to $1,050 a month. Retrieval charges set the width of that range, because the compliance query will be reading cold objects and the provider charges for each of those reads.

The provider applies a new policy within 48 hours of the merge. Its first pass will delete everything outside `audit/` that is more than 400 days old. I haven't checked how far back the compliance query reads. Before opening the PR I'll read the query's date range, and if it reaches further back than 400 days I'll lengthen the delete window to cover it, which trims the saving but leaves the cold-tier move and the `audit/` exclusion as they are.
