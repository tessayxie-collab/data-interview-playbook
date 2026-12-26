# Prep plan templates

Use these as skeletons, then fill in real dates, the user's daily hours, their focus area and the company-style schemas. Minutes per day = hours a day × 60. If their hours differ by day (for example weekdays vs. weekends), put the mocks and the heavier topics on the longer days.

## Sprint (7 days or less, or under 8 total hours)

Goal: be solid on the topics that come up most, and practise the routine. No new advanced topics.

| Day | Focus | Practice | Done when |
|---|---|---|---|
| 1 | Weakest area from the placement test | Reference solutions for the test questions you missed, then 2 problems | You can explain what went wrong on the test |
| 2 | GROUP BY, HAVING, conditional aggregation | 3 problems | No COUNT(*) vs COUNT(col) mistakes |
| 3 | Window functions + top N per group | 3 problems | You can pick RANK vs ROW_NUMBER and explain why |
| 4 | Timed mock 1 | 2 medium questions, timed, talking out loud | Score 3+ on Communication |
| 5 | Dates + fix the weak spot from the mock | 2–3 problems | Mistakes log reviewed |
| 6 | Timed mock 2 | 1 medium + 1 hard, timed | Score 3+ on Correctness and Edge cases |
| 7 (day before) | Light review | Mistakes log, one easy warm-up | Rested |

If there are fewer days, keep the short placement test, one mock and the light last day. Merge the rest.

## Standard (8–21 days)

Weeks 1 and 2 are the core. Week 3 (if there is one) is product patterns and speed.

- **Week 1: fundamentals.** Joins → aggregation → CTEs → NULLs and CASE → dates. 2–3 problems a session. Timed mock at the end of the week.
- **Week 2: the interview staples.** Window functions → top N per group → deduplication → funnels. Mock every 3rd session.
- **Week 3: product patterns and speed.** Retention, DAU/MAU, a full mixed mock every other session. Re-do your 3 worst problems from the mistakes log.
- **Last 2 days:** one final full mock, then a light review day.

## Deep (22+ days)

- **Phase 1 (first ~40%): fundamentals to fluency.** All of the Standard week 1 and 2 topics, without time pressure. Explain every solution out loud.
- **Phase 2 (next ~35%): product patterns.** Funnels, retention cohorts, active users, streaks. One realistic product schema per week, with follow-ups that build on it.
- **Phase 3 (last ~25%): speed and polish.** Timed mocks 2–3 times a week. Target: medium in under 12 minutes, hard in under 18. Practise the tradeoffs talk (step 5 of the routine).
- **Last 2 days:** final full mock, then light review.

## Adjusting

- **Weak areas (placement 0s):** give them about 40% of practice time, spread across the plan rather than all at once. A focus area named at intake is included too. Keep joins, GROUP BY and window functions in every tier.
- **Placement test mostly 2s:** skip the fundamentals days and replace them with harder mocks on the company-style schemas.
- **Placement test mostly 0s and the runway is short:** say plainly that some topics won't get deep coverage. Make sure joins and GROUP BY are rock solid, and learn ROW_NUMBER for top N at minimum.
- **Syntax matters / code must run:** add a 10-minute "make it run" drill to each session: rewrite the day's answer from memory, with no errors, in the stated dialect.
- **Logic only:** skip the syntax drills and use that time to explain each answer out loud in under 2 minutes.
- **Online timed test (no interviewer):** weight speed and correctness, and keep the talk-out-loud practice short.
- **Python/pandas included:** take 20–30% of sessions for the same patterns in pandas (merge, groupby, rank, shift).
- **Both SQL and Python:** split each tier's time using the split from the plan step (50/50 to start, up to 70/30 toward the weaker track or the earlier round). Pair topics that are the same idea in both languages on the same day, for example GROUP BY with groupby, joins with merge, ROW_NUMBER with sort plus cumcount, LAG with shift. Each mock includes one SQL and one Python question.
- **Python only:** use the same tier structure with topics from the Python topic map. Sprint: selecting, groupby, merge, top N per group. Standard: Python topics 1–9. Deep: 1–10, plus advanced rows if the format calls for them.
