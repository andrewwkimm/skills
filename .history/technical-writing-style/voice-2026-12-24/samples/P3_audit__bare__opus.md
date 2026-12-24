## 3. Log storage has no lifecycle policy

**Finding.** The `app-logs` bucket has no lifecycle policy. Nothing has been deleted since the bucket was created in 2021, and all objects stay in the standard tier however old they are. The bucket holds 62 TB and costs $1,430 a month, which is 38% of the team's storage bill.

**Evidence.** These figures come from the storage inventory report and 90 days of access logs, both pulled on June 2.

- 71% of the bytes in the bucket are objects older than 180 days.
- Only 0.4% of reads touched objects older than 30 days. All of those reads came from one quarterly compliance query.
- Audit logs under the `audit/` prefix (2.1 TB) must be kept for 7 years under the company retention policy.

Almost all of the bucket's cost goes to data that nothing reads. The current setup doesn't break the retention policy, but no control stops anyone from deleting audit logs early. Retention for `audit/` holds only because nothing is ever deleted.

**Recommendation.** Add a lifecycle policy to `app-logs` with these rules:

1. Move all objects to the cold tier after 30 days.
2. Delete objects after 400 days.
3. Exclude the `audit/` prefix from deletion. Objects under `audit/` still move to the cold tier after 30 days.

The policy goes in `infra/storage/app-logs.tf`. The provider applies it within 48 hours of merge.

**Expected impact.** Based on the provider's price sheet, the estimated saving is $900 to $1,050 a month. The range depends on retrieval charges for the quarterly compliance query, which will read from the cold tier once the policy is in place. The query will keep working, but it may run slower and will incur those retrieval charges.

**Risk to confirm before merge.** Deletion can't be undone. The access logs show what the compliance query read over the last 90 days, but not how far back it can reach. Before the policy is applied, the query's owner should confirm that it never needs objects older than 400 days. If it does, the deletion threshold should be raised to match.

**Action requested.** Infrastructure team: please agree to the policy above, or propose different thresholds. Once you agree, the author will raise the PR against `infra/storage/app-logs.tf` for your review.
