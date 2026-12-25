# Who leaves?

**Business question:** Which employees leave most often, and what do they have in common?

![Overview: every dot is a person](docs/overview.png)

## Answer: 16.1%

of the 1,470 people in the data left (237). The rate is far from even:

- **Sales reps** leave most often: 39.8%, against 2.5% of research directors.
- **Overtime** goes with 30.5% leaving, no overtime with 10.4%. The gap shows in eight of nine job roles.
- **The first two years** are the weak spot: 34.9% left, against 10.4% after ten years.
- **Pay under $3,000 a month** goes with 28.6% leaving.

![Drivers: overtime, satisfaction, travel and home life](docs/drivers.png)

## What I would look at first

1. Overtime among sales reps and lab technicians.
2. The first two years: onboarding, first manager, first pay review.
3. Teams with the lowest scores for involvement and work-life balance.

## Open the dashboard

Download [Who-Leaves.twbx](Who-Leaves.twbx) and open it in Tableau Public (free) or Tableau Desktop, version 2025.3 or later.
Click a team, a role or an overtime bar and the rest of the page follows. Click again to clear it.

## Check

`check/verify.py` recomputes the numbers shown on both pages with SQL, for all staff and for two team filters.
Every number matched.

## Limits

- IBM sample data for one company, without dates. It shows links, not causes.
- Some groups are small. Only 24 sales reps work overtime, for example.
- Colours mark groups above the 16.1% average. They are not a significance test.

This is a new design of a dashboard from my
[bootcamp portfolio](https://github.com/kate-solo/bootcamp_data_analytics_portfolio), where the data cleaning notebook is.

Tools: Tableau, SQL (DuckDB), Python. Code is under the MIT License; the data keeps its own terms.
