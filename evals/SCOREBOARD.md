# Eval scoreboard

Written by `python -m evals board` from evals/results.jsonl. Don't edit it by hand.
Every minute is a game minute from the eval's start. "pass" = passes / evals.

## Profile: rules

| batch (label @ commit) | date | boot | red-to-green | green-to-plastic | blue-chain | full |
|---|---|---|---|---|---|---|
| final-coal-2 @ c67b486 | 2026-12-04 |  |  |  | 0/1 |  |
| final-coal @ c67b486 | 2026-12-04 |  |  |  | 0/1 |  |
| final-oil-3 @ c67b486 | 2026-12-04 |  |  |  | 0/1 |  |
| final-oil-2 @ c67b486 | 2026-12-04 |  |  |  | 0/1 |  |
| steady-final @ c67b486 | 2026-12-04 | 0/2 | 0/2, dead 123.4 | 0/3, dead 209 | 0/3, dead 167.2 |  |
| final-oil @ c67b486 | 2026-12-04 |  |  |  | 0/1, dead 11.7 |  |
| steady-bus-25 @ f524b27 | 2026-12-04 |  |  |  | 0/3, dead 19.8 |  |
| steady-bus-24 @ b6afb6a | 2026-12-04 |  |  |  | 0/1 |  |
| steady-bus-23 @ fa6e742 | 2026-12-04 |  |  |  | 0/2, dead 11.7 | 0/3, 0 pts |
| steady-bus-22 @ c7c12a6 | 2026-12-04 |  |  |  | 0/3 |  |
| steady-bus-20 @ edd1b12 | 2026-12-04 |  |  |  | 0/1, dead 28.7 |  |
| steady-bus-19 @ 9c952a1 | 2026-12-04 |  |  |  | 0/2, dead 29.6 |  |
| steady-bus-18 @ bd8b23b | 2026-12-04 |  |  |  | 0/3 |  |
| steady-bus-17 @ ca149ea | 2026-12-04 |  |  |  | 0/2, dead 23.6 |  |
| steady-bus-16 @ f508cc2 | 2026-12-04 |  |  |  | 0/1, dead 47.8 |  |

## Profile: full

| batch (label @ commit) | date | boot | red-to-green | green-to-plastic | blue-chain | full |
|---|---|---|---|---|---|---|
| baseline-1201-full @ eb3a187+ | 2026-12-02 |  |  |  | 0/3, dead 192.6 |  |

## Profile: stream

| batch (label @ commit) | date | boot | red-to-green | green-to-plastic | blue-chain | full |
|---|---|---|---|---|---|---|
| history-zones @ history | 2026-12-01 |  |  |  |  | 0/7, 1780 pts, dead 233.1 |
| history-free-1124 @ history | 2026-11-25 |  |  |  |  | 0/7, 2280 pts, dead 186.6 |
| history-free @ history | 2026-11-23 |  |  |  |  | 0/17, 180 pts, dead 501.7 |

## Last 25 evals

| started | scenario | where | profile | batch | status | pass | to target | end rates /min | dead min | failed-goal min | $ |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-04T12:32 | blue-chain | steady-coal828 | rules | final-coal-2 @ c67b486 | stopped | no |  | red 0, green 0.3 |  | 7.4 | 0.0 |
| 2026-12-04T12:18 | blue-chain | steady-coal828 | rules | final-coal @ c67b486 | stopped | no |  | red 0, green 0.2 |  | 7.3 | 0.0 |
| 2026-12-04T12:04 | blue-chain | steady-oilcheck828 | rules | final-oil-3 @ c67b486 | stopped | no |  | red 18, green 18 |  | 0 | 0.0 |
| 2026-12-04T11:56 | blue-chain | steady-oilcheck828 | rules | final-oil-2 @ c67b486 | stopped | no |  | red 20, green 20 |  | 0 | 0.0 |
| 2026-12-04T11:23 | blue-chain | plastics-148b5e | rules | steady-final @ c67b486 | done | no |  | red 31.3, green 0 | red 51.1, green 105.8 | 37.7 | 0.0 |
| 2026-12-04T11:23 | blue-chain | plastics-3682a2 | rules | steady-final @ c67b486 | done | no |  | red 17.5, green 1.6, plastic-bar 0 | red 14, green 128.1 | 161.2 | 0.0 |
| 2026-12-04T11:22 | blue-chain | plastics-d1de4b | rules | steady-final @ c67b486 | done | no |  | red 0, green 0 | red 167.2, green 102.4 | 123.0 | 0.0 |
| 2026-12-04T11:22 | green-to-plastic | green-148b5e | rules | steady-final @ c67b486 | done | no |  | red 0, green 0 | red 142.8, green 149.3 | 48.3 | 0.0 |
| 2026-12-04T11:22 | green-to-plastic | green-3682a2 | rules | steady-final @ c67b486 | done | no |  | red 20, green 0 | green 130.4 | 11.1 | 0.0 |
| 2026-12-04T11:21 | blue-chain | steady-oilcheck828 | rules | final-oil @ c67b486 | stopped | no |  | red 12, green 12.6 | red 11.7, green 11.7 | 12.4 | 0.0 |
| 2026-12-04T11:21 | green-to-plastic | green-d1de4b | rules | steady-final @ c67b486 | done | no |  | red 0, green 0 | red 209, green 209 | 115.0 | 0.0 |
| 2026-12-04T11:21 | red-to-green | red-3682a2 | rules | steady-final @ c67b486 | done | no | 86.8 | red 14.9, green 16.9 | green 13.5 | 13.7 | 0.0 |
| 2026-12-04T11:21 | boot | seed 828074920 | rules | steady-final @ c67b486 | no_start | no |  |  |  |  |  |
| 2026-12-04T11:21 | red-to-green | red-d1de4b | rules | steady-final @ c67b486 | done | no | 37.3 | red 0, green 0 | red 123.4, green 109 | 27.2 | 0.0 |
| 2026-12-04T11:21 | boot | seed 315719412 | rules | steady-final @ c67b486 | no_start | no |  |  |  |  |  |
| 2026-12-04T09:15 | blue-chain | steady-e7ee81 | rules | steady-bus-25 @ f524b27 | stopped | no |  | red 18.8, green 18.8 |  | 3.6 | 0.0 |
| 2026-12-04T09:15 | blue-chain | steady-ad757 | rules | steady-bus-25 @ f524b27 | stopped | no |  | red 11.1, green 16.8, plastic-bar 3.5 | red 19.8, green 19.8 | 33.3 | 0.0 |
| 2026-12-04T09:14 | blue-chain | steady-blue828b | rules | steady-bus-25 @ f524b27 | stopped | no | 30.3 | red 9.9, green 9.9, blue 9.5, plastic-bar 32.9 |  | 0.0 | 0.0 |
| 2026-12-04T08:52 | blue-chain | steady-blue828 | rules | steady-bus-24 @ b6afb6a | stopped | no |  | red 0.6, green 0.6, blue 1.2, plastic-bar 3.6 |  | 2.6 | 0.0 |
| 2026-12-04T08:51 | full | seed 828074920 | rules | steady-bus-23 @ fa6e742 | no_start | no |  |  |  |  |  |
| 2026-12-04T08:51 | full | seed 315719412 | rules | steady-bus-23 @ fa6e742 | no_start | no |  |  |  |  |  |
| 2026-12-04T08:51 | full | seed 757466790 | rules | steady-bus-23 @ fa6e742 | no_start | no |  |  |  |  |  |
| 2026-12-04T08:51 | blue-chain | steady-oil828 | rules | steady-bus-23 @ fa6e742 | stopped | no |  | red 18.7, green 18.7 |  | 2.2 | 0.0 |
| 2026-12-04T08:50 | blue-chain | steady-ad315 | rules | steady-bus-23 @ fa6e742 | stopped | no | 89.9 | red 4.8, green 6.2, blue 8.3, plastic-bar 40.1 | red 11.7, green 11.7 | 5.8 | 0.0 |
| 2026-12-04T08:46 | blue-chain | steady-blue828 | rules | steady-bus-22 @ c7c12a6 | stopped | no |  | red 0.2, green 0, blue 0.2, plastic-bar 0.7 |  | 0.0 | 0.0 |
