# Eval scoreboard

Written by `python -m evals board` from evals/results.jsonl. Don't edit it by hand.
Every minute is a game minute from the eval's start. "pass" = passes / evals.

## Profile: rules

| batch (label @ commit) | date | boot | red-to-green | green-to-plastic | blue-chain | full |
|---|---|---|---|---|---|---|
| steady-bus-24 @ b6afb6a | 2026-12-04 |  |  |  | 0/1 |  |
| steady-bus-23 @ fa6e742 | 2026-12-04 |  |  |  | 0/1 | 0/3, 0 pts |
| steady-bus-22 @ c7c12a6 | 2026-12-04 |  |  |  | 0/3 |  |
| steady-bus-20 @ edd1b12 | 2026-12-04 |  |  |  | 0/1, dead 28.7 |  |
| steady-bus-19 @ 9c952a1 | 2026-12-04 |  |  |  | 0/2, dead 29.6 |  |
| steady-bus-18 @ bd8b23b | 2026-12-04 |  |  |  | 0/3 |  |
| steady-bus-17 @ ca149ea | 2026-12-04 |  |  |  | 0/2, dead 23.6 |  |
| steady-bus-16 @ f508cc2 | 2026-12-04 |  |  |  | 0/1, dead 47.8 |  |
| steady-bus-15 @ 0de455f | 2026-12-04 |  |  |  | 0/1 |  |
| steady-bus-14 @ 638b188 | 2026-12-04 |  |  |  | 0/2 |  |
| steady-bus-11 @ 0a6f890 | 2026-12-04 |  |  |  | 0/2, dead 17.4 |  |
| steady-bus-10 @ 305d514 | 2026-12-04 |  |  |  | 0/4, dead 35.4 | 0/1, 1780 pts |
| steady-ladder @ 305d514 | 2026-12-04 |  |  |  | 0/1, dead 93.6 |  |
| steady-ladder @ 994727b | 2026-12-04 |  |  |  | 0/1, dead 229.2 |  |
| steady-bus-9 @ 994727b | 2026-12-04 |  |  |  | 0/1 |  |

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
| 2026-12-04T08:52 | blue-chain | steady-blue828 | rules | steady-bus-24 @ b6afb6a | stopped | no |  | red 0.6, green 0.6, blue 1.2, plastic-bar 3.6 |  | 2.6 | 0.0 |
| 2026-12-04T08:51 | full | seed 828074920 | rules | steady-bus-23 @ fa6e742 | no_start | no |  |  |  |  |  |
| 2026-12-04T08:51 | full | seed 315719412 | rules | steady-bus-23 @ fa6e742 | no_start | no |  |  |  |  |  |
| 2026-12-04T08:51 | full | seed 757466790 | rules | steady-bus-23 @ fa6e742 | no_start | no |  |  |  |  |  |
| 2026-12-04T08:51 | blue-chain | steady-oil828 | rules | steady-bus-23 @ fa6e742 | stopped | no |  | red 18.7, green 18.7 |  | 2.2 | 0.0 |
| 2026-12-04T08:46 | blue-chain | steady-blue828 | rules | steady-bus-22 @ c7c12a6 | stopped | no |  | red 0.2, green 0, blue 0.2, plastic-bar 0.7 |  | 0.0 | 0.0 |
| 2026-12-04T08:46 | blue-chain | steady-oil828 | rules | steady-bus-22 @ c7c12a6 | stopped | no |  | red 19.5, green 19.8 |  | 2.0 | 0.0 |
| 2026-12-04T08:45 | blue-chain | steady-ad315 | rules | steady-bus-22 @ c7c12a6 | stopped | no |  | red 3.4, green 7.9, plastic-bar 52.4 |  | 0 | 0.0 |
| 2026-12-04T08:28 | blue-chain | bluefac-ec6e94 | rules | steady-bus-20 @ edd1b12 | stopped | no |  | red 0.1, green 0.2, blue 0.1, plastic-bar 0.4 | green 28.7 | 7.1 | 0.0 |
| 2026-12-04T08:26 | blue-chain | steady-e7ee81 | rules | steady-bus-19 @ 9c952a1 | stopped | no |  | red 18.8, green 19 |  | 4.0 | 0.0 |
| 2026-12-04T08:25 | blue-chain | steady-37658e | rules | steady-bus-19 @ 9c952a1 | stopped | no |  | red 1.7, green 15.4, plastic-bar 51.7 | red 29.6, green 13 | 5.3 | 0.0 |
| 2026-12-04T08:21 | blue-chain | steady-e7ee81 | rules | steady-bus-18 @ bd8b23b | stopped | no |  | red 16.6, green 12.1 |  | 1.0 | 0.0 |
| 2026-12-04T08:21 | blue-chain | steady-e7ee81 | rules | steady-bus-18 @ bd8b23b | stopped | no |  | red 0, green 2.6 |  | 0 | 0.0 |
| 2026-12-04T08:16 | blue-chain | steady-37658e | rules | steady-bus-18 @ bd8b23b | stopped | no |  | red 15.2, green 15.2 |  | 2.0 | 0.0 |
| 2026-12-04T07:59 | blue-chain | steady-a7727c | rules | steady-bus-17 @ ca149ea | stopped | no |  | red 16.3, green 15.7, plastic-bar 19.1 |  | 3.2 | 0.0 |
| 2026-12-04T07:59 | blue-chain | steady-b2adb0 | rules | steady-bus-17 @ ca149ea | stopped | no |  | red 1.3, green 1.3, plastic-bar 65.7 | red 10.2, green 23.6 | 2.7 | 0.0 |
| 2026-12-04T07:55 | blue-chain | advcirc-caa680 | rules | steady-bus-16 @ f508cc2 | stopped | no |  | red 4.3, green 4.6, blue 0.1, plastic-bar 32.7 | red 47.8, green 32.5 | 12.3 | 0.0 |
| 2026-12-04T07:47 | blue-chain | advcirc-caa680 | rules | steady-bus-15 @ 0de455f | stopped | no |  | red 11.2, green 21.8, plastic-bar 74 |  | 0.0 | 0.0 |
| 2026-12-04T07:41 | blue-chain | steady-37658e | rules | steady-bus-14 @ 638b188 | stopped | no |  | red 15.4, green 15.2 |  | 2.0 | 0.0 |
| 2026-12-04T07:40 | blue-chain | steady-b2adb0 | rules | steady-bus-14 @ 638b188 | stopped | no |  | red 10.7, green 10.8 |  | 0.0 | 0.0 |
| 2026-12-04T07:10 | blue-chain | oilblock-a8c28d | rules | steady-bus-11 @ 0a6f890 | stopped | no |  | red 6.7, green 16.4, plastic-bar 66.9 | red 17.4 | 0.0 | 0.0 |
| 2026-12-04T07:10 | blue-chain | oilblock-5000c1 | rules | steady-bus-11 @ 0a6f890 | stopped | no |  | red 9.7, green 10.3 | red 10.6, green 10.6 | 0.4 | 0.0 |
| 2026-12-04T06:14 | full | seed 828074920 | rules | steady-bus-10 @ 305d514 | stopped | no |  | red 20, green 19.8 |  | 30.1 | 0.0 |
| 2026-12-04T06:14 | blue-chain | steady-e21d16 | rules | steady-bus-10 @ 305d514 | stopped | no |  | red 9.4, green 15.3, plastic-bar 21 |  | 37.6 | 0.0 |
| 2026-12-04T06:12 | blue-chain | steady-b2adb0 | rules | steady-bus-10 @ 305d514 | stopped | no |  | red 10.5, green 10.7 | red 35.4, green 24.1 | 24.0 | 0.0 |
