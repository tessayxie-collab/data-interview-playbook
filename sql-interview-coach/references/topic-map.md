# SQL interview topic map

Frequency is a rough guide to how often a topic shows up in data interviews (High / Medium / Low). For a "general" focus, weight it by the company's business model (see `company-datasets.md`). When the user names a focus area, map their words to rows here: "CASE WHEN" → 2 and 6, "window functions" → 3, 7, 10 and 11, "joins" → 1, "dates" → 5, 9 and 10.

The role shifts it too:
- **Analyst / product DS:** product patterns (funnels, retention, DAU/MAU) matter more.
- **Analytics engineer:** add modeling questions: grain, deduplication, slowly changing dimensions, incremental logic.
- **Finance / ops-heavy roles:** running totals, period-over-period, date spines.

| # | Topic | Frequency | Difficulty | Core skills | Classic traps |
|---|---|---|---|---|---|
| 1 | Joins | High | Basic | INNER vs LEFT, multi-key joins, anti-joins (LEFT JOIN ... IS NULL / NOT EXISTS), self-joins | Row fan-out after a one-to-many join; WHERE on the right table turning a LEFT JOIN into an INNER JOIN |
| 2 | Aggregation | High | Basic | GROUP BY, HAVING, COUNT(DISTINCT), conditional aggregation (SUM(CASE WHEN ...)) | COUNT(*) vs COUNT(col); filtering an aggregate in WHERE |
| 3 | Window functions | High | Intermediate | ROW_NUMBER, RANK, DENSE_RANK, LAG/LEAD, SUM() OVER, frames (ROWS BETWEEN) | Ties; forgetting PARTITION BY; default frame with ORDER BY |
| 4 | CTEs and subqueries | High | Basic | Breaking a problem into steps; correlated vs uncorrelated subqueries | Nesting five levels deep; recomputing the same thing twice |
| 5 | Dates and time | High | Basic | DATE_TRUNC, intervals, "last N days", first/last event per user, week-over-week | Time zones; inclusive vs exclusive end dates; missing days |
| 6 | NULLs and CASE | Medium | Basic | COALESCE, NULLIF, CASE buckets, NULL in comparisons | NULL = NULL is not true; NOT IN with NULLs returns nothing; divide by zero |
| 7 | Top N per group | High | Intermediate | ROW_NUMBER over a partition, then filter | Ties (RANK vs ROW_NUMBER); filtering a window function in WHERE |
| 8 | Funnels | Medium | Intermediate | Conditional aggregation per step, step ordering by time | Counting users who skipped a step; events out of order |
| 9 | Retention and cohorts | Medium | Advanced | Cohort by first activity, day-N or week-N activity, a cohort grid | Denominator is the cohort size, not active users that day |
| 10 | Active users and ratios | Medium | Intermediate | DAU, WAU, MAU, rolling windows, stickiness (DAU/MAU) | Rolling distinct counts can't just be summed |
| 11 | Gaps and islands / streaks | Low | Advanced | ROW_NUMBER difference trick, LAG to find breaks | Duplicates on the same day |
| 12 | Deduplication | Medium | Basic | ROW_NUMBER to keep the latest record, DISTINCT ON | Picking a non-deterministic "latest" with ties |
| 13 | Performance talk | Low (as follow-up) | Intermediate | Filter early, avoid needless DISTINCT, indexes and partitions at a high level | Over-claiming knowledge of a specific engine |

## Minimum topics by tier

- **Sprint:** 1, 2, 3, 7, and 5 if time allows
- **Standard:** 1–8, 12
- **Deep:** everything; spend the last third on speed and talking out loud
