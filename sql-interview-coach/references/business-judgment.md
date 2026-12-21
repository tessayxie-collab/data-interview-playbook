# Business judgment calls

Real SQL rounds rarely test syntax alone. Interviewers phrase questions like a stakeholder would, and the best candidates spot the judgment call hidden inside: which average, which denominator, which rows count. Weave these into the questions you generate.

## How to weave them in

- **Frequency:** every question has a business context and one judgment call, easy ones included. On an easy question keep the call light (which rows count, a tie, an incomplete period); save the bigger ones (weighted averages, denominators, mix shift) for medium and hard.
- **Don't flag it.** Phrase the question as a stakeholder would ("What's the average rating per host?"), not "Should you use a weighted average?". Noticing is the skill being tested.
- **Plant it in the data.** Make sure the sample rows make the choice matter: a customer with one huge order, a host with 1 review next to one with 200, a partial month, a test account, a cancelled order.
- **Reference answer:** show the result under each reasonable choice side by side (a small table), say which you'd recommend and why, in one or two sentences, and check each number against the sample rows.
- **Grading:** score Business sense (see SKILL.md). Strong = noticed it, asked or stated an assumption, chose sensibly, and said what the other choice would show. A correct query that silently picks one option scores 2 out of 4 at most.

## The calls

| Call | Where it hides | What a strong answer says |
|---|---|---|
| **Straight vs. weighted average** | "Average rating by city", "average conversion rate across campaigns", "average AOV" | Averaging per-group rates weights every group equally; ratio of sums weights by volume. Pick based on the question, e.g. "what does a typical listing get" (straight) vs. "what does a typical booking get" (weighted). |
| **Average of ratios vs. ratio of sums** | "Average CTR per campaign", "average cancel rate per host" | Small groups with extreme rates (1 of 1 = 100%) swing a straight average. Usually report SUM(numerator)/SUM(denominator), or set a minimum volume. |
| **Mean vs. median** | Revenue, spend, session length, delivery time | One whale or one stuck session distorts the mean. Offer the median, or the mean with and without the outlier. |
| **Which denominator** | Retention, conversion, adoption, "what percent of users..." | All signed-up users vs. active users vs. eligible users give very different rates. Say which and why. |
| **Which rows count** | Revenue, orders, users | Cancelled, refunded, fraudulent, test or internal accounts, duplicate events. Ask, or state the exclusion. |
| **Incomplete periods** | "Revenue by month", "week-over-week growth" | The current month or week isn't over. Flag it or compare like-for-like (month-to-date vs. same days last month). |
| **Per user vs. per event** | "Average sessions", "average watch time" | Per active user vs. per event vs. per all users are three different numbers. Name the unit. |
| **Mix shift (Simpson's paradox)** | "Did conversion drop?" across segments or platforms | The total can fall while every segment rises, if traffic moved to a weaker segment. Suggest a breakdown before concluding. |
| **Time zone and date boundary** | Daily metrics, "same day", "within 7 days" | UTC vs. local day, and whether day 0 counts. State it. |
| **Attribution window** | "Which campaign drove the purchase?" | Last touch vs. first touch, and how long after a click still counts. State the rule. |
| **New vs. existing** | Growth, revenue, engagement trends | Totals can hide that new users are carrying the number while existing users decline. Offer the split. |
| **Ties and arbitrary picks** | "The top seller", "the most recent" | Return all ties, or state the tiebreaker. Silent LIMIT 1 hides a call. |

## Example of a woven question

**Schema:** a stays marketplace. `listings(listing_id, city)`, `reviews(review_id, listing_id, rating)`. In Lisbon, listing A has 1 review rated 5, and listing B has 40 reviews averaging 3.5.

**Question:** "The city team wants the average rating for each city, to spot where quality is slipping."

**The call:** average of listing averages makes Lisbon look like (5 + 3.5) ÷ 2 = 4.25. The review-weighted average is about 3.54. For "where is quality slipping for guests", the review-weighted number (or a straight average with a minimum review count) is the better choice. A strong candidate asks what decision the number feeds before choosing.
