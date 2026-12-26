# Question bank

Every reference solution below was run against the sample data shown and returns the expected answer listed. SQL is PostgreSQL-style; other dialects differ mostly in date functions (for example `DATEADD` in Snowflake and SQL Server, `DATE_SUB` in BigQuery and MySQL).

Use these as written, or as models for new questions. When you write a new question, keep the same parts: schema with sample rows, question, time box, trap, expected answer, follow-up. Check any new solution against the sample rows before you show it.

## Schema: Shop

`users`

| user_id | signup_date | country |
|---|---|---|
| 1 | 2026-01-03 | US |
| 2 | 2026-01-05 | US |
| 3 | 2026-01-10 | DE |
| 4 | 2026-01-12 | DE |
| 5 | 2026-01-20 | FR |

`orders` (one row per order; status is 'completed' or 'cancelled')

| order_id | user_id | order_date | amount | status |
|---|---|---|---|---|
| 101 | 1 | 2026-01-04 | 30 | completed |
| 102 | 1 | 2026-01-20 | 50 | completed |
| 103 | 2 | 2026-01-25 | 80 | cancelled |
| 104 | 3 | 2026-01-11 | 40 | completed |
| 105 | 3 | 2026-02-02 | 40 | completed |
| 106 | 4 | 2026-02-15 | 80 | completed |
| 107 | 2 | 2026-02-03 | 80 | completed |

## Schema: App

`events` (one row per event; event_name is 'visit', 'signup' or 'purchase')

| user_id | event_ts | event_name |
|---|---|---|
| 1 | 2026-03-01 09:00 | visit |
| 1 | 2026-03-01 09:05 | signup |
| 1 | 2026-03-02 10:00 | purchase |
| 1 | 2026-03-03 09:00 | visit |
| 1 | 2026-03-09 09:00 | visit |
| 2 | 2026-03-01 11:00 | visit |
| 2 | 2026-03-03 08:00 | signup |
| 3 | 2026-03-02 12:00 | visit |
| 3 | 2026-03-02 12:30 | purchase |
| 4 | 2026-03-04 07:00 | visit |
| 4 | 2026-03-05 07:00 | visit |
| 4 | 2026-03-06 07:00 | visit |
| 4 | 2026-03-08 07:00 | visit |

## Questions

### E1 · Easy · Joins, aggregation (Shop schema, 8 min)

**Question:** Total completed revenue by country. Every country in `users` should appear, even with zero revenue.

**Trap to watch for:** Putting `o.status = 'completed'` in WHERE instead of the ON clause turns the LEFT JOIN into an INNER JOIN, and FR disappears.

**Expected answer on the sample:** US 160, DE 160, FR 0

**Reference solution:**

```sql
SELECT u.country, COALESCE(SUM(o.amount), 0) AS revenue
FROM users u
LEFT JOIN orders o
  ON o.user_id = u.user_id
 AND o.status = 'completed'
GROUP BY u.country
ORDER BY revenue DESC;
```

**Follow-up:** What changes if one user can have several rows in `users` (say, a bad backfill)?

### E2 · Easy · Anti-join (Shop schema, 8 min)

**Question:** Which users have never placed an order (any status)?

**Trap to watch for:** NOT IN on a column that can be NULL returns no rows. LEFT JOIN ... IS NULL or NOT EXISTS is safer.

**Expected answer on the sample:** user 5

**Reference solution:**

```sql
SELECT u.user_id
FROM users u
LEFT JOIN orders o ON o.user_id = u.user_id
WHERE o.order_id IS NULL;
```

**Follow-up:** Now only count completed orders. Where does the status filter go?

### M1 · Medium · Window functions (Shop schema, 12 min)

**Question:** For each user, return their first completed order and its amount.

**Trap to watch for:** Two orders on the same day: add a tiebreaker (order_id) so the result is deterministic.

**Expected answer on the sample:** 1→101 (30), 2→107 (80), 3→104 (40), 4→106 (80)

**Reference solution:**

```sql
WITH ranked AS (
  SELECT user_id, order_id, amount,
         ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY order_date, order_id) AS rn
  FROM orders
  WHERE status = 'completed'
)
SELECT user_id, order_id, amount
FROM ranked
WHERE rn = 1 ORDER BY user_id;
```

**Follow-up:** Return the second order instead. What about users with only one?

### M2 · Medium · Top N per group (Shop schema, 12 min)

**Question:** The top earner (completed revenue) in each country. If users tie, return all of them.

**Trap to watch for:** ROW_NUMBER silently drops ties. RANK or DENSE_RANK keeps them. Ask the interviewer which they want.

**Expected answer on the sample:** DE: users 3 and 4 (80 each); US: users 1 and 2 (80 each)

**Reference solution:**

```sql
WITH user_rev AS (
  SELECT u.country, u.user_id, SUM(o.amount) AS revenue
  FROM users u
  JOIN orders o ON o.user_id = u.user_id
  WHERE o.status = 'completed'
  GROUP BY u.country, u.user_id
),
ranked AS (
  SELECT *, RANK() OVER (PARTITION BY country ORDER BY revenue DESC) AS rnk
  FROM user_rev
)
SELECT country, user_id, revenue
FROM ranked
WHERE rnk <= 1
ORDER BY country, revenue DESC;
```

**Follow-up:** Change it to the top 2 per country. Does RANK or DENSE_RANK give a different answer here?

### M3 · Medium · Window functions, dates (Shop schema, 12 min)

**Question:** Monthly completed revenue and the percent change from the previous month.

**Trap to watch for:** Dividing by a zero previous month. NULLIF guards it. The first month has no previous value, which is correct, not a bug.

**Expected answer on the sample:** Jan 120; Feb 200, +66.7%

**Reference solution:**

```sql
WITH monthly AS (
  SELECT DATE_TRUNC('month', order_date) AS month, SUM(amount) AS revenue
  FROM orders
  WHERE status = 'completed'
  GROUP BY 1
)
SELECT month, revenue,
       LAG(revenue) OVER (ORDER BY month) AS prev_revenue,
       ROUND(100.0 * (revenue - LAG(revenue) OVER (ORDER BY month))
             / NULLIF(LAG(revenue) OVER (ORDER BY month), 0), 1) AS pct_change
FROM monthly
ORDER BY month;
```

**Follow-up:** A month with no orders at all won't appear. How would you make sure it shows as 0?

### M4 · Medium · Dates, conditional aggregation (Shop schema, 12 min)

**Question:** What percent of all signed-up users placed their first completed order within 7 days of signing up?

**Trap to watch for:** The denominator is all users, not only users who ordered. An inner join would inflate the rate.

**Expected answer on the sample:** 40.0% (users 1 and 3 of 5)

**Reference solution:**

```sql
WITH first_order AS (
  SELECT user_id, MIN(order_date) AS first_order_date
  FROM orders
  WHERE status = 'completed'
  GROUP BY user_id
)
SELECT ROUND(100.0 * COUNT(*) FILTER (
         WHERE f.first_order_date <= u.signup_date + INTERVAL '7 days'
       ) / COUNT(*), 1) AS pct_ordered_within_7d
FROM users u
LEFT JOIN first_order f ON f.user_id = u.user_id;
```

**Follow-up:** Break it down by country. Users who signed up in the last 7 days haven't had a full week yet; how would you handle them?

### M5 · Medium · Rolling windows (Shop schema, 12 min)

**Question:** For each day with completed orders, the revenue over the trailing 7 days (that day and the 6 before).

**Trap to watch for:** A window with ROWS BETWEEN 6 PRECEDING counts rows, not days, and is wrong when days are missing. Join on a date range, or use RANGE with an interval where the dialect supports it.

**Expected answer on the sample:** Feb 3 → 120 (Feb 2 + Feb 3); Feb 15 → 80

**Reference solution:**

```sql
WITH daily AS (
  SELECT order_date, SUM(amount) AS revenue
  FROM orders
  WHERE status = 'completed'
  GROUP BY order_date
)
SELECT d.order_date,
       SUM(d2.revenue) AS revenue_7d
FROM daily d
JOIN daily d2
  ON d2.order_date BETWEEN d.order_date - INTERVAL '6 days' AND d.order_date
GROUP BY d.order_date
ORDER BY d.order_date;
```

**Follow-up:** Show every calendar day, including days with no orders.

### H1 · Hard · Funnels (App schema, 18 min)

**Question:** Funnel counts: users who visited, then signed up after visiting, then purchased after signing up. Steps must happen in order.

**Trap to watch for:** Counting user 3 as a purchaser even though they never signed up. Each step must also come after the one before.

**Expected answer on the sample:** visited 4, signed_up 2, purchased 1

**Reference solution:**

```sql
WITH steps AS (
  SELECT user_id,
         MIN(CASE WHEN event_name = 'visit'    THEN event_ts END) AS visit_ts,
         MIN(CASE WHEN event_name = 'signup'   THEN event_ts END) AS signup_ts,
         MIN(CASE WHEN event_name = 'purchase' THEN event_ts END) AS purchase_ts
  FROM events
  GROUP BY user_id
)
SELECT COUNT(visit_ts) AS visited,
       COUNT(CASE WHEN signup_ts > visit_ts THEN 1 END) AS signed_up,
       COUNT(CASE WHEN signup_ts > visit_ts AND purchase_ts > signup_ts THEN 1 END) AS purchased
FROM steps;
```

**Follow-up:** Add the conversion rate between each step, and the median time from visit to signup.

### H2 · Hard · Retention cohorts (App schema, 18 min)

**Question:** Group users by the week of their first event. For each cohort, what share came back within days 1–7 after their first day?

**Trap to watch for:** Using active users that day as the denominator. Retention is always over the cohort size. Same-day repeat events also shouldn't count as a return.

**Expected answer on the sample:** week of Feb 23: 2 of 2 (100%); week of Mar 2: 1 of 2 (50%)

**Reference solution:**

```sql
WITH first_seen AS (
  SELECT user_id, MIN(CAST(event_ts AS DATE)) AS first_day
  FROM events
  GROUP BY user_id
),
returned AS (
  SELECT DISTINCT f.user_id
  FROM first_seen f
  JOIN events e
    ON e.user_id = f.user_id
   AND CAST(e.event_ts AS DATE) BETWEEN f.first_day + INTERVAL '1 day'
                                     AND f.first_day + INTERVAL '7 days'
)
SELECT DATE_TRUNC('week', f.first_day) AS cohort_week,
       COUNT(*) AS cohort_size,
       COUNT(r.user_id) AS retained_d1_7,
       ROUND(100.0 * COUNT(r.user_id) / COUNT(*), 1) AS retention_pct
FROM first_seen f
LEFT JOIN returned r ON r.user_id = f.user_id
GROUP BY 1
ORDER BY 1;
```

**Follow-up:** Turn this into a full cohort grid: week 0 to week 4 in columns.

### H3 · Hard · Gaps and islands (App schema, 18 min)

**Question:** Each user's longest streak of consecutive active days.

**Trap to watch for:** Several events on one day break the trick. Deduplicate to one row per user per day first.

**Expected answer on the sample:** user 1 → 3, user 2 → 1, user 3 → 1, user 4 → 3

**Reference solution:**

```sql
WITH active_days AS (
  SELECT DISTINCT user_id, CAST(event_ts AS DATE) AS day
  FROM events
),
grouped AS (
  SELECT user_id, day,
         day - CAST(ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY day) AS INT) AS grp
  FROM active_days
)
SELECT user_id, MAX(streak) AS longest_streak
FROM (
  SELECT user_id, grp, COUNT(*) AS streak
  FROM grouped
  GROUP BY user_id, grp
) s
GROUP BY user_id
ORDER BY user_id;
```

**Follow-up:** Return the start and end date of each user's longest streak.
