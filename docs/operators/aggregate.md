# Aggregate performance

## `ubuntu-24.04-x64-op`

Baseline [`sync-2026-12-09-v4`](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/baseline.json).

Comparison rules `1`.

### `aggregate.backlog.basic.standard@1`

backlog-throughput · formal · 10,000 configured rows · 30,000 backlog events · AMD EPYC 9V74 80-Core Processor · ubuntu24 20261122.23.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-28 in run 46156943449, attempt 1, at `c16f824baa9bfd85b013e51ca428665da4300e89`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, source tails and target writer acknowledgements, records 10,000 | 17322 ms | 16773 to 18731 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/aggregate.backlog.basic.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/aggregate.backlog.basic.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/aggregate.backlog.basic.standard/3.json) |
| `single` / `op.rss_peak_bytes` | No qualified OP phase RSS sampling | | | |

### `aggregate.live.basic.standard@1`

live-latency · formal · 10,000 configured rows · 100 events/s for 300 s · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261122.23.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-29 in run 46232363664, attempt 1, at `2633d84f48daeb672a1c2bc16c70362bf0610907`.

| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `endpoint_p95_ms`<br>target endpoint, live, correlated-aggregate-group-to-target-v1, records 10,000 | 1003 ms | 1002 to 1005 ms · 3 repeats | Same reference | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/aggregate.live.basic.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/aggregate.live.basic.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/aggregate.live.basic.standard/3.json) |

### `aggregate.snapshot.basic.large@2`

snapshot · formal · 30,000 configured rows · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot source reads and target writer acknowledgements, records 30,000 | 15288 ms | 13831 to 15322 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/aggregate.snapshot.basic.large/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/aggregate.snapshot.basic.large/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/aggregate.snapshot.basic.large/3.json) |

### `aggregate.snapshot.basic.small@2`

snapshot · formal · 120,000 configured rows · AMD EPYC 9V45 96-Core Processor · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot source reads and target writer acknowledgements, records 120,000 | 20969 ms | 20477 to 21680 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/aggregate.snapshot.basic.small/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/aggregate.snapshot.basic.small/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/aggregate.snapshot.basic.small/3.json) |

### `aggregate.snapshot.basic.standard@2`

snapshot · formal · 300,000 configured rows · AMD EPYC 7763 64-Core Processor · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot source reads and target writer acknowledgements, records 300,000 | 81012 ms | 80325 to 82223 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/aggregate.snapshot.basic.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/aggregate.snapshot.basic.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/aggregate.snapshot.basic.standard/3.json) |

### `aggregate.snapshot.basic.wide@2`

snapshot · formal · 75,000 configured rows · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot source reads and target writer acknowledgements, records 75,000 | 18479 ms | 17976 to 19283 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/aggregate.snapshot.basic.wide/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/aggregate.snapshot.basic.wide/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/aggregate.snapshot.basic.wide/3.json) |
