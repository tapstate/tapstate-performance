# Synchronization baseline for Ubuntu 24.04 x64 OP

Version **sync-2026-11-30-v2** keeps the full 64-case inventory from the
[first release](../sync-2026-11-25-v1/README.md). It adds 58 accepted measurement
groups, each supported by three formal repeats. The case and arm conditions in
[baseline.json](baseline.json) govern comparison, including the effective load,
measurement source, runner environment, and window.

[acceptance.json](acceptance.json) lists the accepted groups, units, summaries,
and per-repeat evidence. Each receipt identifies the producing Actions run and
attempt, the code and manifest, and the observed value. Use the three retained
values to recompute the median, minimum, maximum, and range. A receipt's
`retained_observations` entries identify supporting gzip files and the SHA-256
of their uncompressed contents. The evidence includes per-repeat result
observations and representative raw traces for end-to-end latency, snapshot and
backlog completion, and memory windows. Large Nest root payloads are represented
by document counts and content digests.

Live cases that stop on a deadline retain their actual source counts and rates
where collected. The slow-target Copy arms each reconcile against their own
source changes and independently verified destination contents. The two memory
references remain distinct. Their endpoint latency is unavailable in this release.

The two Join snapshot profiles under
[Issue 1352](https://github.com/tapstate/tapstate/issues/1352) retain their recorded
timeout evidence and remain available for manual reruns. The scheduled suite
omits them while their initial-state behavior is investigated.
