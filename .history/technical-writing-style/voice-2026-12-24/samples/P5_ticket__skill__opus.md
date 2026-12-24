**Search results sorted by "last updated" show some records twice and skip others when paging**

A customer reported in the support ticket that paging through search results sorted by "last updated" showed some records on more than one page and never showed others.

`search/service.py:88` sorts by `updated_at` only. Bulk imports give many records the same `updated_at` to the second, and the database returns tied rows in no fixed order. Offset pagination can therefore return a record on two pages and skip another. I reproduced this locally with 500 records sharing one timestamp and a page size of 50, and the 10 pages held 37 duplicates.

The suggested fix is to add `id` as a secondary sort key so the order is stable. The `created_at` and `name` sort options also sort on a single column and should get the same tiebreaker.

**Acceptance criteria**

- Sorting by `updated_at`, `created_at`, or `name` uses `id` as the secondary sort key.
- For each of the three sort options, paging through 500 records that share one sort value with a page size of 50 returns every record exactly once across the 10 pages.
- An automated test covers the case above for each sort option.
