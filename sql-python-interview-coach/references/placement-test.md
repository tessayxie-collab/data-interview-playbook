# Placement test

Short questions on one small schema, to find the user's weak areas so the plan spends time where it matters. There's a SQL set (P1–P5) and a Python set (Y1–Y4). P5, business judgment, is shared by both tracks.

Every reference solution below was run against this data and returns the expected answer listed (PostgreSQL-style SQL; pandas 3.0).

## Which questions to give

| Track | Questions | Time |
|---|---|---|
| SQL only | P1, P2, P3, P4, P5 | about 25 min |
| Python only | Y1, Y2, Y3, Y4, P5 | about 25 min |
| Both | P1, P3, P4, Y1, Y2, P5 | about 30 min |
| Short runway (3 days or less) | SQL: P1, P3, P5 · Python: Y1, Y3, P5 · Both: P1, Y1, P5 | about 15 min |

Say which set you're giving and why.

## How to run it

- Before starting, say: "This is a quick check, not a grade. Write your best attempt in about 5 minutes per question. Skip any you'd rather not try, and say 'pass'. A pass tells me as much as an answer."
- Show the schema once, then one question at a time. No hints during the test.
- Shorthand, pseudo-SQL and pseudo-pandas are fine. Typing speed and typos aren't being tested.
- After each answer, say only "Got it" and move on. Save the feedback for the end, so the test stays quick.
- **Short runway:** use the short set from the table above. Treat untested areas as "unknown" and put them in the plan at a light level.
- For Python questions, show the same tables plus the DataFrame setup code below, so users whose round runs code can paste it into a notebook.
- If the user wants to skip the test, let them. Ask them to name their weakest area instead, and plan from that.

## Schema

`customers` (one row per customer)

| customer_id | signup_date | country |
|---|---|---|
| 1 | 2026-01-02 | US |
| 2 | 2026-01-03 | US |
| 3 | 2026-01-05 | DE |
| 4 | 2026-01-06 | DE |
| 5 | 2026-01-08 | FR |
| 6 | 2026-01-09 | US |

`orders` (one row per order; status is 'completed' or 'cancelled')

| order_id | customer_id | order_date | amount | status |
|---|---|---|---|---|
| 1 | 1 | 2026-01-03 | 20 | completed |
| 2 | 1 | 2026-01-20 | 30 | completed |
| 3 | 1 | 2026-03-01 | 25 | completed |
| 4 | 2 | 2026-01-10 | 40 | cancelled |
| 5 | 2 | 2026-02-25 | 35 | completed |
| 6 | 3 | 2026-01-06 | 900 | completed |
| 7 | 4 | 2026-01-07 | 30 | completed |
| 8 | 4 | 2026-01-15 | 20 | completed |
| 9 | 4 | 2026-01-28 | 25 | completed |
| 10 | 4 | 2026-02-02 | 30 | cancelled |
| 11 | 5 | 2026-01-10 | 50 | cancelled |

## P1 · Joins

**Question:** For every customer, return customer_id and their total completed spend. Customers with no completed orders should show 0.

**Expected:** 1 → 75, 2 → 35, 3 → 900, 4 → 75, 5 → 0, 6 → 0

**What it reveals:** whether they keep all customers. Putting the status filter in WHERE drops customers 5 and 6 (the LEFT JOIN becomes an INNER JOIN). Missing COALESCE shows NULL instead of 0.

```sql
SELECT c.customer_id,
       COALESCE(SUM(o.amount), 0) AS completed_spend
FROM customers c
LEFT JOIN orders o
  ON o.customer_id = c.customer_id
 AND o.status = 'completed'
GROUP BY c.customer_id
ORDER BY c.customer_id;
```

## P2 · GROUP BY and CASE WHEN

**Question:** For each country with orders, return the number of completed orders, the number of cancelled orders, and the cancellation rate as a percent of all orders (1 decimal).

**Expected:** DE 4 / 1 / 20.0, FR 0 / 1 / 100.0, US 4 / 1 / 20.0

**What it reveals:** conditional aggregation, and integer division (a rate of 0 means they divided integers).

```sql
SELECT c.country,
       SUM(CASE WHEN o.status = 'completed' THEN 1 ELSE 0 END) AS completed,
       SUM(CASE WHEN o.status = 'cancelled' THEN 1 ELSE 0 END) AS cancelled,
       ROUND(100.0 * SUM(CASE WHEN o.status = 'cancelled' THEN 1 ELSE 0 END) / COUNT(*), 1) AS cancel_rate_pct
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
GROUP BY c.country
ORDER BY c.country;
```

## P3 · Window functions

**Question:** For each customer with at least two completed orders, return customer_id and the date of their second completed order.

**Expected:** 1 → 2026-01-20, 4 → 2026-01-15

**What it reveals:** whether they reach for ROW_NUMBER and filter outside the window. A self-join or MIN(date) > MIN(date) trick can work but is a sign to practise windows. Counting customer 2's cancelled order as their first is a grain/filter slip.

```sql
WITH ranked AS (
  SELECT customer_id, order_date,
         ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date, order_id) AS rn
  FROM orders
  WHERE status = 'completed'
)
SELECT customer_id, order_date AS second_order_date
FROM ranked
WHERE rn = 2
ORDER BY customer_id;
```

## P4 · Product patterns

**Question:** Of customers who completed at least one order, what percent completed a second order within 30 days of their first? Return one number, 1 decimal.

**Expected:** 50.0 (customers 1 and 4, out of 1, 2, 3 and 4)

**What it reveals:** the right denominator (buyers, not all customers and not all orders), date math, and building a metric in steps.

```sql
WITH ranked AS (
  SELECT customer_id, order_date,
         ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY order_date, order_id) AS rn
  FROM orders
  WHERE status = 'completed'
),
firsts AS (
  SELECT customer_id,
         MAX(CASE WHEN rn = 1 THEN order_date END) AS first_date,
         MAX(CASE WHEN rn = 2 THEN order_date END) AS second_date
  FROM ranked
  GROUP BY customer_id
)
SELECT ROUND(100.0 * COUNT(CASE WHEN second_date <= first_date + 30 THEN 1 END) / COUNT(*), 1) AS repeat_30d_pct
FROM firsts;
```

## P5 · Business judgment

This one is a short conversation, not a query. The user types two or three sentences, no SQL.

**Step 1. Ask it like a stakeholder, with no hint:** "Leadership wants to know our average order value by country. Before you write any SQL, how would you define it, and is there anything you'd check first? Two or three sentences is plenty."

**Step 2. Only if they didn't raise the outlier or the definition:** show the three-row table below (without the SQL) and ask: "Here are three ways to calculate it. Which would you put in front of leadership, and why? One or two sentences."

**Scoring P5:**
- **2:** in step 1, without help, they name a definition (or which orders count) and flag that one big order could skew DE.
- **1:** they get there in step 2, picking a sensible number and giving a reason.
- **0:** they pick without a reason, pick the customer-average figure for an AOV question, or pass.

**What a strong answer does:**
- Asks or states which orders count (completed only, most likely).
- Picks a definition and says why. Standard AOV is order-weighted: total revenue ÷ number of orders. Averaging each customer's average instead weights every customer equally, which answers a different question.
- Notices that customer 3's single 900 order drives DE. Order-weighted AOV is 243.75 for DE vs. 27.50 for US, but the median order in both is 27.50. A strong candidate flags the outlier and offers the median, or the number with and without it.

**Reference answers (all on completed orders):**

| Definition | DE | US |
|---|---|---|
| Order-weighted AOV (revenue ÷ orders) | 243.75 | 27.50 |
| Average of customer averages | 462.50 | 30.00 |
| Median order | 27.50 | 27.50 |

```sql
-- Order-weighted AOV (the usual definition)
SELECT c.country,
       ROUND(SUM(o.amount) / COUNT(*), 2) AS aov_per_order
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
WHERE o.status = 'completed'
GROUP BY c.country
ORDER BY c.country;

-- Median order, to show the outlier's effect
SELECT c.country,
       PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY o.amount) AS median_order
FROM orders o
JOIN customers c ON c.customer_id = o.customer_id
WHERE o.status = 'completed'
GROUP BY c.country
ORDER BY c.country;
```

Show the SQL only at the end, with the results, for users who want it.

## Python setup code

```python
import pandas as pd

customers = pd.DataFrame({
    "customer_id": [1, 2, 3, 4, 5, 6],
    "signup_date": pd.to_datetime(["2026-01-02", "2026-01-03", "2026-01-05",
                                   "2026-01-06", "2026-01-08", "2026-01-09"]),
    "country": ["US", "US", "DE", "DE", "FR", "US"],
})
orders = pd.DataFrame({
    "order_id": list(range(1, 12)),
    "customer_id": [1, 1, 1, 2, 2, 3, 4, 4, 4, 4, 5],
    "order_date": pd.to_datetime(["2026-01-03", "2026-01-20", "2026-03-01", "2026-01-10",
                                  "2026-02-25", "2026-01-06", "2026-01-07", "2026-01-15",
                                  "2026-01-28", "2026-02-02", "2026-01-10"]),
    "amount": [20, 30, 25, 40, 35, 900, 30, 20, 25, 30, 50],
    "status": ["completed", "completed", "completed", "cancelled", "completed", "completed",
               "completed", "completed", "completed", "cancelled", "cancelled"],
})
```

## Y1 · groupby and merge

**Question:** For each country with completed orders, return the number of completed orders and total completed revenue, highest revenue first.

**Expected:** DE 4 orders / 975, US 4 orders / 110

**What it reveals:** filter, merge, groupby with named aggregations. Merging before filtering is fine; forgetting the status filter is the slip to watch for.

```python
completed = orders[orders["status"] == "completed"]
result = (
    completed.merge(customers, on="customer_id", how="left")
    .groupby("country", as_index=False)
    .agg(orders=("order_id", "count"), revenue=("amount", "sum"))
    .sort_values("revenue", ascending=False)
)
```

## Y2 · groupby transform

**Question:** For each completed order, add a column with that order's share of its customer's total completed spend (2 decimals). Keep one row per order.

**Expected:** customer 1's orders → 0.27, 0.40, 0.33; customers 2 and 3 → 1.00; customer 4 → 0.40, 0.27, 0.33

**What it reveals:** transform vs agg. Using agg and merging back works but is a sign to practise transform. Collapsing to one row per customer misses the ask.

```python
completed = orders[orders["status"] == "completed"].copy()
completed["share_of_customer"] = (
    completed["amount"] / completed.groupby("customer_id")["amount"].transform("sum")
).round(2)
result = completed[["order_id", "customer_id", "amount", "share_of_customer"]]
```

## Y3 · Ranking within groups

**Question:** For each customer with at least two completed orders, return the date of their second completed order.

**Expected:** 1 → 2026-01-20, 4 → 2026-01-15

**What it reveals:** sort, then number rows within a group (cumcount or rank). Not sorting first gives an arbitrary answer.

```python
completed = orders[orders["status"] == "completed"].sort_values(["customer_id", "order_date", "order_id"])
completed["order_number"] = completed.groupby("customer_id").cumcount() + 1
result = completed.loc[completed["order_number"] == 2, ["customer_id", "order_date"]]
```

## Y4 · Dates and time series

**Question:** Monthly completed revenue and the percent change from the previous month (1 decimal).

**Expected:** Jan 1025 (no change), Feb 35 (−96.6%), Mar 25 (−28.6%)

**What it reveals:** dt accessors, to_period or resample, pct_change. Bonus judgment: March has only one day of data (the sample ends March 1), so a strong answer flags it as an incomplete month rather than a −28.6% drop.

```python
completed = orders[orders["status"] == "completed"]
monthly = (
    completed.groupby(completed["order_date"].dt.to_period("M"))["amount"]
    .sum()
    .to_frame("revenue")
)
monthly["pct_change"] = (monthly["revenue"].pct_change() * 100).round(1)
result = monthly.reset_index()
```

## Scoring and results

Score each question:
- **2: solid.** Correct, handles the edge case the question tests, and explains clearly.
- **1: shaky.** Right idea with a bug or a missed edge case. (P5 has its own scoring above.)
- **0: gap.** Wrong approach, or passed.

Show the results as a short table: Area · Score · What I saw (one line). For the both track, show SQL and Python areas separately, since someone can be strong in one and weak in the other. Then:
- Every area at 0 is a **focus area**, and gets the most practice time in the plan.
- Areas at 1 get regular practice.
- Areas at 2 get light review only, plus harder questions in the mocks.
- If the user also named a focus area at intake, include it even if they scored 2, and say what the test showed.

Then give the reference solutions for any question they scored 0 or 1, briefly, and move on to building the plan.
