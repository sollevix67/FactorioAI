# Eval scoreboard

Written by `python -m evals board` from evals/results.jsonl. Don't edit it by hand.
Every minute is a game minute from the eval's start. "pass" = passes / evals.

## Profile: rules

| batch (label @ commit) | date | boot | red-to-green | green-to-plastic | blue-chain | full |
|---|---|---|---|---|---|---|
| science-alive-4 @ e780f6f+ | 2026-12-03 | 0/2, dead 43.9 | 0/2, dead 100.6 | 0/3, dead 203.7 | 0/3, dead 226.7 |  |
| science-alive-3 @ e0705db+ | 2026-12-03 | 0/2 | 0/2 | 0/3, dead 15.8 | 0/3, dead 57.7 |  |
| science-alive-2 @ 2b85896+ | 2026-12-03 | 0/2 | 0/2, dead 100.5 | 0/3, dead 185 | 0/3, dead 225.9 |  |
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
| 2026-12-03T05:09 | blue-chain | plastics-148b5e | rules | science-alive-4 @ e780f6f+ | done | no |  | red 36.5, green 9.4 | red 31.1, green 65.8 | 31.0 | 0.0 |
| 2026-12-03T05:09 | blue-chain | plastics-3682a2 | rules | science-alive-4 @ e780f6f+ | done | no |  | red 18.2, green 0, plastic-bar 8.8 | red 23.8, green 226.7 | 50.2 | 0.0 |
| 2026-12-03T05:09 | blue-chain | plastics-d1de4b | rules | science-alive-4 @ e780f6f+ | done | no |  | red 0, green 0 | red 214.7, green 209.5 | 168.4 | 0.0 |
| 2026-12-03T05:08 | green-to-plastic | green-148b5e | rules | science-alive-4 @ e780f6f+ | done | no |  | red 0, green 0 | red 122.1, green 107 | 57.2 | 0.0 |
| 2026-12-03T05:08 | green-to-plastic | green-3682a2 | rules | science-alive-4 @ e780f6f+ | done | no |  | red 14.8, green 0 | red 10, green 93 | 82.9 | 0.0 |
| 2026-12-03T05:08 | green-to-plastic | green-d1de4b | rules | science-alive-4 @ e780f6f+ | done | no |  | red 0, green 0 | red 203.7, green 187.5 | 123.9 | 0.0 |
| 2026-12-03T05:07 | red-to-green | red-3682a2 | rules | science-alive-4 @ e780f6f+ | done | no |  | red 5.4, green 2.7 | red 29 | 10.4 | 0.0 |
| 2026-12-03T05:07 | red-to-green | red-d1de4b | rules | science-alive-4 @ e780f6f+ | done | no | 38.8 | red 0, green 0.1 | red 100.6, green 77.9 | 21.1 | 0.0 |
| 2026-12-03T05:07 | boot | seed 828074920 | rules | science-alive-4 @ e780f6f+ | done | no | 88.4 | red 14.2 | red 13.8 | 6.1 | 0.0 |
| 2026-12-03T05:07 | boot | seed 315719412 | rules | science-alive-4 @ e780f6f+ | done | no | 143.4 | red 7.4 | red 43.9 | 5.4 | 0.0 |
| 2026-12-03T04:29 | blue-chain | plastics-148b5e | rules | science-alive-3 @ e0705db+ | stopped | no |  | red 21, green 1.3 | green 24.8 | 0.0 | 0.0 |
| 2026-12-03T04:28 | blue-chain | plastics-3682a2 | rules | science-alive-3 @ e0705db+ | stopped | no |  | red 19.3, green 0, plastic-bar 0 | red 12.3, green 57 | 10.0 | 0.0 |
| 2026-12-03T04:28 | blue-chain | plastics-d1de4b | rules | science-alive-3 @ e0705db+ | stopped | no |  | red 4.7, green 14.8 | red 57.7, green 44.8 | 62.9 | 0.0 |
| 2026-12-03T04:28 | green-to-plastic | green-148b5e | rules | science-alive-3 @ e0705db+ | stopped | no |  | red 19.8, green 21.2 | green 15.5 | 12.6 | 0.0 |
| 2026-12-03T04:27 | green-to-plastic | green-3682a2 | rules | science-alive-3 @ e0705db+ | stopped | no |  | red 29.1, green 11.7 |  | 14.6 | 0.0 |
| 2026-12-03T04:27 | green-to-plastic | green-d1de4b | rules | science-alive-3 @ e0705db+ | stopped | no |  | red 7.7, green 14.6 | red 15.8 | 51.8 | 0.0 |
| 2026-12-03T04:27 | red-to-green | red-3682a2 | rules | science-alive-3 @ e0705db+ | stopped | no |  | red 11.6 |  | 3.6 | 0.0 |
| 2026-12-03T04:26 | red-to-green | red-d1de4b | rules | science-alive-3 @ e0705db+ | stopped | no | 38.5 | red 22.7, green 14.9 |  | 3.9 | 0.0 |
| 2026-12-03T04:26 | boot | seed 828074920 | rules | science-alive-3 @ e0705db+ | stopped | no |  |  |  | 0.0 | 0.0 |
| 2026-12-03T04:26 | boot | seed 315719412 | rules | science-alive-3 @ e0705db+ | stopped | no |  |  |  | 1.1 | 0.0 |
| 2026-12-03T02:19 | blue-chain | plastics-148b5e | rules | science-alive-2 @ 2b85896+ | done | no |  | red 11.1, green 10.8 | red 52.3, green 76.9 | 37.1 | 0.0 |
| 2026-12-03T02:19 | blue-chain | plastics-3682a2 | rules | science-alive-2 @ 2b85896+ | done | no |  | red 18.2, green 0, plastic-bar 8.8 | red 12.4, green 225.9 | 43.0 | 0.0 |
| 2026-12-03T02:19 | blue-chain | plastics-d1de4b | rules | science-alive-2 @ 2b85896+ | done | no |  | red 0, green 0 | red 213.8, green 209.1 | 155.8 | 0.0 |
| 2026-12-03T02:18 | green-to-plastic | green-148b5e | rules | science-alive-2 @ 2b85896+ | done | no |  | red 0, green 0 | red 97.7, green 133.5 | 33.1 | 0.0 |
| 2026-12-03T02:18 | green-to-plastic | green-3682a2 | rules | science-alive-2 @ 2b85896+ | done | no |  | red 20.5, green 0 | green 83.2 | 72.5 | 0.0 |
