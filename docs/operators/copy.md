# Copy performance

## `ubuntu-24.04-x64-op`

Baseline [`sync-2026-12-09-v4`](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/baseline.json).

Comparison rules `1`.

### `copy.backlog.fixed-iud.standard@1`

backlog-throughput · formal · 10,000 configured rows · 30,000 backlog events · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261122.23.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-28 in run 46110893767, attempt 1, at `d039eb196d2a4fd67c1024c6711a1d9152b790ec`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, source tails and target writer acknowledgements, records 10,000 | 12149 ms | 10688 to 12750 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/copy.backlog.fixed-iud.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/copy.backlog.fixed-iud.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/copy.backlog.fixed-iud.standard/3.json) |
| `single` / `op.rss_peak_bytes` | No qualified OP phase RSS sampling | | | |

### `copy.live.basic.standard@1`

live-latency · formal · 10,000 configured rows · 100 events/s for 300 s · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261116.133.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-27 in run 45988776566, attempt 1, at `feb172656922df60713491db136a730958cfb278`.

| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `endpoint_p95_ms`<br>target endpoint, live, correlated-source-to-target-v1, records 10,000 | 990 ms | 987 to 994 ms · 3 repeats | Same reference | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/copy.live.basic.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/copy.live.basic.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/copy.live.basic.standard/3.json) |

### `copy.live.handoff.standard@1`

live-latency · formal · 10,000 configured rows · 100 events/s for 300 s · INTEL(R) XEON(R) PLATINUM 8573C · ubuntu24 20261122.23.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-28 in run 46129622770, attempt 1, at `154a29cb6fbd9dca71a2d0a77658fa101b0e5d7c`.

| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `endpoint_p95_ms`<br>target endpoint, live, correlated-source-to-target-v1, records 10,000 | 996 ms | 996 to 996 ms · 3 repeats | Same reference | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/copy.live.handoff.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/copy.live.handoff.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/copy.live.handoff.standard/3.json) |

### `copy.live.slow-target.large@2`

live-latency · formal · 10,000 configured rows · 100 events/s for 300 s · INTEL(R) XEON(R) PLATINUM 8573C · ubuntu24 20261122.23.1 · JDK 21.0.13+9-LTS.

Measured 2026-11-30 in run 46368799478, attempt 1, at `f813b3ee7cddd1f34f7eba806873d30ca10ec7ec`.

| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `limited` / `measurement.rss_peak_bytes`<br>OP process, measurement, procfs process status, records 10,000 | 1197563904 B | 1197207552 to 1200791552 B · 3 repeats | Same reference | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/copy.live.slow-target.large/1/limited.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/copy.live.slow-target.large/2/limited.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/copy.live.slow-target.large/3/limited.json) |
| `unlimited` / `measurement.rss_peak_bytes`<br>OP process, measurement, procfs process status, records 10,000 | 1166499840 B | 1162637312 to 1168416768 B · 3 repeats | Same reference | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/copy.live.slow-target.large/1/unlimited.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/copy.live.slow-target.large/2/unlimited.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/5e94b36a6557a40b92a08c09a79e8b4ac5b6bc64/baselines/ubuntu-24.04-x64-op/sync-2026-11-30-v2/evidence/copy.live.slow-target.large/3/unlimited.json) |

### `copy.snapshot.basic.large@3`

snapshot · formal · 80,000 configured rows · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.

[First evidence 1](https://github.com/tapstate/tapstate-performance/blob/f33a9f5a80625fa85baba7880b2d12bbb8a95b1f/baselines/ubuntu-24.04-x64-op/sync-2026-11-25-v1/evidence/copy.snapshot.basic.large/1.json), [First evidence 2](https://github.com/tapstate/tapstate-performance/blob/f33a9f5a80625fa85baba7880b2d12bbb8a95b1f/baselines/ubuntu-24.04-x64-op/sync-2026-11-25-v1/evidence/copy.snapshot.basic.large/2.json), [First evidence 3](https://github.com/tapstate/tapstate-performance/blob/f33a9f5a80625fa85baba7880b2d12bbb8a95b1f/baselines/ubuntu-24.04-x64-op/sync-2026-11-25-v1/evidence/copy.snapshot.basic.large/3.json)

| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot target writer acknowledgements, records 80,000 | 32897 ms | 32582 to 34096 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.large/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.large/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.large/3.json) |
| `single` / `idle.rss_peak_bytes`<br>OP process, idle, procfs process status, records 80,000 | 2011885568 B | 2011639808 to 2019209216 B · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.large/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.large/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.large/3.json) |
| `single` / `readback.rss_peak_bytes`<br>OP process, readback, procfs process status, records 80,000 | 2016206848 B | 2011742208 to 2019024896 B · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.large/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.large/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.large/3.json) |
| `single` / `snapshot.rss_peak_bytes`<br>OP process, snapshot, procfs process status, records 80,000 | 2013835264 B | 2008182784 to 2016346112 B · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.large/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.large/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.large/3.json) |
| `single` / `startup.rss_peak_bytes`<br>OP process, startup, procfs process status, records 80,000 | 497090560 B | 491560960 to 502013952 B · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.large/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.large/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.large/3.json) |

### `copy.snapshot.basic.small@2`

snapshot · formal · 1,500,000 configured rows · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot target writer acknowledgements, records 1,500,000 | 55475 ms | 55290 to 55882 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.small/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.small/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.small/3.json) |

### `copy.snapshot.basic.standard@2`

snapshot · formal · 150,000 configured rows · AMD EPYC 9V74 80-Core Processor · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot target writer acknowledgements, records 150,000 | 17840 ms | 17790 to 18853 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.standard/3.json) |

### `copy.snapshot.basic.wide@3`

snapshot · formal · 250,000 configured rows · AMD EPYC 9V74 80-Core Processor · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.

[First evidence 1](https://github.com/tapstate/tapstate-performance/blob/f33a9f5a80625fa85baba7880b2d12bbb8a95b1f/baselines/ubuntu-24.04-x64-op/sync-2026-11-25-v1/evidence/copy.snapshot.basic.wide/1.json), [First evidence 2](https://github.com/tapstate/tapstate-performance/blob/f33a9f5a80625fa85baba7880b2d12bbb8a95b1f/baselines/ubuntu-24.04-x64-op/sync-2026-11-25-v1/evidence/copy.snapshot.basic.wide/2.json), [First evidence 3](https://github.com/tapstate/tapstate-performance/blob/f33a9f5a80625fa85baba7880b2d12bbb8a95b1f/baselines/ubuntu-24.04-x64-op/sync-2026-11-25-v1/evidence/copy.snapshot.basic.wide/3.json)

| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot target writer acknowledgements, records 250,000 | 59090 ms | 56647 to 59313 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.wide/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.wide/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.wide/3.json) |
| `single` / `idle.rss_peak_bytes`<br>OP process, idle, procfs process status, records 250,000 | 1189740544 B | 1187909632 to 1190862848 B · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.wide/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.wide/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.wide/3.json) |
| `single` / `readback.rss_peak_bytes`<br>OP process, readback, procfs process status, records 250,000 | 1189687296 B | 1187741696 to 1190789120 B · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.wide/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.wide/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.wide/3.json) |
| `single` / `snapshot.rss_peak_bytes`<br>OP process, snapshot, procfs process status, records 250,000 | 1189048320 B | 1188708352 to 1189425152 B · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.wide/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.wide/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.wide/3.json) |
| `single` / `startup.rss_peak_bytes`<br>OP process, startup, procfs process status, records 250,000 | 458506240 B | 444502016 to 463626240 B · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.wide/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.wide/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.basic.wide/3.json) |

### `copy.snapshot.dummy-baseline.standard@2`

snapshot · formal · 1,500,000 configured rows · Intel(R) Xeon(R) 6975P-C · ubuntu24 20261129.29.1 · JDK 21.0.13+9-LTS.

Measured 2026-12-09 in run 48226374699, attempt 1, at `9f9bb3669426d78a1741c49dc6fa09af5a3a43ed`.

First reference. Measured 2026-11-25 in run 45544961925, attempt 1, at `e861698ed7dd419b9c16c7fd3012bf7c72e03765`.



| Arm / metric | Median or evidence gap | Range and repeats | Change from first | Evidence |
|---|---|---|---|---|
| `single` / `completion_ms`<br>pipeline, completion, snapshot target writer acknowledgements | 7672 ms | 7389 to 8049 ms · 3 repeats | Incompatible conditions | [Repeat 1](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.dummy-baseline.standard/1.json), [Repeat 2](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.dummy-baseline.standard/2.json), [Repeat 3](https://github.com/tapstate/tapstate-performance/blob/b582faf6c873b899bc03bab7e9a160f977910fbe/baselines/ubuntu-24.04-x64-op/sync-2026-12-09-v4/evidence/copy.snapshot.dummy-baseline.standard/3.json) |
