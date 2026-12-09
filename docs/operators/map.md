# Map performance

## `ubuntu-24.04-x64-op`

Baseline [`sync-2026-12-09-v4`](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/baseline.json).

Comparison rules `1`.

### `map.backlog.basic.standard@1`

backlog-throughput · formal · 10,000 configured rows · 30,000 backlog events · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261122.23.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-28 in run 46112453468, attempt 1, at `dd0f45032cf3091225753c6038a7f58f911116a9`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, source tails and target writer acknowledgements, records 10,000 | 12016 ms | 11303 to 12864 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/map.backlog.basic.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/map.backlog.basic.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/map.backlog.basic.standard/3.json) |
| `single` / `op.rss_peak_bytes` | No qualified OP phase RSS sampling | | | |

### `map.live.basic.standard@1`

live-latency · formal · 10,000 configured rows · 100 events/s for 300 s · AMD EPYC 9V74 80-Core Processor · ubuntu24 20261122.23.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-28 in run 46111649346, attempt 1, at `0cda1d4e055edd7ff2f88d72b2826d00c3dd9824`.

| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `endpoint_p95_ms`<br>target endpoint, live, correlated-source-to-target-v1, records 10,000 | 996 ms | 995 to 997 ms · 3 repeats | Same reference | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/map.live.basic.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/map.live.basic.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/map.live.basic.standard/3.json) |

### `map.snapshot.basic.large@2`

snapshot · formal · 80,000 configured rows · AMD EPYC 7763 64-Core Processor · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot target writer acknowledgements, records 80,000 | 27221 ms | 27115 to 27694 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/map.snapshot.basic.large/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/map.snapshot.basic.large/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/map.snapshot.basic.large/3.json) |

### `map.snapshot.basic.small@2`

snapshot · formal · 1,200,000 configured rows · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot target writer acknowledgements, records 1,200,000 | 38611 ms | 37830 to 38694 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/map.snapshot.basic.small/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/map.snapshot.basic.small/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/map.snapshot.basic.small/3.json) |

### `map.snapshot.basic.standard@2`

snapshot · formal · 1,200,000 configured rows · AMD EPYC 9V74 80-Core Processor · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot target writer acknowledgements, records 1,200,000 | 62990 ms | 62415 to 69525 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/map.snapshot.basic.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/map.snapshot.basic.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/map.snapshot.basic.standard/3.json) |

### `map.snapshot.basic.wide@2`

snapshot · formal · 250,000 configured rows · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot target writer acknowledgements, records 250,000 | 22420 ms | 22248 to 22492 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/map.snapshot.basic.wide/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/map.snapshot.basic.wide/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/map.snapshot.basic.wide/3.json) |

### `mixed.snapshot.double-map.standard@2`

snapshot · formal · 1,000,000 configured rows · AMD EPYC 7763 64-Core Processor · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot source reads and target writer acknowledgements, records 1,000,000 | 102745 ms | 101623 to 103953 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/mixed.snapshot.double-map.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/mixed.snapshot.double-map.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/mixed.snapshot.double-map.standard/3.json) |
