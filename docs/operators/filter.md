# Filter performance

## `ubuntu-24.04-x64-op`

Baseline [`sync-2026-12-09-v4`](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/baseline.json).

Comparison rules `1`.

### `filter.backlog.basic.standard@1`

backlog-throughput · formal · 10,000 configured rows · 30,000 backlog events · AMD EPYC 7763 64-Core Processor · ubuntu24 20261122.23.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-28 in run 46112453468, attempt 1, at `dd0f45032cf3091225753c6038a7f58f911116a9`.

| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, source tails and target writer acknowledgements, records 10,000 | 19074 ms | 16602 to 20877 ms · 3 repeats | Same reference | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/filter.backlog.basic.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/filter.backlog.basic.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/filter.backlog.basic.standard/3.json) |

### `filter.live.basic.standard@1`

live-latency · formal · 10,000 configured rows · 100 events/s for 300 s · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261122.23.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-28 in run 46127024543, attempt 1, at `d29a8e1170efb75065045a4d4bddd145d5620b32`.

| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `endpoint_p95_ms`<br>target endpoint, live, correlated-source-to-target-v1, records 10,000 | 993 ms | 987 to 993 ms · 3 repeats | Same reference | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/filter.live.basic.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/filter.live.basic.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/filter.live.basic.standard/3.json) |

### `filter.snapshot.basic.large@2`

snapshot · formal · 80,000 configured rows · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot source reads and target writer acknowledgements, records 80,000 | 25328 ms | 24998 to 25381 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/filter.snapshot.basic.large/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/filter.snapshot.basic.large/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/filter.snapshot.basic.large/3.json) |

### `filter.snapshot.basic.small@2`

snapshot · formal · 1,200,000 configured rows · AMD EPYC 7763 64-Core Processor · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot source reads and target writer acknowledgements, records 1,200,000 | 66419 ms | 66051 to 67607 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/filter.snapshot.basic.small/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/filter.snapshot.basic.small/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/filter.snapshot.basic.small/3.json) |

### `filter.snapshot.basic.standard@2`

snapshot · formal · 1,200,000 configured rows · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot source reads and target writer acknowledgements, records 1,200,000 | 48164 ms | 47804 to 50235 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/filter.snapshot.basic.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/filter.snapshot.basic.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/filter.snapshot.basic.standard/3.json) |

### `filter.snapshot.basic.wide@2`

snapshot · formal · 250,000 configured rows · AMD EPYC 7763 64-Core Processor · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot source reads and target writer acknowledgements, records 250,000 | 45443 ms | 44486 to 45758 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/filter.snapshot.basic.wide/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/filter.snapshot.basic.wide/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/filter.snapshot.basic.wide/3.json) |

### `mixed.snapshot.double-map.standard@2`

snapshot · formal · 1,000,000 configured rows · AMD EPYC 7763 64-Core Processor · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot source reads and target writer acknowledgements, records 1,000,000 | 102745 ms | 101623 to 103953 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/mixed.snapshot.double-map.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/mixed.snapshot.double-map.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/mixed.snapshot.double-map.standard/3.json) |
