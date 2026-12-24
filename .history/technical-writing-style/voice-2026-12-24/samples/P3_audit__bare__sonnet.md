## 3. Log storage has no lifecycle policy

**Finding.** The `app-logs` bucket has no lifecycle policy. Nothing has been deleted since the bucket was created in 2021. It now holds 62 TB and costs $1,430 a month, which is 38% of the team's storage bill. 71% of the bytes are in objects older than 180 days.

Most of that data is not read. In 90 days of access logs, 0.4% of reads touched objects older than 30 days. All of those reads came from one quarterly compliance query. Almost all of the older data is paying hot-tier prices for storage that nobody accesses.

One constraint limits what we can delete. Audit logs under the `audit/` prefix (2.1 TB) must be kept for 7 years under the company retention policy.

**Fix.** I propose a lifecycle policy with three rules:

1. Move all objects to the cold tier after 30 days.
2. Delete objects after 400 days.
3. Exclude the `audit/` prefix from deletion. Audit objects still move to the cold tier after 30 days, but they are never deleted by this policy.

**Expected effect.** Based on the provider's price sheet, the policy would save $900 to $1,050 a month. That is roughly 63% to 73% of the bucket's current cost. The range depends on retrieval charges. The quarterly compliance query reads cold objects, so each run will incur retrieval fees that the bucket does not pay today.

**What the team should know before agreeing.**

- When the policy is first applied, it will delete every existing object outside `audit/` that is already older than 400 days. This cannot be undone. Please tell me if any team needs data older than that, outside `audit/`.
- The policy file will go in `infra/storage/app-logs.tf`. The provider applies lifecycle policies within 48 hours of the change.

**Requested action.** Please agree to this lifecycle change. Once you do, I will raise a PR against `infra/storage/app-logs.tf` for review.

*Source: storage inventory report and 90 days of access logs, pulled June 2.*
