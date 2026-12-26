# Python topic map (data science interviews)

For data scientists, the Python round is mostly pandas doing the same work as SQL: filter, group, merge, then handle the edge cases. Ranked from most common to most advanced. There's no public count of Python interview topics, so this order is a consensus of prep guides (Dataquest, Let's Data Science, StrataScratch) plus practitioner judgment.

| # | Topic | Tier | Core skills | Classic traps | SQL twin |
|---|---|---|---|---|---|
| 1 | Core Python | Must know | lists, dicts, sets, strings, loops, comprehensions, counting with a dict | Mutating a list while looping; O(n²) lookups in a list instead of a set/dict | — |
| 2 | Selecting and filtering | Must know | boolean masks, loc vs iloc, isin, query, selecting columns | iloc after sorting picks positions, not labels; chained indexing and SettingWithCopy | WHERE |
| 3 | groupby and aggregation | Must know | groupby with named aggregations, as_index=False, size vs count, nunique | count() skips NaN, size() doesn't; forgetting to reset the index | GROUP BY |
| 4 | merge and join | Must know | how= inner/left/outer, multi-key on=, indicator=True, validate= | Row fan-out from duplicate keys; NaN after a left merge; suffixes _x/_y | JOIN |
| 5 | Missing values | Must know | isna profiling, fillna, dropna, filling within groups | NaN != NaN; mean() silently skips NaN; filling with a global value | COALESCE, NULLs |
| 6 | Conditional columns and vectorizing | Core | np.where, np.select, Series.map, avoiding row-wise apply | apply with axis=1 on large data; Python if on a whole Series | CASE WHEN |
| 7 | Sorting, ranking, top N per group | Core | sort_values, rank(method=...), nlargest, groupby().head(), drop_duplicates | rank method for ties; drop_duplicates without sorting first | ROW_NUMBER, RANK |
| 8 | groupby transform | Core | transform("sum"), share of total, z-score within group, group-level fill | Using agg (collapses rows) when you need transform (keeps rows) | Window aggregate |
| 9 | Dates and time series | Core | to_datetime, .dt accessors, to_period, shift, diff, pct_change, resample, rolling("7D") | rolling(7) counts rows, not days; missing days; time zones | DATE_TRUNC, LAG |
| 10 | Reshaping | Core | pivot_table, melt, stack/unstack, crosstab | pivot fails on duplicate keys (use pivot_table); MultiIndex columns | Conditional aggregation |
| 11 | Easy algorithm questions | Company dependent | hashmap counting, two pointers, string parsing (LeetCode easy level) | Overbuilding; not stating complexity | — |
| 12 | Simulation for probability | Advanced | Monte Carlo with random / numpy to check a probability answer | Too few trials; not fixing a seed | — |
| 13 | Stats or ML from scratch | Advanced, ML roles | mean/variance, t-test, k-means, linear regression by gradient descent | Off-by-one in sample vs population variance | — |
| 14 | Software-engineering Python | Rare for DS | classes, generators, testing | — | — |

## Minimum topics by tier

- **Sprint:** 2, 3, 4, 7
- **Standard:** 1–9
- **Deep:** 1–10, plus 11 if the company asks algorithm questions and 12–13 for ML or research-leaning roles

## Format matters

- **Pandas not allowed:** some companies ban pandas and want plain Python. Shift time to topic 1 and 11, and practise the same patterns (group, join, top N) with dicts and lists.
- **Notebook that runs vs. talk-through:** if code must run, practise exact method names and arguments. If not, pseudo-pandas is fine; weight explaining the approach.
