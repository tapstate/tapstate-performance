# Js performance

## `ubuntu-24.04-x64-op`

Baseline [`sync-2026-12-05-v3`](https://github.com/tapstate/tapstate-performance/blob/8e5f0a0daba2745b8afbceea8a665a9523033206/baselines/ubuntu-24.04-x64-op/sync-2026-12-05-v3/baseline.json).

Comparison rules `1`.

### `js.backlog.basic.standard@1`

backlog-throughput · formal · 10,000 configured rows · 30,000 backlog events · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261122.23.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-28 in run 46126573121, attempt 1, at `01dd53a18b2635c073fd2d87961167fe24d79d2b`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, source tails and target writer acknowledgements, records 10,000 | 13600 ms | 12729 to 14344 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/js.backlog.basic.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/js.backlog.basic.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/js.backlog.basic.standard/3.json) |
| `single` / `op.rss_peak_bytes` | No qualified OP phase RSS sampling | | | |

### `js.live.basic.standard@1`

live-latency · formal · 10,000 configured rows · 100 events/s for 300 s · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261122.23.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-28 in run 46126573121, attempt 1, at `01dd53a18b2635c073fd2d87961167fe24d79d2b`.

| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `endpoint_p95_ms`<br>target endpoint, live, correlated-source-to-target-v1, records 10,000 | 990 ms | 989 to 991 ms · 3 repeats | Same reference | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/js.live.basic.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/js.live.basic.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/js.live.basic.standard/3.json) |

### `js.snapshot.basic.large@1`

snapshot · formal · 10,000 configured rows · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261122.23.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-28 in run 46122921174, attempt 1, at `5a97f0b42fdfa7346a824f0405472a372ffb74bd`.

| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot target writer acknowledgements, records 10,000 | 8781 ms | 8366 to 8896 ms · 3 repeats | Same reference | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/js.snapshot.basic.large/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/js.snapshot.basic.large/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/js.snapshot.basic.large/3.json) |

### `js.snapshot.basic.small@1`

snapshot · formal · 100,000 configured rows · AMD EPYC 9V45 96-Core Processor · ubuntu24 20261122.23.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-28 in run 46122921174, attempt 1, at `5a97f0b42fdfa7346a824f0405472a372ffb74bd`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot target writer acknowledgements, records 100,000 | 9547 ms | 8466 to 10128 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/js.snapshot.basic.small/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/js.snapshot.basic.small/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/js.snapshot.basic.small/3.json) |
| `single` / `op.rss_peak_bytes` | No qualified OP phase RSS sampling | | | |

### `js.snapshot.basic.standard@1`

snapshot · formal · 100,000 configured rows · AMD EPYC 9V74 80-Core Processor · ubuntu24 20261122.23.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-28 in run 46117589791, attempt 1, at `136d2682d74748e4454f57b8094584ba778d6777`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot target writer acknowledgements, records 100,000 | 16812 ms | 16294 to 16948 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/js.snapshot.basic.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/js.snapshot.basic.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/js.snapshot.basic.standard/3.json) |
| `single` / `op.rss_peak_bytes` | No qualified OP phase RSS sampling | | | |

### `js.snapshot.basic.wide@1`

snapshot · formal · 25,000 configured rows · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261122.23.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-28 in run 46122921174, attempt 1, at `5a97f0b42fdfa7346a824f0405472a372ffb74bd`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot target writer acknowledgements, records 25,000 | 9623 ms | 9102 to 9764 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/js.snapshot.basic.wide/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/js.snapshot.basic.wide/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/js.snapshot.basic.wide/3.json) |
| `single` / `op.rss_peak_bytes` | No qualified OP phase RSS sampling | | | |

### `mixed.snapshot.double-map.standard@1`

snapshot · formal · 100,000 configured rows · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261122.23.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-28 in run 46123922141, attempt 1, at `4202411495c7187dba68fbae8be5d778df92d050`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot source reads and target writer acknowledgements, records 100,000 | 12914 ms | 12367 to 12982 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/mixed.snapshot.double-map.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/mixed.snapshot.double-map.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/mixed.snapshot.double-map.standard/3.json) |
| `single` / `op.rss_peak_bytes` | No qualified OP phase RSS sampling | | | |
