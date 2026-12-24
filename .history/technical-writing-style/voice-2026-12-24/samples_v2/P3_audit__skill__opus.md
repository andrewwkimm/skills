## 3. Log storage has no lifecycle policy

The `app-logs` bucket has no lifecycle policy and has kept every object written to it since its creation in 2021. The bucket holds 62 TB and, at $1,430 a month, accounts for 38% of the team's storage bill.

I pulled the storage inventory report and 90 days of access logs on June 2. Most of what the bucket stores is old and almost never read: 71% of the bytes sit in objects past 180 days of age, while only 0.4% of reads in the 90 days touched anything older than 30 days. One quarterly compliance query made all of those reads. Because the logs cover a single quarter, a job that runs less often than that (a yearly report, for example) would not show up in them.

Audit logs need different handling. The `audit/` prefix holds 2.1 TB that the company retention policy requires us to keep for 7 years.

I plan to add a lifecycle policy to `infra/storage/app-logs.tf` with these rules:

- The provider moves every object to the cold tier once it is 30 days old.
- The provider deletes objects at 400 days.
- The delete rule excludes `audit/`, whose objects still go cold at 30 days and stay for the full 7 years.

Using the provider's price sheet, I estimate the policy saves $900 to $1,050 a month. Where it lands in that range depends on what the provider charges for retrieval when the compliance query reads cold objects each quarter. I have not checked how far back that query reads. If it turns out to need data older than 400 days, the delete age has to go up before the PR merges, and the query's owner can answer that faster than another pass through the access logs.

I need the infrastructure team to agree to these three rules before I raise the PR. Once it merges, the provider applies the policy within 48 hours.
