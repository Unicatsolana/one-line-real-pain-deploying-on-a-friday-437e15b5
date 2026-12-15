# Candidates — One Line, Real Pain: Deploying on a Friday

Method: 40 one-liners from different angles (on-call, rollback, Slack/PagerDuty
at 2 a.m., the "quick fix", feature flags, green staging / red prod, ruined
weekend plans, migrations, canaries, incident channels). Each scored out of 10
for Humor, Originality, Recognisability, Concision (judge order: humor first,
then originality, recognisability, concision). Stale stock lines ("never
deploy on Friday", a plain "see you Monday") were excluded up front; every
candidate needed a concrete scene and a specific twist. Top 12 by score went
into a seeded pairwise tournament.

## All 40 candidates

| # | One-liner | H | O | R | C | Total |
|---|-----------|---|---|---|---|-------|
| 1 | I pushed a one-line Friday fix at 4:58; by 2 a.m., PagerDuty had read it more times than my reviewer. | 9 | 9 | 9 | 9 | 36 |
| 2 | Friday deploy diary: 4:58 confidence, 5:04 rollback, 2 a.m. Slack asking if the rollback needs a rollback. | 10 | 9 | 10 | 8 | 37 |
| 3 | I deployed Friday so Monday-me would be free; Saturday-me spent six hours freeing Monday-me from Friday-me. | 9 | 9 | 8 | 9 | 35 |
| 4 | Staging was green, prod was red, and my phone spent Saturday screaming in PagerDuty. | 8 | 7 | 10 | 9 | 34 |
| 5 | My 'quick fix' had a feature flag, a rollback plan, and still found a third option: ruining Sunday. | 9 | 8 | 9 | 8 | 34 |
| 6 | I pushed at 4:59 Friday to beat the weekend; the weekend pushed back through Slack at 2:13 a.m. | 9 | 8 | 9 | 10 | 36 |
| 7 | The Friday deploy passed staging, passed review, and failed exactly where my dinner reservation was. | 8 | 8 | 9 | 9 | 34 |
| 8 | Deploying on Friday is scheduling a 2 a.m. meeting where the only agenda is your own commit message. | 8 | 8 | 9 | 8 | 33 |
| 9 | I merged Friday because CI was green; prod turned red before my laptop lid finished closing. | 7 | 6 | 9 | 9 | 31 |
| 10 | On-call Friday night: every buzz is either PagerDuty or a friend asking why I vanished from dinner. | 8 | 7 | 9 | 8 | 32 |
| 11 | We had a rollback button Friday; nobody mentioned it was decorative until prod started smoking. | 8 | 7 | 8 | 9 | 32 |
| 12 | The feature flag was off, the deploy was 'safe', and prod still found the one user awake at 2 a.m. | 8 | 7 | 9 | 8 | 32 |
| 13 | Friday's hotfix fixed the typo in the error message and promoted it to a full outage announcement. | 8 | 7 | 8 | 8 | 31 |
| 14 | I said 'just a config change' Friday; the config agreed and changed everyone's weekend. | 7 | 7 | 8 | 9 | 31 |
| 15 | Deploy Friday, they said the cache was warm; by Saturday the cache, the logs, and my group chat were on fire. | 7 | 6 | 8 | 7 | 28 |
| 16 | My weekend plan was a cabin with no signal, which prod interpreted as a personal challenge. | 8 | 7 | 8 | 9 | 32 |
| 17 | The deploy took four minutes Friday; explaining it to support took the rest of the weekend. | 7 | 6 | 9 | 9 | 31 |
| 18 | I shipped Friday to impress Monday's standup; Saturday's incident channel got the presentation instead. | 8 | 7 | 8 | 8 | 31 |
| 19 | Nothing says Friday confidence like watching prod metrics from a restaurant bathroom. | 8 | 7 | 9 | 8 | 32 |
| 20 | We deployed behind a flag Friday, then spent Saturday discovering the flag had a flag. | 8 | 7 | 8 | 9 | 32 |
| 21 | The migration ran clean in staging Friday and chose prod to reveal its second personality. | 7 | 7 | 8 | 9 | 31 |
| 22 | I pushed Friday because the diff was tiny; the blast radius had not read the diff. | 8 | 8 | 9 | 10 | 35 |
| 23 | Friday deploy rule: if Slack goes quiet after 5, it is not success, it is loading. | 8 | 7 | 9 | 10 | 34 |
| 24 | My commit message said 'final fix'; PagerDuty treated 'final' as a series premiere. | 9 | 8 | 8 | 9 | 34 |
| 25 | I left Friday with green dashboards and woke Saturday as the dashboard everyone was watching. | 7 | 7 | 8 | 8 | 30 |
| 26 | The canary deploy sang beautifully Friday; the full release brought the whole flock at 2 a.m. | 7 | 7 | 8 | 8 | 30 |
| 27 | Deploying Friday turned my out-of-office reply into the most honest documentation we had. | 7 | 7 | 8 | 8 | 30 |
| 28 | I told the team 'ping me if anything breaks' Friday, and prod took it as a group project. | 8 | 6 | 9 | 9 | 32 |
| 29 | Friday's release notes said 'minor improvements'; Saturday's incident report needed chapters. | 8 | 8 | 9 | 9 | 34 |
| 30 | The rollback worked Friday night, except for the data, the cache, and my sleep schedule. | 7 | 7 | 9 | 9 | 32 |
| 31 | I deployed at lunch Friday to have buffer time; prod waited politely until dinner to explode. | 8 | 7 | 9 | 8 | 32 |
| 32 | Staging had fake users Friday; prod had real users, real carts, and impeccable timing. | 7 | 6 | 9 | 9 | 31 |
| 33 | My Friday deploy passed every test except the one where nobody is awake to fix it. | 8 | 7 | 9 | 8 | 32 |
| 34 | We shipped Friday for the Monday demo and demoed our incident process all weekend. | 7 | 6 | 8 | 9 | 30 |
| 35 | The deploy pipeline was green Friday, so naturally the database picked Saturday for character development. | 7 | 7 | 8 | 7 | 29 |
| 36 | I merged the Friday PR with two approvals and woke to forty-seven questions in the incident thread. | 7 | 6 | 9 | 8 | 30 |
| 37 | Friday confidence is deploying, then refreshing prod from the taxi like it owes you money. | 8 | 7 | 8 | 8 | 31 |
| 38 | The feature was dark-launched Friday; the bug preferred a spotlight Saturday morning. | 7 | 7 | 8 | 9 | 31 |
| 39 | I pushed Friday to clear my board; by Sunday my board was just one card named 'why'. | 8 | 7 | 8 | 9 | 32 |
| 40 | Deploy Friday and your weekend plans become a rollback plan with snacks you never eat. | 7 | 6 | 8 | 9 | 30 |

## Top-12 pairwise tournament

Seeds by total score (ties broken by humor, then originality):
1:#2, 2:#1, 3:#6, 4:#3, 5:#22, 6:#5, 7:#7, 8:#24, 9:#29, 10:#4, 11:#23, 12:#8.
Seeds 1–4 got a first-round bye.

### First round
- #22 beats #8 — "blast radius had not read the diff" is a sharper, shorter
  punch than the 2 a.m. meeting frame.
- #5 beats #23 — the flag + rollback plan still finding a third option is a
  concrete escalation; the quiet-Slack line is a familiar observation.
- #7 beats #4 — failing exactly at the dinner reservation is a specific scene;
  green/red staging is the most stock setup in the pool.
- #24 beats #29 — "final fix" as a series premiere is the fresher twist than
  release notes vs incident chapters.

### Quarterfinals
- #2 beats #24 — three timestamps escalating to a rollback that needs its own
  rollback beats one clever metaphor.
- #1 beats #7 — PagerDuty reading the fix more than the reviewer lands harder
  and ties the one-line premise.
- #6 beats #5 — the weekend pushing back at 2:13 a.m. is tighter and funnier
  than the third-option list.
- #3 beats #22 — Friday-me / Saturday-me / Monday-me is more original than
  the tiny-diff angle, at equal recognisability.

### Semifinals
- #2 beats #3 — both are timeline jokes, but #2's are real clock times anyone
  on-call has lived; #3 is wordplay about the same idea.
- #1 beats #6 — both end at 2 a.m.; #1's reviewer comparison is the more
  original second beat.

### Final
- #2 beats #1 — #1 is one good personification. #2 is a whole Friday night in
  three beats: confidence, rollback six minutes later, then the 2 a.m. Slack
  message asking whether the rollback itself needs rolling back. More scene,
  more escalation, and the closing twist is the one nobody stock-phrases.

## Winner

> Friday deploy diary: 4:58 confidence, 5:04 rollback, 2 a.m. Slack asking if the rollback needs a rollback.

- Tournament record: 3–0 (quarterfinal, semifinal, final; first-round bye as seed 1)
- Length: 106 characters, one line, inside the 1–140 limit
- Why it should win pairwise: concrete timestamps make it instantly
  recognisable to anyone who has pushed before a weekend, the escalation is
  the humor, and "the rollback needs a rollback" is a specific twist instead
  of a Friday-deploy slogan.
