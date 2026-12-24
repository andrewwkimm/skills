# Add `id` tiebreaker to search sort orders so pagination is stable

## Summary

Paging through search results sorted by "last updated" can show a record on two pages and skip other records entirely. A customer reported this (the support ticket). I reproduced it locally.

## Cause

`search/service.py:88` sorts by `updated_at` only. Bulk imports give many records the same `updated_at`, to the second. The database returns tied rows in no fixed order, so the order can differ between page requests. With offset pagination, a record can land on two pages and another can land on none.

The `created_at` and `name` sort options follow the same pattern. They have the same risk wherever values can tie.

## Reproduction

1. Create 500 records that share one `updated_at` value.
2. Search sorted by "last updated" with a page size of 50.
3. Fetch all 10 pages and compare the returned IDs.

Result: 37 duplicate records across the 10 pages. Some records were missing.

## Proposed fix

Add `id` as a secondary sort key so the order is deterministic. Apply it to every sort option in the search service, not only `updated_at`:

- `updated_at`
- `created_at`
- `name`

Use the same sort direction for the tiebreaker as for the primary key, or document the choice if it differs.

## Acceptance criteria

- [ ] Every sort option in `search/service.py` (`updated_at`, `created_at`, `name`) orders by its primary key, then by `id`.
- [ ] With 500 records sharing one `updated_at` and a page size of 50, paging through all 10 pages returns each record exactly once: no duplicates and no gaps.
- [ ] The same test passes for `created_at` and `name` with many tied values.
- [ ] Automated tests cover the tied-value case for all three sort options and for both sort directions. They fail without the fix.
- [ ] Existing search tests pass. Order is unchanged for results that have no ties.
- [ ] Check whether the `id` tiebreaker needs an index and what it does to query time on a large dataset. Record the result in the PR.

## Out of scope

Moving from offset to cursor-based pagination. This ticket only makes the current ordering deterministic.

## References

- `search/service.py:88`
- The support ticket
