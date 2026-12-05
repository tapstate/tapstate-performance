# Filter performance

## `ubuntu-24.04-x64-op`

Baseline [`sync-2026-12-05-v3`](https://github.com/tapstate/tapstate-performance/blob/8e5f0a0daba2745b8afbceea8a665a9523033206/baselines/ubuntu-24.04-x64-op/sync-2026-12-05-v3/baseline.json).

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

### `filter.snapshot.basic.large@1`

snapshot · formal · 10,000 configured rows · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-05 in run 47484783197, attempt 1, at `80ccce3ac48e19c31e11f6437e6617e997e993be`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot source reads and target writer acknowledgements, records 10,000 | 6195 ms | 5896 to 6283 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/8e5f0a0daba2745b8afbceea8a665a9523033206/baselines/ubuntu-24.04-x64-op/sync-2026-12-05-v3/evidence/filter.snapshot.basic.large/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/8e5f0a0daba2745b8afbceea8a665a9523033206/baselines/ubuntu-24.04-x64-op/sync-2026-12-05-v3/evidence/filter.snapshot.basic.large/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/8e5f0a0daba2745b8afbceea8a665a9523033206/baselines/ubuntu-24.04-x64-op/sync-2026-12-05-v3/evidence/filter.snapshot.basic.large/3.json) |
| `single` / `op.rss_peak_bytes` | No qualified OP phase RSS sampling | | | |

### `filter.snapshot.basic.small@1`

snapshot · formal · 100,000 configured rows · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261122.23.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-28 in run 46120026532, attempt 1, at `81657cbd1455eabb794b62966b4f4aad913d9de3`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot source reads and target writer acknowledgements, records 100,000 | 7450 ms | 7139 to 7544 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/filter.snapshot.basic.small/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/filter.snapshot.basic.small/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/filter.snapshot.basic.small/3.json) |
| `single` / `op.rss_peak_bytes` | No qualified OP phase RSS sampling | | | |

### `filter.snapshot.basic.standard@1`

snapshot · formal · 100,000 configured rows · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261122.23.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-28 in run 46119114369, attempt 1, at `ff916d7711ed623fa5de601842e556f26dd6d3dc`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot source reads and target writer acknowledgements, records 100,000 | 9349 ms | 8954 to 9389 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/filter.snapshot.basic.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/filter.snapshot.basic.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/filter.snapshot.basic.standard/3.json) |
| `single` / `op.rss_peak_bytes` | No qualified OP phase RSS sampling | | | |

### `filter.snapshot.basic.wide@1`

snapshot · formal · 25,000 configured rows · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261122.23.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-28 in run 46120026532, attempt 1, at `81657cbd1455eabb794b62966b4f4aad913d9de3`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot source reads and target writer acknowledgements, records 25,000 | 6436 ms | 6357 to 6437 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/filter.snapshot.basic.wide/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/filter.snapshot.basic.wide/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/filter.snapshot.basic.wide/3.json) |
| `single` / `op.rss_peak_bytes` | No qualified OP phase RSS sampling | | | |

### `mixed.snapshot.double-map.standard@1`

snapshot · formal · 100,000 configured rows · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261122.23.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-28 in run 46123922141, attempt 1, at `4202411495c7187dba68fbae8be5d778df92d050`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot source reads and target writer acknowledgements, records 100,000 | 12914 ms | 12367 to 12982 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/mixed.snapshot.double-map.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/mixed.snapshot.double-map.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/mixed.snapshot.double-map.standard/3.json) |
| `single` / `op.rss_peak_bytes` | No qualified OP phase RSS sampling | | | |
