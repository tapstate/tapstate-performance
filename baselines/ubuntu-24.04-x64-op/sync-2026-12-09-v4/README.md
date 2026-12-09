# December 9 Pipeline Snapshot baseline

This release supplies completion-time references for all 38 scheduled Snapshot cases. The standalone main run completed 114 repeats, with 117 duration samples across 39 case arms. It used MongoDB 7.0.50 and the standard Ubuntu 24.04 x64 On-Prem profile. [Actions first attempt](https://github.com/tapstate/tapstate/actions/runs/48226374699/attempts/1) · [Machine report](https://github.com/tapstate/tapstate/actions/runs/48226374699/artifacts/16252309988)

## Retained evidence

The baseline keeps earlier first references and versioned releases. Each current Snapshot reference points to a repeat record containing the recipe, an archive digest, completion timing, and correctness evidence. The original manifest and each raw repeat are stored as gzip files. [Baseline](baseline.json) · [Source identity](evidence/source.json)

## Snapshot memory limits

Each cap is the highest qualified OP process RSS during the Snapshot across six repeats, plus 20%, rounded up to a whole MiB. Both runs used the same case conditions and MongoDB image. The first run also supplied RSS calibration evidence for these cases. The successful second run supplied all current Snapshot reference values. [RSS observations and exact limits](evidence/snapshot-rss-budget-calibration.json)

| Case arm | Highest observed RSS | Cap |
| --- | ---: | ---: |
| Copy wide | 1134.32 MiB | 1362 MiB |
| Nest fanout wide ordinary | 1667.95 MiB | 2002 MiB |
| Nest fanout wide high | 1964.72 MiB | 2358 MiB |
