# Tapstate performance

Reproducible performance benchmarks for [Tapstate](https://github.com/tapstate/tapstate). Each folder holds one
benchmark: its results, the harness and scripts that produced them, and the steps to run it again.

## Cluster HTTP response times

[Compare a feature build with the eight-route reference and hosted Overview measurements](http/cluster-2026-12-02/README.md).

## Synchronization baselines

- [Performance by operator](docs/operators/README.md)
- [Current profiles and release history](baselines/releases.json)
- [First baseline and reproduction evidence](baselines/ubuntu-24.04-x64-op/sync-2026-11-25-v1/README.md)
- [Tapstate synchronization case catalog](https://github.com/tapstate/tapstate/tree/e861698ed7dd419b9c16c7fd3012bf7c72e03765/benchmarks)

## Independent comparisons

- [Tapstate Nest compared with Kafka and Flink](tapstate-nest-vs-kafka-flink-stack/README.md)
