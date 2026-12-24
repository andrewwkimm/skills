# Search results sorted by "last updated" repeat some records and skip others across pages

The support ticket reports that paging through search results sorted by "last updated" shows some records twice and never shows others. `search/service.py:88` sorts by `updated_at` alone. Because bulk imports give many records the same `updated_at` to the second, large groups of records end up tied on the sort key. The database returns tied rows in no fixed order, which means two offset queries can order the same ties in different ways: a record can land on two pages while another lands on none.

I reproduced it on my machine with 500 records that share one timestamp. Paging through them 50 at a time returned 37 duplicates across the 10 pages.

Adding `id` as a secondary sort key at `search/service.py:88` would give tied rows the same order on every query. The `created_at` and `name` sort options have the same pattern and should get the same tiebreaker.

## Acceptance criteria

- Sorting by `updated_at`, `created_at`, or `name` breaks ties by `id`.
- The 500-record case above returns each record once across its 10 pages, with none missing.
- A test pages through records with tied values for each of the three sort options and fails on any duplicate or missing record.
