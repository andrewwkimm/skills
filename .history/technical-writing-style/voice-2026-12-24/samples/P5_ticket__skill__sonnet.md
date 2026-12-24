Paging through results sorted by "last updated" duplicates and skips records

**Context**

A customer reported that paging through search results sorted by "last updated" showed some records twice and skipped others (the support ticket).

**Problem**

`search/service.py:88` sorts by `updated_at` only. Bulk imports give many records the same `updated_at` to the second, and the database returns tied rows in no fixed order. Each page query is a separate offset query, so the order of tied rows can differ between pages. A record can then appear on two pages while another appears on none.

I reproduced this locally with 500 records sharing one timestamp and a page size of 50. Paging through all 10 pages returned 37 duplicates.

The other sort options, `created_at` and `name`, use the same single-key pattern and have the same defect. I did not reproduce those cases.

**Suggested approach**

Add `id` as a secondary sort key so the order is total and repeatable. Apply it to every sort option in `search/service.py`, including `created_at` and `name`, and keep the sort direction consistent between the primary key and `id`.

**Acceptance criteria**

- Every sort option in `search/service.py` (`updated_at`, `created_at`, `name`) orders by `id` as a tiebreaker after its primary key.
- A test creates 500 records with an identical `updated_at`, pages through them at size 50, and finds 500 distinct records with no duplicates and none missing.
- The same test passes for `created_at` and `name` with tied values.
- The test fails when the `id` tiebreaker is removed.
