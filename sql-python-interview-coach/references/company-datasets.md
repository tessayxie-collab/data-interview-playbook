# Company-style datasets

Match the target company to the closest business model below, then build practice schemas from it. Use the company's own product words in table and column names (for example `listens` for a music app, `bookings` for a travel site), so practice feels like the real round.

These are practice datasets modeled on what the product does. They are not the company's real tables or real interview questions, and you should say so if asked.

If the company isn't obvious or the user didn't name one, ask in one line what the product does. If they still don't say, use the Consumer app model.

## Business models

### Consumer app or social (feeds, messaging, short video, dating)
- **Tables:** `users(user_id, signup_date, country, platform)`, `sessions(user_id, session_start, session_end)`, `events(user_id, event_ts, event_name)`, `posts(post_id, user_id, created_at)`, `follows(follower_id, followee_id, created_at)`
- **Questions they suit:** DAU/MAU and stickiness, retention cohorts, funnels, streaks, mutual follows (self-join), top creators per country
- **Weight up:** window functions, dates, retention, self-joins

### Marketplace (rides, food delivery, travel stays, freelance)
- **Tables:** `requests` or `bookings(booking_id, guest_id, host_id, listing_id, created_at, checkin_date, nights, price, status)`, `listings(listing_id, host_id, city, created_at)`, `reviews(booking_id, rating, created_at)`
- **Questions they suit:** supply vs. demand by city, cancellation rate, repeat-guest rate, time to first booking, host earnings rank per city, two-sided metrics
- **Weight up:** joins across both sides, conditional aggregation, CASE buckets, rates with the right denominator

### E-commerce and retail
- **Tables:** `customers`, `orders(order_id, customer_id, order_date, status)`, `order_items(order_id, product_id, qty, unit_price)`, `products(product_id, category, launch_date)`
- **Questions they suit:** revenue by category, AOV, repeat purchase rate, first vs. second order, top N products per category, basket pairs (self-join on order_items)
- **Weight up:** joins with fan-out traps (orders → items), top N per group, dates

### Streaming and media (music, video, podcasts, news)
- **Tables:** `users(user_id, signup_date, plan)`, `plays` or `listens(user_id, content_id, started_at, seconds_played)`, `content(content_id, creator_id, genre, release_date)`, `subscriptions(user_id, plan, start_date, end_date)`
- **Questions they suit:** minutes per user, completion rate, top content per genre, new-release adoption, free-to-paid conversion, churn by plan
- **Weight up:** aggregation, window functions, dates and intervals, rolling windows

### B2B SaaS and developer tools
- **Tables:** `accounts(account_id, created_at, plan, seats)`, `users(user_id, account_id, role, created_at)`, `feature_events(user_id, feature, event_ts)`, `invoices(account_id, invoice_month, mrr)`
- **Questions they suit:** MRR and net revenue retention, feature adoption by account, seat utilization, activation within N days, expansion vs. churn
- **Weight up:** account vs. user grain (a classic trap), period-over-period, LAG, date spines

### Fintech and payments
- **Tables:** `accounts`, `transactions(txn_id, account_id, txn_ts, amount, currency, merchant_id, status)`, `merchants(merchant_id, category, country)`, `disputes(txn_id, opened_at, outcome)`
- **Questions they suit:** transaction volume by merchant category, running balances, fraud or dispute rate, first transaction after signup, accounts with unusual spikes (vs. their own average)
- **Weight up:** running totals, window frames, NULL and status handling, precise date boundaries

### Ads and growth
- **Tables:** `campaigns(campaign_id, advertiser_id, start_date, budget)`, `impressions(imp_id, campaign_id, user_id, ts)`, `clicks(imp_id, ts)`, `conversions(user_id, ts, value)`
- **Questions they suit:** CTR, CVR, cost per acquisition, last-touch attribution, pacing vs. budget, frequency per user
- **Weight up:** joins with time conditions, attribution windows, ratios and division by zero

## Team focus

The business model sets the tables. The team sets what the questions ask about. If the user named a team, tilt the questions and the judgment calls toward it. If not, use the business model alone.

| Team | Questions lean toward | Judgment calls to favour |
|---|---|---|
| Growth or acquisition | Signup and activation funnels, conversion by channel, experiment readouts | Which denominator, attribution window, new vs. existing users |
| Core product or engagement | DAU/MAU, retention cohorts, feature adoption, session depth | Per user vs. per event, incomplete periods, mix shift |
| Monetization or pricing | Conversion to paid, ARPU, revenue by plan, upgrade and downgrade paths | Mean vs. median revenue, which rows count (refunds, trials) |
| Ads | CTR, CVR, cost per acquisition, pacing vs. budget | Average of ratios vs. ratio of sums, attribution |
| Marketplace or operations | Supply vs. demand by region, fill rate, cancellation, time to match | Weighting by volume, ties in "top" lists |
| Trust and safety or risk | Fraud or abuse rates, flagged-item queues, precision and recall of a rule | Which rows count, rare-event rates on small groups |
| Finance or strategy | Revenue trends, cohorts and LTV, forecasting inputs | Incomplete periods, new vs. existing, revenue concentration |
| Customer success (B2B) | Account health, churn risk, seat utilization, expansion | Account vs. user grain, a few large accounts skewing averages |

If the team isn't on this list, ask in one line what the team owns, and pick the closest row.

## Picking schemas for a plan

- Use the main model for most practice and add one second model for variety, since many companies span two (for example a marketplace with a subscription).
- If the user named a focus area, pick the schema where that topic is most natural (window functions → streaming or fintech; CASE WHEN → marketplace or ads; dates → SaaS or consumer app).
- Reuse one schema for 2 or 3 questions in a row, like a real round, where follow-ups build on the same tables.
