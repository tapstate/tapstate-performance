# Unwind performance

## `ubuntu-24.04-x64-op`

Baseline [`sync-2026-12-09-v4`](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/baseline.json).

Comparison rules `1`.

### `unwind.backlog.basic.standard@1`

backlog-throughput · formal · 10,000 configured rows · 30,000 backlog events · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261122.23.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-28 in run 46156531112, attempt 1, at `dc2ca5e1469f833668fa110297373cc701a32b17`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, source tails and target writer acknowledgements, parents 10,000 | 27290 ms | 25025 to 27882 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/unwind.backlog.basic.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/unwind.backlog.basic.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/unwind.backlog.basic.standard/3.json) |
| `single` / `op.rss_peak_bytes` | No qualified OP phase RSS sampling | | | |

### `unwind.live.basic.standard@1`

live-latency · formal · 10,000 configured rows · 100 events/s for 300 s · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261122.23.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-29 in run 46225041442, attempt 1, at `7550a062c9f47344e8f1b5e565654ab8771c149e`.

| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `endpoint_p95_ms`<br>target endpoint, live, correlated-source-to-target-v1, parents 10,000 | 995 ms | 992 to 998 ms · 3 repeats | Same reference | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/unwind.live.basic.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/unwind.live.basic.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/unwind.live.basic.standard/3.json) |

### `unwind.snapshot.basic.large@2`

snapshot · formal · 80,000 configured rows · AMD EPYC 7763 64-Core Processor · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot source reads and target writer acknowledgements, parents 80,000 | 182440 ms | 181711 to 184543 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/unwind.snapshot.basic.large/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/unwind.snapshot.basic.large/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/unwind.snapshot.basic.large/3.json) |

### `unwind.snapshot.basic.small@2`

snapshot · formal · 800,000 configured rows · AMD EPYC 7763 64-Core Processor · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-28 in run 46133294535, attempt 1, at `37fd6f6ab2fb39b91051813cc080deb459b15d15`.

[First evidence 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/unwind.snapshot.basic.small/1.json), [First evidence 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/unwind.snapshot.basic.small/2.json), [First evidence 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/unwind.snapshot.basic.small/3.json)

| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot source reads and target writer acknowledgements, parents 800,000 | 401943 ms | 398868 to 407060 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/unwind.snapshot.basic.small/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/unwind.snapshot.basic.small/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/unwind.snapshot.basic.small/3.json) |

### `unwind.snapshot.basic.standard@2`

snapshot · formal · 800,000 configured rows · AMD EPYC 9V45 96-Core Processor · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot source reads and target writer acknowledgements, parents 800,000 | 255761 ms | 249546 to 258370 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/unwind.snapshot.basic.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/unwind.snapshot.basic.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/unwind.snapshot.basic.standard/3.json) |

### `unwind.snapshot.basic.wide@2`

snapshot · formal · 200,000 configured rows · AMD EPYC 7763 64-Core Processor · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-28 in run 46133294535, attempt 1, at `37fd6f6ab2fb39b91051813cc080deb459b15d15`.

[First evidence 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/unwind.snapshot.basic.wide/1.json), [First evidence 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/unwind.snapshot.basic.wide/2.json), [First evidence 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/unwind.snapshot.basic.wide/3.json)

| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot source reads and target writer acknowledgements, parents 200,000 | 239633 ms | 239306 to 240675 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/unwind.snapshot.basic.wide/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/unwind.snapshot.basic.wide/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/unwind.snapshot.basic.wide/3.json) |
