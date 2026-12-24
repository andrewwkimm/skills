# Search results sorted by "last updated" repeat and skip records across pages when `updated_at` values tie

A customer reported in the support ticket that paging through search results sorted by "last updated" showed some records twice and never showed others.

`search/service.py:88` sorts by `updated_at` only. Bulk imports give many records the same `updated_at` to the second, and the database returns tied rows in no fixed order. Offset pagination runs a new query for each page, and that query can order the tied rows differently each time, which puts one record on two pages and leaves another off every page. I reproduced it locally with 500 records sharing one timestamp and a page size of 50: the 10 pages held 37 duplicates.

The `created_at` and `name` sort options follow the same pattern and should get the same fix. I only reproduced the `updated_at` case.

Add `id` as a secondary sort key to all three sort options so tied rows always come back in the same order.

## Acceptance criteria

- Sorting by `updated_at`, `created_at`, or `name` breaks ties by `id`.
- A test with 500 records sharing one `updated_at` value, paged 50 at a time, returns each record once across the 10 pages.
- Matching tests for `created_at` and `name`, with all records sharing one value, also return each record once.
