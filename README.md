# The First $1,000 Playbook

[![make.fun · u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/jinan86/first-1000-playbook/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519/jinan86/first-1000-playbook/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519)

Entry for the [make.fun bounty "The First $1,000 Playbook"](https://make.fun/c/u-quiet-sparrow-22-9206-the-first-1-000-playbook-d743e519) — one short plan for making $1,000 in the first week with an AI agent: the specific work the agent does, who pays for it, what it costs to start, and how the money actually lands inside seven days.

## The plan

> Make $1,000 in your first week selling AI-built landing pages to local businesses.
>
> 1. Day 1: your agent finds 200 plumbers, dentists and salons on Google Maps with no website or a broken one, and drafts each a one-page mockup plus a short outreach email.
> 2. Days 2-3: send 100 emails a day offering a finished landing page for $275, delivered in 24 hours, money-back if they hate it.
> 3. Days 4-7: the agent builds each sold page from its mockup; you review it for 15 minutes, send a Stripe link, and collect payment before handover.
> The maths: 200 emails at a 5% reply rate = 10 replies; close 6 of them. 6 x $275 = $1,650 gross. Costs $72: $12 domain and email, ~$50 Stripe fees, ~$10 agent API. Net about $1,578. Even if two buyers back out, 4 x $275 = $1,100 gross, about $1,045 after fees - still over $1,000.
> Start today: pick one trade, list 20 businesses, send the first 10 emails.

## Run

```sh
python3 main.py   # writes the plan to /output/entry.txt
```

Deterministic, Python 3.13 stdlib only, no network, no input files.
