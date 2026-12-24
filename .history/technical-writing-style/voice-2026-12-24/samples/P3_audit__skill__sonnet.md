## 3. Log storage has no lifecycle policy

The `app-logs` bucket has no lifecycle policy, so every object written since 2021 is still stored at full price. I plan to raise a PR that moves objects to the cold tier after 30 days and deletes them after 400, which saves an estimated $900 to $1,050 a month. This section asks the infrastructure team to agree to that change.

I used the storage inventory report and 90 days of access logs, both pulled June 2. The bucket holds 62 TB and costs $1,430 a month, which is 38% of the team's storage bill. Nothing has been deleted since the bucket was created, and 71% of its bytes are objects older than 180 days.

Almost none of those old bytes are read. In the 90 days of logs, 0.4% of reads touched objects older than 30 days, and all of those reads came from one quarterly compliance query.

One prefix limits the deletion rule. The 2.1 TB under `audit/` must be kept for 7 years under the company retention policy, so a bucket-wide delete after 400 days would break it. The proposed policy therefore has two rules:

1. Move every object to the cold tier after 30 days, including `audit/`.
2. Delete every object after 400 days, except those under `audit/`.

The saving comes from the provider's price sheet, not from billing data. The range depends on retrieval charges, because the quarterly compliance query will read cold objects. The logs cover 90 days, so they say nothing about reads that happen less often than once a quarter. I also have not confirmed that the compliance query never needs data older than 400 days. The compliance owners can settle that before the PR merges.

The policy goes in `infra/storage/app-logs.tf`, and the provider applies it within 48 hours. The first application deletes every non-`audit/` object older than 400 days in one pass, since the bucket has never been cleaned.

I will open the PR after the infrastructure team agrees to the two rules above.
