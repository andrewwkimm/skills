## 3. Log storage has no lifecycle policy

The `app-logs` bucket has no lifecycle policy, so it has kept every object written since its creation in 2021. It holds 62 TB and costs $1,430 a month, which is 38% of the team's storage bill. I plan to add a policy that moves old logs to cheaper storage and later deletes them. Before I raise that PR, I need the infrastructure team to agree to the change.

I took the size and cost from the storage inventory report and the read pattern from 90 days of access logs, both pulled on June 2. Most of the stored bytes are old, and reads of them are rare. Objects older than 180 days make up 71% of the bytes in the bucket. Of all reads in the 90-day window, 0.4% touched objects older than 30 days, and every one of those reads came from the quarterly compliance query. The logs cover one quarter, so they cannot show a job that reads the bucket less often than that.

The proposed policy has three rules:

1. The provider moves every object, including those under `audit/`, to the cold tier 30 days after creation.
2. The provider deletes objects 400 days after creation.
3. The delete rule excludes the `audit/` prefix (2.1 TB), because the company retention policy requires us to keep audit logs for 7 years.

From the provider's price sheet, I estimate the policy saves $900 to $1,050 a month. The range depends on retrieval charges for the quarterly compliance query, which will read objects that the policy has moved to cold storage.

I have not checked how far back the compliance query reads. If it needs objects outside `audit/` that are older than 400 days, the delete rule would break it. Confirming the query's date range before the PR merges would settle this. The first run of the policy also deletes every object outside `audit/` that has passed 400 days.

The policy goes in `infra/storage/app-logs.tf`, and the provider applies it within 48 hours of the change. I will raise the PR once the infrastructure team agrees to the change.
