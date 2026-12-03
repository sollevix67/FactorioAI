# Eval scoreboard

Written by `python -m evals board` from evals/results.jsonl. Don't edit it by hand.
Every minute is a game minute from the eval's start. "pass" = passes / evals.

## Profile: rules

| batch (label @ commit) | date | boot | red-to-green | green-to-plastic | blue-chain | full |
|---|---|---|---|---|---|---|
| bus-guard @ f462502+ | 2026-12-02 | 0/2 | 0/2, dead 127.2 | 0/3, dead 199.6 | 0/3, dead 183.9 |  |
| baseline-1201 @ eb3a187+ | 2026-12-02 | 0/2, dead 13.3 | 0/2, dead 127.1 | 0/3, dead 197.2 | 0/3, dead 168.4 |  |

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
| 2026-12-02T14:30 | blue-chain | plastics-148b5e | rules | bus-guard @ f462502+ | done | no |  | red 18.8, green 0 | red 27.5, green 68.7 | 33.7 | 0.0 |
| 2026-12-02T13:16 | blue-chain | plastics-3682a2 | rules | bus-guard @ f462502+ | done | no |  | red 17.8, green 0.7, plastic-bar 0 | green 95.5 | 153.1 | 0.0 |
| 2026-12-02T13:01 | blue-chain | plastics-d1de4b | rules | bus-guard @ f462502+ | done | no |  | red 0, green 0 | red 183.9, green 136.4 | 128.4 | 0.0 |
| 2026-12-02T12:28 | green-to-plastic | green-148b5e | rules | bus-guard @ f462502+ | done | no |  | red 0, green 0 | red 134.7, green 128.7 | 33.3 | 0.0 |
| 2026-12-02T11:13 | green-to-plastic | green-3682a2 | rules | bus-guard @ f462502+ | done | no |  | red 16.1, green 0 | red 12.5, green 106.6 | 74.6 | 0.0 |
| 2026-12-02T10:57 | green-to-plastic | green-d1de4b | rules | bus-guard @ f462502+ | done | no |  | red 0, green 0 | red 199.6, green 199.6 | 128.9 | 0.0 |
| 2026-12-02T10:57 | red-to-green | red-3682a2 | rules | bus-guard @ f462502+ | done | no |  | red 6.6, green 4.1 | red 83.3 | 23.7 | 0.0 |
| 2026-12-02T09:39 | red-to-green | red-d1de4b | rules | bus-guard @ f462502+ | done | no | 36.9 | red 0, green 0.1 | red 127.2, green 114.1 | 23.5 | 0.0 |
| 2026-12-02T09:39 | boot | seed 828074920 | rules | bus-guard @ f462502+ | done | no |  |  |  | 0.9 | 0.0 |
| 2026-12-02T09:39 | boot | seed 315719412 | rules | bus-guard @ f462502+ | done | no |  |  |  | 13.6 | 0.0 |
| 2026-12-02T07:26 | blue-chain | plastics-148b5e | full | baseline-1201-full @ eb3a187+ | ended_early | no |  | red 27.1, green 0.1, plastic-bar 27.5 | green 29.3 | 35.8 | 3.19 |
| 2026-12-02T07:25 | blue-chain | plastics-3682a2 | full | baseline-1201-full @ eb3a187+ | ended_early | no |  | red 18.1, green 0, plastic-bar 18.7 | green 140.7 | 151.6 | 6.65 |
| 2026-12-02T07:25 | blue-chain | plastics-d1de4b | full | baseline-1201-full @ eb3a187+ | done | no |  | red 0, green 0 | red 192.6, green 145.2 | 86.0 | 4.62 |
| 2026-12-02T05:23 | blue-chain | plastics-148b5e | rules | baseline-1201 @ eb3a187+ | done | no |  | red 25, green 0 | red 28.5, green 69.3 | 25.3 | 0.0 |
| 2026-12-02T04:06 | blue-chain | plastics-3682a2 | rules | baseline-1201 @ eb3a187+ | done | no |  | red 17.7, green 0.6, plastic-bar 0 | green 113.8 | 156.1 | 0.0 |
| 2026-12-02T03:52 | blue-chain | plastics-d1de4b | rules | baseline-1201 @ eb3a187+ | done | no |  | red 0, green 0 | red 168.4, green 100.1 | 121.0 | 0.0 |
| 2026-12-02T03:22 | green-to-plastic | green-148b5e | rules | baseline-1201 @ eb3a187+ | done | no |  | red 0, green 0 | red 134.6, green 128.4 | 33.2 | 0.0 |
| 2026-12-02T02:03 | green-to-plastic | green-3682a2 | rules | baseline-1201 @ eb3a187+ | done | no |  | red 22.9, green 3.7 | red 16.2, green 57.3 | 30.9 | 0.0 |
| 2026-12-02T01:49 | green-to-plastic | green-d1de4b | rules | baseline-1201 @ eb3a187+ | done | no |  | red 0, green 0 | red 197.2, green 197.2 | 101.1 | 0.0 |
| 2026-12-02T01:48 | red-to-green | red-3682a2 | rules | baseline-1201 @ eb3a187+ | done | no | 84.8 | red 25.2, green 8.5 | red 10.6, green 25.7 | 5.3 | 0.0 |
| 2026-12-02T00:31 | red-to-green | red-d1de4b | rules | baseline-1201 @ eb3a187+ | done | no | 37.0 | red 0, green 0 | red 127.1, green 112 | 11.0 | 0.0 |
| 2026-12-02T00:31 | boot | seed 828074920 | rules | baseline-1201 @ eb3a187+ | done | no | 116.6 | red 18.3 | red 13.3 | 3.8 | 0.0 |
| 2026-12-02T00:30 | boot | seed 315719412 | rules | baseline-1201 @ eb3a187+ | done | no |  |  |  | 1.1 | 0.0 |
| 2026-12-01T13:23 | full | seed 757466790 | stream | history-zones @ history | done | no |  | red 0, green 1.4 | red 206.8, green 233.1 | 149.1 | 10.27 |
| 2026-11-30T22:41 | full | seed 315719412 | stream | history-zones @ history | done | no |  | red 0, green 3.8 | red 79.5, green 18.8 | 95.9 | 5.85 |
