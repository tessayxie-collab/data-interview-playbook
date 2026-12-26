# Python question bank (pandas)

Every reference solution below was run with pandas 3.0 on the sample data and returns the expected answer listed. The data matches the Shop and App schemas in the SQL question bank, so the same question can be practised in both languages.

Give the data as small tables, plus the DataFrame constructor code so the user can paste it into a notebook if their round runs code.

## Setup code

```python
import pandas as pd

users = pd.DataFrame({
    "user_id": [1, 2, 3, 4, 5],
    "signup_date": pd.to_datetime(["2026-01-03", "2026-01-05", "2026-01-10", "2026-01-12", "2026-01-20"]),
    "country": ["US", "US", "DE", "DE", "FR"],
})
orders = pd.DataFrame({
    "order_id": [101, 102, 103, 104, 105, 106, 107],
    "user_id": [1, 1, 2, 3, 3, 4, 2],
    "order_date": pd.to_datetime(["2026-01-04", "2026-01-20", "2026-01-25", "2026-01-11",
                                  "2026-02-02", "2026-02-15", "2026-02-03"]),
    "amount": [30, 50, 80, 40, 40, 80, 80],
    "status": ["completed", "completed", "cancelled", "completed", "completed", "completed", "completed"],
})
events = pd.DataFrame({
    "user_id": [1, 1, 1, 2, 2, 3, 3, 4, 4, 4, 4, 1, 1],
    "event_ts": pd.to_datetime(["2026-03-01 09:00", "2026-03-01 09:05", "2026-03-02 10:00",
                                "2026-03-01 11:00", "2026-03-03 08:00", "2026-03-02 12:00",
                                "2026-03-02 12:30", "2026-03-04 07:00", "2026-03-05 07:00",
                                "2026-03-06 07:00", "2026-03-08 07:00", "2026-03-03 09:00",
                                "2026-03-09 09:00"]),
    "event_name": ["visit", "signup", "purchase", "visit", "signup", "visit", "purchase",
                   "visit", "visit", "visit", "visit", "visit", "visit"],
})
```

## Questions

### PY1 · Easy · merge / map, fillna, groupby (Shop schema, 8 min)

**Question:** Total completed revenue by country. Every country in `users` should appear, even with zero revenue.

**Trap to watch for:** Filtering to completed orders and then merging users onto orders drops FR. Start from users, or fill the gaps with 0.

**Expected answer on the sample:** US 160, DE 160, FR 0

**Reference solution:**

```python
completed = orders[orders["status"] == "completed"]
revenue = completed.groupby("user_id")["amount"].sum()
result = (
    users.assign(revenue=users["user_id"].map(revenue).fillna(0))
    .groupby("country", as_index=False)["revenue"].sum()
    .sort_values("revenue", ascending=False)
)
```

**Follow-up:** What if `users` has duplicate user_ids? How would you check before merging?

### PY2 · Easy · Filtering with isin (anti-join) (Shop schema, 8 min)

**Question:** Which users have never placed an order (any status)?

**Trap to watch for:** A merge without indicator=True makes this harder than it needs to be. isin, or merge(..., how='left', indicator=True), both work.

**Expected answer on the sample:** user 5

**Reference solution:**

```python
result = users.loc[~users["user_id"].isin(orders["user_id"]), ["user_id"]]
```

**Follow-up:** Now only count completed orders.

### PY3 · Medium · Sorting and drop_duplicates (Shop schema, 12 min)

**Question:** For each user, return their first completed order_id and amount.

**Trap to watch for:** drop_duplicates keeps the first row as sorted. Without sorting by date (and a tiebreaker) the answer is arbitrary.

**Expected answer on the sample:** 1→101 (30), 2→107 (80), 3→104 (40), 4→106 (80)

**Reference solution:**

```python
result = (
    orders[orders["status"] == "completed"]
    .sort_values(["user_id", "order_date", "order_id"])
    .drop_duplicates("user_id")
    [["user_id", "order_id", "amount"]]
)
```

**Follow-up:** Return each user's second order instead.

### PY4 · Medium · groupby transform, top N with ties (Shop schema, 12 min)

**Question:** The top earner (completed revenue) in each country. Return all users who tie.

**Trap to watch for:** idxmax or nlargest(1) silently drops ties. Compare to the group max with transform, or use rank(method='min').

**Expected answer on the sample:** DE: users 3 and 4 (80 each); US: users 1 and 2 (80 each)

**Reference solution:**

```python
user_rev = (
    orders[orders["status"] == "completed"]
    .merge(users, on="user_id")
    .groupby(["country", "user_id"], as_index=False)["amount"].sum()
)
top = user_rev.groupby("country")["amount"].transform("max")
result = user_rev[user_rev["amount"] == top]
```

**Follow-up:** Top 2 per country instead.

### PY5 · Hard · resample and time-based rolling (Shop schema, 18 min)

**Question:** For each day with completed orders, the revenue over the trailing 7 days (that day and the 6 before).

**Trap to watch for:** rolling(7) counts rows, not days, and is wrong when days are missing. Resample to daily first, or use rolling('7D') on a datetime index.

**Expected answer on the sample:** Feb 3 → 120 (Feb 2 + Feb 3); Feb 15 → 80

**Reference solution:**

```python
completed = orders[orders["status"] == "completed"]
daily = completed.set_index("order_date")["amount"].resample("D").sum()
rolling = daily.rolling("7D").sum()
result = rolling[rolling.index.isin(completed["order_date"])].rename("revenue_7d").reset_index()
```

**Follow-up:** Show every calendar day, including days with no orders.

### PY6 · Hard · pivot_table, ordered funnel (App schema, 18 min)

**Question:** Funnel counts: users who visited, then signed up after visiting, then purchased after signing up.

**Trap to watch for:** Counting user 3 as a purchaser even though they never signed up. Comparisons with NaN are False, which handles missing steps for you; say so out loud.

**Expected answer on the sample:** visited 4, signed_up 2, purchased 1

**Reference solution:**

```python
funnel = events.pivot_table(index="user_id", columns="event_name",
                            values="event_ts", aggfunc="min")
visited = funnel["visit"].notna()
signed_up = funnel["signup"] > funnel["visit"]
purchased = signed_up & (funnel["purchase"] > funnel["signup"])
result = pd.Series({"visited": int(visited.sum()),
                    "signed_up": int(signed_up.sum()),
                    "purchased": int(purchased.sum())})
```

**Follow-up:** Add step-to-step conversion rates.

### PY7 · Hard · Gaps and islands in pandas (App schema, 18 min)

**Question:** Each user's longest streak of consecutive active days.

**Trap to watch for:** Several events on one day break the streak logic. Normalize to dates and drop duplicates first.

**Expected answer on the sample:** user 1 → 3, user 2 → 1, user 3 → 1, user 4 → 3

**Reference solution:**

```python
days = (
    events.assign(day=events["event_ts"].dt.normalize())
    [["user_id", "day"]].drop_duplicates()
    .sort_values(["user_id", "day"])
)
new_streak = days.groupby("user_id")["day"].diff() != pd.Timedelta(days=1)
days["streak_id"] = new_streak.cumsum()
result = (
    days.groupby(["user_id", "streak_id"]).size()
    .groupby("user_id").max()
    .rename("longest_streak").reset_index()
)
```

**Follow-up:** Return the start and end date of each longest streak.

### PY8 · Easy · Plain Python (no pandas) (Shop schema, 8 min)

**Question:** Pandas isn't allowed. Given the orders as a list of dicts, return completed revenue per user, highest first.

**Trap to watch for:** Looping over the list once with a dict is O(n). Nested loops or list lookups are a red flag.

**Expected answer on the sample:** {1: 80, 3: 80, 4: 80, 2: 80} (all tie at 80)

**Reference solution:**

```python
# Plain Python, no pandas: completed revenue per user from a list of dicts
order_rows = orders.to_dict("records")
revenue = {}
for row in order_rows:
    if row["status"] == "completed":
        revenue[row["user_id"]] = revenue.get(row["user_id"], 0) + row["amount"]
result = dict(sorted(revenue.items(), key=lambda kv: kv[1], reverse=True))
```

**Follow-up:** How would you break ties? What if amount can be missing?
