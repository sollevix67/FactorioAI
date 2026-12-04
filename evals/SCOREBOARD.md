# Eval scoreboard

Written by `python -m evals board` from evals/results.jsonl. Don't edit it by hand.
Every minute is a game minute from the eval's start. "pass" = passes / evals.

## Profile: rules

| batch (label @ commit) | date | boot | red-to-green | green-to-plastic | blue-chain | full |
|---|---|---|---|---|---|---|
| purple-7 @ 4ec7102 | 2026-12-04 |  |  |  | 0/1, dead 138.8 |  |
| purple-6 @ 59ec042 | 2026-12-04 |  |  |  | 0/1, dead 181.5 |  |
| purple-5 @ 8de8928 | 2026-12-04 |  |  |  | 0/1, dead 38.4 |  |
| purple-3 @ 41fce00 | 2026-12-04 |  |  |  | 0/1 |  |
| purple-2 @ 0948380 | 2026-12-04 |  |  |  | 0/2 |  |
| purple-1 @ 2b0f5ec | 2026-12-04 |  |  |  | 0/1 |  |
| final-coal-2 @ c67b486 | 2026-12-04 |  |  |  | 0/1 |  |
| final-coal @ c67b486 | 2026-12-04 |  |  |  | 0/1 |  |
| final-oil-4 @ c67b486 | 2026-12-04 |  |  |  | 0/1, dead 27.8 |  |
| final-oil-3 @ c67b486 | 2026-12-04 |  |  |  | 0/1 |  |
| final-oil-2 @ c67b486 | 2026-12-04 |  |  |  | 0/1 |  |
| steady-final @ c67b486 | 2026-12-04 | 0/2 | 0/2, dead 123.4 | 0/3, dead 209 | 0/3, dead 167.2 |  |
| final-oil @ c67b486 | 2026-12-04 |  |  |  | 0/1, dead 11.7 |  |
| steady-bus-25 @ f524b27 | 2026-12-04 |  |  |  | 0/3, dead 19.8 |  |
| steady-bus-24 @ b6afb6a | 2026-12-04 |  |  |  | 0/1 |  |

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
| 2026-12-04T16:41 | blue-chain | steady-blue328 | rules | purple-7 @ 4ec7102 | done | no | 32.3 | red 0, green 0, blue 0, purple 0, plastic-bar 0 | red 136.4, green 130.3, blue 138.8, purple 123.8 | 43.6 | 0.0 |
| 2026-12-04T15:54 | blue-chain | steady-blue328 | rules | purple-6 @ 59ec042 | done | no | 30.1 | red 0, green 0, blue 0, purple 0, plastic-bar 0 | red 176.6, green 173.9, blue 181.5, purple 145 | 19.0 | 0.0 |
| 2026-12-04T15:16 | blue-chain | steady-blue328 | rules | purple-5 @ 8de8928 | stopped | no | 31.9 | red 5.7, green 6, blue 15.9, plastic-bar 75.8 | red 38.4, green 34.8, blue 17.7 | 42.0 | 0.0 |
| 2026-12-04T14:42 | blue-chain | steady-purple828 | rules | purple-3 @ 41fce00 | stopped | no | 32.0 | red 13.6, green 13.5, blue 7, plastic-bar 24.1 |  | 7.4 | 0.0 |
| 2026-12-04T14:34 | blue-chain | steady-purple828 | rules | purple-2 @ 0948380 | stopped | no |  | red 9.7, green 10.1, blue 10.3, plastic-bar 40.3 |  | 0.0 | 0.0 |
| 2026-12-04T14:25 | blue-chain | steady-purple828 | rules | purple-2 @ 0948380 | ended_early | no |  | red 0, green 0, blue 0, plastic-bar 0 |  | 0 | 0.0 |
| 2026-12-04T14:02 | blue-chain | steady-purple828 | rules | purple-1 @ 2b0f5ec | stopped | no | 31.3 | red 12.4, green 12.3, blue 12.3, plastic-bar 48.7 |  | 3.5 | 0.0 |
| 2026-12-04T12:32 | blue-chain | steady-coal828 | rules | final-coal-2 @ c67b486 | stopped | no |  | red 0, green 0.3 |  | 7.4 | 0.0 |
| 2026-12-04T12:18 | blue-chain | steady-coal828 | rules | final-coal @ c67b486 | stopped | no |  | red 0, green 0.2 |  | 7.3 | 0.0 |
| 2026-12-04T12:18 | blue-chain | steady-oilcheck828 | rules | final-oil-4 @ c67b486 | done | no | 96.8 | red 10.2, green 10.2, blue 10.2, plastic-bar 40.7 | red 27.8, green 27.8, blue 14.7 | 13.3 | 0.0 |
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
