**Title:** Search pagination returns duplicate and missing records when many records share a sort timestamp

**Type:** Bug
**Component:** Search

### Summary

A customer paged through search results sorted by "last updated" and saw some records twice while others never appeared (see the support ticket). The cause is that the sort order is not deterministic when records have the same sort value.

### Cause

`search/service.py:88` sorts by `updated_at` only. Bulk imports give many records the same `updated_at`, down to the second. The database returns tied rows in no fixed order, so the order can change between queries. With offset pagination, this means one record can show up on two pages while another record is skipped.

### Reproduction

1. Create 500 records that all have the same `updated_at` value.
2. Search with sort set to "last updated" and a page size of 50.
3. Page through all 10 pages and collect the record IDs.

**Observed locally:** 37 duplicates across the 10 pages, so the same number of records were never returned.
**Expected:** Each of the 500 records appears exactly once.

### Proposed fix

Add `id` as a secondary sort key so that tied rows always come back in the same order. Apply this to every sort option. `created_at` and `name` follow the same pattern and have the same problem.

### Acceptance criteria

- [ ] Sorting by `updated_at` uses `id` as a secondary sort key.
- [ ] Sorting by `created_at` and by `name` also uses `id` as a secondary sort key.
- [ ] The tiebreaker uses the same direction as the primary sort, or another fixed direction, so the order is fully deterministic.
- [ ] Automated test for each sort option: with 500 records sharing the same sort value and a page size of 50, paging through all results returns every record exactly once, with no duplicates and no omissions.
- [ ] Running the same query twice returns results in the same order.
- [ ] Records with distinct sort values are still ordered as before.
- [ ] The support ticket is updated once the fix is deployed.
